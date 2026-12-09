<?php
// Server half of /link-preview-checker/. Browsers can't read other sites' pages (CORS), so this
// script fetches one public web page (mode=page) or the image it names (mode=image) and returns what
// the preview needs: the page's <head> HTML, or the image's type, size and dimensions (never the image).
//
// Safety: http(s) only; every host (including redirect targets, at most 5) must resolve only to public
// IP addresses and the request is pinned to one of them; 6 s timeout; 1 MB limit for pages, 8 MB for
// images; GET only. A per-visitor request counter (a hash of the IP address, kept 5 minutes) limits
// abuse. Nothing else is stored or logged by this script.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, max-age=0');
header('X-Robots-Tag: noindex');
header('X-Content-Type-Options: nosniff');

function out($code, $data) {
    http_response_code($code);
    echo json_encode($data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
    exit;
}
if ($_SERVER['REQUEST_METHOD'] !== 'GET') { header('Allow: GET'); out(405, array('error' => 'GET only')); }

// ---------- rate limit: 40 requests per 5 minutes per visitor ----------
$ip = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '';
$bucket = sys_get_temp_dir() . '/fw-og-' . hash('sha256', 'fw-og|' . $ip);
$now = time();
$hits = array();
if (is_file($bucket)) {
    foreach (explode(',', (string) @file_get_contents($bucket)) as $t) { if ((int) $t > $now - 300) { $hits[] = (int) $t; } }
}
if (count($hits) >= 40) { header('Retry-After: 300'); out(429, array('error' => 'Too many checks. Please wait a few minutes.')); }
$hits[] = $now;
@file_put_contents($bucket, implode(',', $hits), LOCK_EX);

function is_public_ip($a) {
    if (filter_var($a, FILTER_VALIDATE_IP, FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE) === false) { return false; }
    $l = strtolower($a);
    if (strpos($l, '::ffff:') === 0 || strpos($l, '64:ff9b:') === 0 || strpos($l, '2002:') === 0 || strpos($l, '2001:0:') === 0 || strpos($l, '2001::') === 0 || strpos($l, 'ff') === 0) { return false; }
    if (strpos($a, ':') === false) {
        $n = ip2long($a);
        foreach (array(array('100.64.0.0', 10), array('192.0.0.0', 24), array('198.18.0.0', 15), array('0.0.0.0', 8), array('224.0.0.0', 4)) as $r) {
            $m = -1 << (32 - $r[1]);
            if (($n & $m) === (ip2long($r[0]) & $m)) { return false; }
        }
    }
    return true;
}
// Returns array(url, host, port, pinned ip) or an error string.
function check_url($url) {
    $p = parse_url($url);
    if (!$p || !isset($p['scheme'], $p['host']) || !in_array(strtolower($p['scheme']), array('http', 'https'), true)) { return 'Only http:// and https:// addresses can be checked.'; }
    if (isset($p['user']) || isset($p['pass'])) { return 'Addresses with a user name or password are not allowed.'; }
    $host = strtolower(rtrim($p['host'], '.'));
    if (function_exists('idn_to_ascii') && preg_match('/[^\x20-\x7e]/', $host)) { $a = idn_to_ascii($host, IDNA_DEFAULT, INTL_IDNA_VARIANT_UTS46); if ($a !== false) { $host = $a; } }
    if (filter_var($host, FILTER_VALIDATE_IP) || !preg_match('/^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9]$/', $host)) { return 'Enter a public web address with a domain name.'; }
    $port = isset($p['port']) ? (int) $p['port'] : (strtolower($p['scheme']) === 'https' ? 443 : 80);
    if (!in_array($port, array(80, 443, 8080, 8443), true)) { return 'Only ports 80, 443, 8080 and 8443 are allowed.'; }
    $ips = array();
    $rec = @dns_get_record($host, DNS_A | DNS_AAAA);
    if (is_array($rec)) { foreach ($rec as $r) { if (isset($r['ip'])) { $ips[] = $r['ip']; } if (isset($r['ipv6'])) { $ips[] = $r['ipv6']; } } }
    if (!$ips) { return 'The domain name ' . $host . ' does not resolve.'; }
    foreach ($ips as $a) { if (!is_public_ip($a)) { return 'The domain resolves to a private or reserved address, so it can’t be checked from here.'; } }
    $v4 = array_values(array_filter($ips, function ($a) { return strpos($a, ':') === false; }));
    return array($url, $host, $port, $v4 ? $v4[0] : $ips[0]);
}
function fetch($target, $max, &$truncated) {
    list($url, $host, $port, $pin) = $target;
    $body = ''; $truncated = false; $headers = array();
    $ch = curl_init($url);
    curl_setopt_array($ch, array(
        CURLOPT_RESOLVE => array($host . ':' . $port . ':' . (strpos($pin, ':') !== false ? '[' . $pin . ']' : $pin)),
        CURLOPT_FOLLOWLOCATION => false, CURLOPT_PROTOCOLS => CURLPROTO_HTTP | CURLPROTO_HTTPS,
        CURLOPT_SSL_VERIFYPEER => true, CURLOPT_SSL_VERIFYHOST => 2, CURLOPT_CONNECTTIMEOUT => 4, CURLOPT_TIMEOUT => 6, CURLOPT_ENCODING => '',
        CURLOPT_USERAGENT => 'Mozilla/5.0 (compatible; Toolboxar link preview checker; +https://toolboxar.com/link-preview-checker/)',
        CURLOPT_HTTPHEADER => array('Accept: text/html,application/xhtml+xml,image/*;q=0.8,*/*;q=0.5'),
        CURLOPT_HEADERFUNCTION => function ($c, $line) use (&$headers) {
            $p = strpos($line, ':');
            if ($p !== false) { $k = strtolower(trim(substr($line, 0, $p))); if (in_array($k, array('content-type', 'content-length', 'location', 'x-robots-tag'), true)) { $headers[$k] = trim(substr($line, $p + 1)); } }
            return strlen($line);
        },
        CURLOPT_WRITEFUNCTION => function ($c, $chunk) use (&$body, &$truncated, $max) {
            if (strlen($body) + strlen($chunk) > $max) { $body .= substr($chunk, 0, $max - strlen($body)); $truncated = true; return 0; }
            $body .= $chunk; return strlen($chunk);
        },
    ));
    $ok = curl_exec($ch);
    $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
    $err = ($ok === false && !$truncated) ? curl_error($ch) : '';
    curl_close($ch);
    return array($status, $headers, $body, $err);
}

$mode = isset($_GET['mode']) ? (string) $_GET['mode'] : 'page';
$url = isset($_GET['url']) ? trim((string) $_GET['url']) : '';
if (strlen($url) > 2000) { out(400, array('error' => 'That address is too long.')); }
if (!preg_match('#^https?://#i', $url)) { $url = 'https://' . $url; }
$max = $mode === 'image' ? 8 * 1024 * 1024 : 1024 * 1024;
$hops = array();
for ($i = 0; $i <= 5; $i++) {
    $t = check_url($url);
    if (is_string($t)) { out(200, array('url' => $url, 'hops' => $hops, 'error' => $t)); }
    $t0 = microtime(true);
    list($status, $headers, $body, $err) = fetch($t, $max, $truncated);
    $ms = (int) round((microtime(true) - $t0) * 1000);
    if ($err !== '') { out(200, array('url' => $url, 'hops' => $hops, 'error' => 'The request failed: ' . $err)); }
    if ($status >= 300 && $status < 400 && isset($headers['location'])) {
        $hops[] = array('url' => $url, 'status' => $status);
        $loc = $headers['location'];
        if (!preg_match('#^https?://#i', $loc)) {
            $b = parse_url($url);
            $loc = $b['scheme'] . '://' . $b['host'] . (isset($b['port']) ? ':' . $b['port'] : '') . ($loc !== '' && $loc[0] === '/' ? $loc : rtrim(dirname(isset($b['path']) ? $b['path'] : '/'), '/') . '/' . $loc);
        }
        $url = $loc;
        continue;
    }
    break;
}
if ($i > 5) { out(200, array('url' => $url, 'hops' => $hops, 'error' => 'More than 5 redirects.')); }
$res = array('url' => $url, 'hops' => $hops, 'status' => $status, 'type' => isset($headers['content-type']) ? $headers['content-type'] : '', 'ms' => $ms,
    'robots' => isset($headers['x-robots-tag']) ? $headers['x-robots-tag'] : '');
if ($mode === 'image') {
    $res['bytes'] = $truncated ? null : strlen($body);
    $res['tooLarge'] = $truncated;
    $info = $body !== '' ? @getimagesizefromstring($body) : false;
    if ($info) { $res['width'] = $info[0]; $res['height'] = $info[1]; $res['mime'] = $info['mime']; }
    out(200, $res);
}
// Only the head matters for link previews; cut after </head> to keep the answer small.
$end = stripos($body, '</head>');
$res['html'] = $end !== false ? substr($body, 0, $end + 7) : substr($body, 0, 300000);
$res['truncated'] = $truncated && $end === false;
out(200, $res);
