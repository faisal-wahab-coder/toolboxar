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

/* GA4 key event "tool_use": sent once per page view, the first time a visitor
   actually uses the tool (a button, a file, or typing into it). Only the page
   path is sent, never what the visitor typed or uploaded. */
(function(){ function init(){
  var panel=document.getElementById('tool'); if(!panel) return;
  var sent=false;
  function fire(how){
    if(sent||typeof window.gtag!=='function') return; sent=true;
    window.gtag('event','tool_use',{tool_path:location.pathname,interaction:how});
  }
  panel.addEventListener('click',function(e){ if(e.target.closest('button,.btn,[role=button],a[download]')) fire('click'); },true);
  panel.addEventListener('change',function(e){ if(e.target.type==='file') fire('file'); else fire('change'); },true);
  var typed=0; panel.addEventListener('input',function(){ if(++typed===3) fire('typing'); },true);
  document.addEventListener('drop',function(){ fire('file'); },true);
} if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init(); })();
