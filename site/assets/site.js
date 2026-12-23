(function(){
  var d=document, btn=d.getElementById('menu-toggle'), nav=d.getElementById('site-nav');
  btn.addEventListener('click',function(){
    var open=nav.classList.toggle('is-open'); btn.setAttribute('aria-expanded',open?'true':'false');
  });
  var bar=d.getElementById('bar'), brand=d.getElementById('brand');
  if('IntersectionObserver' in window){ new IntersectionObserver(function(en){ bar.classList.toggle('is-stuck',!en[0].isIntersecting); }).observe(brand); }

  var form=d.getElementById('enquiry'); if(!form){ return; }
  var status=d.getElementById('form-status'), type=d.getElementById('f-type');
  var want=(/[?&]cover=([a-z-]+)/.exec(location.search)||[])[1];
  if(want){ [].forEach.call(type.options,function(o){ if(o.getAttribute('data-slug')===want){ type.value=o.value; } }); }
  form.addEventListener('submit',function(ev){
    ev.preventDefault();
    var v=function(n){ return (form.elements[n].value||'').trim(); };
    var lines=['Name: '+v('name'),'Email: '+v('email')];
    if(v('phone')){ lines.push('Phone: '+v('phone')); }
    lines.push('Type of cover: '+v('cover'));
    if(v('message')){ lines.push('',v('message')); }
    var href=form.getAttribute('action')+'?subject='+encodeURIComponent('Request for a quotation: '+v('cover'))+'&body='+encodeURIComponent(lines.join('\n'));
    var a=d.createElement('a'); a.href=href; a.style.display='none'; d.body.appendChild(a);
    try{ a.click(); }catch(err){}
    d.body.removeChild(a);
    status.hidden=false; status.focus();
  });
})();
