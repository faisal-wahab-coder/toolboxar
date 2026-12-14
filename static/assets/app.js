/* Toolboxar shared helpers */
(function(){
  var root=document.documentElement;
  try{var t=localStorage.getItem('tbx-theme');if(t)root.setAttribute('data-theme',t);}catch(e){}
  document.addEventListener('DOMContentLoaded',function(){
    var tb=document.getElementById('themeBtn');
    if(tb)tb.addEventListener('click',function(){
      var dark=root.getAttribute('data-theme')==='dark'||(!root.getAttribute('data-theme')&&matchMedia('(prefers-color-scheme: dark)').matches);
      var n=dark?'light':'dark';root.setAttribute('data-theme',n);try{localStorage.setItem('tbx-theme',n)}catch(e){}
    });
    var mb=document.getElementById('menuBtn');
    if(mb)mb.addEventListener('click',function(){document.getElementById('nav').classList.toggle('open')});
    // home search + filter
    var q=document.getElementById('q');
    if(q){
      var cards=[].slice.call(document.querySelectorAll('[data-tool]'));
      var filter=function(){
        var v=q.value.trim().toLowerCase();
        cards.forEach(function(c){c.classList.toggle('hidden',v&&c.getAttribute('data-tool').indexOf(v)<0)});
        document.querySelectorAll('[data-group]').forEach(function(g){
          var vis=g.querySelectorAll('[data-tool]:not(.hidden)').length;g.classList.toggle('hidden',!vis);
        });
      };
      q.addEventListener('input',filter);
      var p=new URLSearchParams(location.search).get('q');if(p){q.value=p;filter();}
    }
  });
})();
var TBX={
  $:function(id){return document.getElementById(id)},
  num:function(id){var v=parseFloat(String(document.getElementById(id).value).replace(/,/g,''));return isNaN(v)?0:v},
  money:function(n,d){d=d===undefined?2:d;return (n<0?'-':'')+'$'+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d})},
  fmt:function(n,d){d=d===undefined?2:d;return Number(n).toLocaleString('en-US',{maximumFractionDigits:d})},
  toast:function(m){var t=document.querySelector('.toast');if(!t){t=document.createElement('div');t.className='toast';document.body.appendChild(t)}t.textContent=m;t.classList.add('show');setTimeout(function(){t.classList.remove('show')},1600)},
  copy:function(text){(navigator.clipboard?navigator.clipboard.writeText(text):Promise.reject()).then(function(){TBX.toast('Copied to clipboard')},function(){var a=document.createElement('textarea');a.value=text;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();TBX.toast('Copied to clipboard')})},
  download:function(blob,name){var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1500)},
  size:function(b){if(b<1024)return b+' B';if(b<1048576)return (b/1024).toFixed(1)+' KB';return (b/1048576).toFixed(2)+' MB'},
  esc:function(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})},
  csv:function(rows){return rows.map(function(r){return r.map(function(c){c=String(c);return /[",\n]/.test(c)?'"'+c.replace(/"/g,'""')+'"':c}).join(',')}).join('\n')},
  dropzone:function(el,input,onFiles){
    el.addEventListener('click',function(){input.click()});
    input.addEventListener('change',function(){onFiles([].slice.call(input.files));input.value=''});
    ['dragenter','dragover'].forEach(function(e){el.addEventListener(e,function(ev){ev.preventDefault();el.classList.add('over')})});
    ['dragleave','drop'].forEach(function(e){el.addEventListener(e,function(ev){ev.preventDefault();el.classList.remove('over')})});
    el.addEventListener('drop',function(ev){onFiles([].slice.call(ev.dataTransfer.files))});
  },
  loadImage:function(file){return new Promise(function(res,rej){var i=new Image();i.onload=function(){res(i)};i.onerror=rej;i.src=URL.createObjectURL(file)})},
  canvasBlob:function(c,type,q){return new Promise(function(res){c.toBlob(res,type,q)})},
  amort:function(P,annualRate,months){
    var r=annualRate/100/12,pay=r?P*r/(1-Math.pow(1+r,-months)):P/months,bal=P,rows=[];
    for(var i=1;i<=months;i++){var int=bal*r,pr=pay-int;bal=Math.max(0,bal-pr);rows.push([i,pay,pr,int,bal]);}
    return {payment:pay,rows:rows,total:pay*months,interest:pay*months-P};
  }
};

/* ---------------------------------------------------------------------------
   Google Analytics events (GA4). Privacy rule: never send what a visitor types,
   pastes or uploads (no input values, no file names, no tokens). Only page paths,
   our own button/link labels, file types and counts are sent.
   Events: tool_use (key event, once per page view), tool_result, tool_action,
   copy_result, tool_download, file_selected, internal_link, email_click,
   faq_open, search, search_no_results, scroll_depth, theme_toggle, menu_open,
   page_not_found, js_error. page_type is added to every event.
--------------------------------------------------------------------------- */
(function(){
  var P=location.pathname;
  var pageType=P==='/'?'home':/^\/holidays\/.+/.test(P)?'holiday':P==='/holidays/'?'holiday_hub':/^\/currency\/.+/.test(P)?'currency_pair':
    /^\/category\//.test(P)||P==='/all-tools/'?'category':/^\/(about|contact|privacy-policy|terms|disclaimer)\//.test(P)?'info':'tool';
  if(/^Page not found/.test(document.title)) pageType='not_found';
  function ev(name,params){
    if(typeof window.gtag!=='function') return;
    params=params||{}; params.page_type=pageType; window.gtag('event',name,params);
  }
  function short(t,n){return String(t||'').replace(/\s+/g,' ').trim().slice(0,n||60);}
  function ext(name){var m=/\.([a-z0-9]{1,5})$/i.exec(String(name||''));return m?m[1].toLowerCase():'unknown';}
  window.TBX_EV=ev; window.TBX_PT=pageType;


  function init(){
    // 404 page
    if(pageType==='not_found') ev('page_not_found',{missing_path:P.slice(0,100),referrer_host:document.referrer?short(new URL(document.referrer).hostname,60):'(none)'});

    var panel=document.getElementById('tool');
    if(panel){
      // tool_use: the key event, unchanged (once per page view, first real use).
      var used=false;
      var use=function(how){ if(used) return; used=true; ev('tool_use',{tool_path:P,interaction:how}); };
      var actions={};
      panel.addEventListener('click',function(e){
        var b=e.target.closest('button,.btn,[role=button],a[download]'); if(!b) return;
        use('click');
        var label=short(b.getAttribute('aria-label')||b.textContent,40)||'(icon)';
        if(!actions[label]){actions[label]=1; ev('tool_action',{tool_path:P,action_label:label});}
        if(/^copy\b/i.test(label)) ev('copy_result',{tool_path:P,action_label:label});
      },true);
      panel.addEventListener('change',function(e){
        if(e.target.type==='file'){ use('file'); var f=[].slice.call(e.target.files||[]);
          if(f.length) ev('file_selected',{tool_path:P,file_count:f.length,file_extension:ext(f[0].name)}); }
        else use('change');
      },true);
      var typed=0; panel.addEventListener('input',function(){ if(++typed===3) use('typing'); },true);
      document.addEventListener('drop',function(e){ use('file'); var f=e.dataTransfer?[].slice.call(e.dataTransfer.files||[]):[];
        if(f.length) ev('file_selected',{tool_path:P,file_count:f.length,file_extension:ext(f[0].name),method:'drop'}); },true);
      // tool_result: the result area changed after the visitor used the tool.
      var shown=false;
      var mo=new MutationObserver(function(){ if(used&&!shown){shown=true; ev('tool_result',{tool_path:P}); mo.disconnect();} });
      [].slice.call(panel.querySelectorAll('.result,[aria-live],output,#out,table,pre,canvas,img')).forEach(function(el){
        mo.observe(el,{childList:true,subtree:true,characterData:true,attributes:el.tagName==='IMG'||el.tagName==='CANVAS'});
      });
      if(!panel.querySelector('.result,[aria-live],output,#out')) mo.observe(panel,{childList:true,subtree:true});
    }

    // Link clicks: internal (with where on the page) and email.
    document.addEventListener('click',function(e){
      var a=e.target.closest('a[href]'); if(!a) return;
      var href=a.getAttribute('href');
      if(/^mailto:/i.test(href)){ ev('email_click',{email_box:short(href.slice(7).split('@')[0],30)}); return; }
      var u; try{u=new URL(a.href);}catch(x){return;}
      if(a.hasAttribute('download')){ ev('tool_download',{tool_path:P,file_extension:ext(a.getAttribute('download')||u.pathname)}); return; }
      if(u.protocol==='blob:'||u.protocol==='data:') return;
      if(u.hostname!==location.hostname) return; // outbound clicks: GA enhanced measurement
      var loc=a.closest('.site-header,.nav')?'header':a.closest('.site-footer')?'footer':a.closest('.crumbs')?'breadcrumb':
        a.closest('.sidebar')?'sidebar':a.closest('.qa')?'quick_answer':a.closest('#tool')?'tool_panel':
        a.closest('.cat-tile')?'category_tile':a.closest('.card,.grid')?'tool_grid':a.closest('.faq')?'faq':a.closest('.content,article')?'content':'other';
      ev('internal_link',{link_location:loc,link_url:u.pathname,link_text:short(a.textContent,60)});
    },true);

    // FAQ opens (question text is our own content).
    [].slice.call(document.querySelectorAll('details')).forEach(function(d){
      d.addEventListener('toggle',function(){ if(d.open){ var s=d.querySelector('summary'); ev('faq_open',{faq_question:short(s?s.textContent:'',100)}); } });
    });

    // Home page tool search (what people look for, debounced).
    var q=document.getElementById('q');
    if(q){ var t=null,last='';
      q.addEventListener('input',function(){ clearTimeout(t); t=setTimeout(function(){
        var v=short(q.value.toLowerCase(),50); if(v.length<2||v===last) return; last=v;
        var n=document.querySelectorAll('[data-tool]:not(.hidden)').length;
        ev('search',{search_term:v,results_count:n}); if(!n) ev('search_no_results',{search_term:v});
      },1500); });
    }

    // Scroll depth 25/50/75 (GA's own scroll event covers 90%).
    var marks=[25,50,75],done={};
    window.addEventListener('scroll',function(){
      var h=document.documentElement.scrollHeight-innerHeight; if(h<200) return;
      var pct=Math.round(scrollY/h*100);
      marks.forEach(function(m){ if(pct>=m&&!done[m]){done[m]=1; ev('scroll_depth',{percent_scrolled:m});} });
    },{passive:true});

    var tb=document.getElementById('themeBtn');
    if(tb) tb.addEventListener('click',function(){ setTimeout(function(){ ev('theme_toggle',{theme:document.documentElement.getAttribute('data-theme')||'auto'}); },0); });
    var mb=document.getElementById('menuBtn');
    if(mb) mb.addEventListener('click',function(){ ev('menu_open',{}); });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();

  // Script errors on our own files (first 3 per page), to catch broken tools.
  var errs=0;
  window.addEventListener('error',function(e){
    if(errs>=3||!e.filename||e.filename.indexOf(location.hostname)<0) return; errs++;
    ev('js_error',{error_message:short(e.message,100),error_file:short(e.filename.replace(/^https?:\/\/[^/]+/,'').split('?')[0],80),error_line:e.lineno||0,tool_path:P});
  });
})();
