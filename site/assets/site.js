(function(){
  var d=document, btn=d.getElementById('menu-toggle'), nav=d.getElementById('site-nav');
  function menu(open){ nav.classList.toggle('is-open',open); btn.setAttribute('aria-expanded',open?'true':'false'); btn.textContent=open?'Close':'Menu'; }
  btn.addEventListener('click',function(){ menu(!nav.classList.contains('is-open')); });
  d.addEventListener('keydown',function(ev){ if(ev.key==='Escape'&&nav.classList.contains('is-open')){ menu(false); btn.focus(); } });
  var bar=d.getElementById('bar'), brand=d.getElementById('brand');
  if('IntersectionObserver' in window){ new IntersectionObserver(function(en){ bar.classList.toggle('is-stuck',!en[0].isIntersecting); }).observe(brand); }

  // Gentle entrance for content below the first screen. Nothing is hidden without this script, or when reduced motion is on.
  if('IntersectionObserver' in window && matchMedia('(prefers-reduced-motion:no-preference)').matches){
    var soon=[].filter.call(d.querySelectorAll('.sched-head,.sched__group,.band li:has(>.sched__row),.split>*,.steps>li,.incl>div,.pair>div,.frame--light,.guides>li,.lists>*,.rows>*,.promise .wrap>*,.reading'),
      function(el){ return el.getBoundingClientRect().top>innerHeight; });
    var show=function(el){ el.classList.add('rv-in'); el.classList.remove('rv'); setTimeout(function(){ el.classList.remove('rv-in'); },700); };
    var io=new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting){ io.unobserve(x.target); show(x.target); } }); },{rootMargin:'100000px 0px -6% 0px'});
    soon.forEach(function(el){ el.classList.add('rv'); io.observe(el); });
    addEventListener('beforeprint',function(){ soon.forEach(function(el){ el.classList.remove('rv'); }); });
  }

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
