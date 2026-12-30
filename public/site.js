(function(){
  var s=document.querySelector('.pick');if(!s)return;
  document.documentElement.classList.add('js');
  var tabs=[].slice.call(s.querySelectorAll('[role=tab]')),panels=[].slice.call(s.querySelectorAll('.task'));
  s.querySelector('.opts').hidden=false;
  function show(i,focus){
    tabs.forEach(function(t,j){t.setAttribute('aria-selected',i===j);t.tabIndex=i===j?0:-1;panels[j].hidden=i!==j;});
    s.className='pick band '+tabs[i].dataset.c;if(focus)tabs[i].focus();
  }
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(){show(i);});
    t.addEventListener('keydown',function(e){
      var d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];
      if(d){e.preventDefault();show((i+d+tabs.length)%tabs.length,true);}
    });
  });
  show(0);
})();
(function(){
  var menus=[].slice.call(document.querySelectorAll('details.menu'));
  function reveal(h){var d=h&&h.length>1&&document.getElementById(h.slice(1));if(d&&d.tagName==='DETAILS')d.open=true;}
  reveal(location.hash);
  window.addEventListener('hashchange',function(){reveal(location.hash);});
  document.addEventListener('click',function(e){
    var a=e.target.closest('a');
    menus.forEach(function(m){if(a||!m.contains(e.target))m.open=false;});
    if(a)reveal(a.hash);
  });
  document.addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    menus.forEach(function(m){if(m.open){m.open=false;m.querySelector('summary').focus();}});
  });
})();
(function(){
  var f=document.querySelector('.form');if(!f)return;
  var out=document.querySelector('.sent'),btn=f.querySelector('[type=submit]'),want=[].slice.call(f.querySelectorAll('[data-want]'));
  function check(){want[0].setCustomValidity(want.some(function(w){return w.checked;})?'':f.dataset.choose);}
  want.forEach(function(w){w.addEventListener('change',check);});check();
  f.addEventListener('submit',function(e){
    e.preventDefault();
    if(!/(^|\.)(brigvanti\.com|netlify\.app)$/.test(location.hostname)){out.textContent=f.dataset.preview;return;}
    btn.disabled=true;out.textContent=f.dataset.busy;
    fetch(location.pathname,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
      .then(function(r){if(!r.ok)throw new Error(r.status);f.hidden=true;out.textContent=f.dataset.ok;out.focus();})
      .catch(function(){out.textContent=f.dataset.fail;btn.disabled=false;});
  });
})();
