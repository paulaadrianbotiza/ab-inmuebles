(function(){
  var root = document.documentElement;
  var motion = root.classList.contains('motion');
  var navEl = document.querySelector('header.nav');
  function setScreen(){ root.style.setProperty('--screen', Math.min(window.innerHeight, 980) + 'px'); root.style.setProperty('--nav', navEl.offsetHeight + 'px'); }
  setScreen();

  // Aparición al entrar en pantalla
  var reveals = document.querySelectorAll('[data-reveal]');
  if (motion && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    reveals.forEach(function(el){ io.observe(el); });
  } else { reveals.forEach(function(el){ el.classList.add('in'); }); }

  // Estancias: la foto fija cambia según el texto que se lee
  var steps = document.querySelectorAll('.story-step'), imgs = document.querySelectorAll('.story-img'), dots = document.querySelectorAll('.dot');
  function setStep(n){
    steps.forEach(function(s,i){ s.classList.toggle('on', i===n); });
    imgs.forEach(function(s,i){ s.classList.toggle('on', i===n); });
    dots.forEach(function(s,i){ s.classList.toggle('on', i===n); });
  }
  if ('IntersectionObserver' in window) {
    var sio = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting) setStep(Number(e.target.getAttribute('data-step'))); }); }, { rootMargin: '-48% 0px -48% 0px', threshold: 0 });
    steps.forEach(function(el){ sio.observe(el); });
  }

  // Progreso de scroll para portada, frase, vídeo y paralaje
  var prog = document.querySelectorAll('[data-progress]'), raf = 0;
  function tick(){
    raf = 0;
    var h = window.innerHeight, scr = Math.min(h, 980);
    prog.forEach(function(el){
      var r = el.getBoundingClientRect(), p;
      if (el.getAttribute('data-progress') === 'pin') { var nav = navEl.offsetHeight; p = (nav - r.top) / Math.max(1, r.height - (scr - nav)); }
      else p = (h * 0.92 - r.top) / (r.height * 0.55 + h * 0.5);
      p = Math.max(0, Math.min(1, p));
      el.style.setProperty('--p', p.toFixed(4));
    });
  }
  if (motion) {
    window.addEventListener('scroll', function(){ if (!raf) raf = requestAnimationFrame(tick); }, { passive: true });
    window.addEventListener('resize', function(){ setScreen(); tick(); });
    tick();
  }

  // Galería horizontal
  var track = document.getElementById('gal-track');
  document.querySelectorAll('[data-scroll]').forEach(function(b){
    b.addEventListener('click', function(){ track.scrollBy({ left: Number(b.getAttribute('data-scroll')) * Math.min(track.clientWidth * 0.8, 600), behavior: 'smooth' }); });
  });

  // Visor de fotos
  var photos = __PHOTOS__;
  var lb = document.getElementById('lb'), lbImg = document.getElementById('lb-img'), lbCap = document.getElementById('lb-cap'), cur = 0, lastFocus = null;
  function show(i){ cur = (i + photos.length) % photos.length; lbImg.src = photos[cur].src; lbImg.alt = photos[cur].alt; lbCap.textContent = photos[cur].label + ' · ' + (cur + 1) + ' / ' + photos.length; }
  function open(i){ lastFocus = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = 'hidden'; document.getElementById('lb-close').focus(); }
  function close(){ lb.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); }
  document.querySelectorAll('[data-open]').forEach(function(b){ b.addEventListener('click', function(){ open(Number(b.getAttribute('data-open'))); }); });
  document.getElementById('lb-close').addEventListener('click', close);
  document.getElementById('lb-prev').addEventListener('click', function(){ show(cur - 1); });
  document.getElementById('lb-next').addEventListener('click', function(){ show(cur + 1); });
  lb.addEventListener('click', function(e){ if (e.target === lb) close(); });
  lb.addEventListener('keydown', function(e){
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(cur - 1);
    else if (e.key === 'ArrowRight') show(cur + 1);
  });

  // Formulario (FormSubmit). Si el envío AJAX falla, se envía de forma clásica.
  var form = document.getElementById('form'), msg = document.getElementById('form-msg');
  form.addEventListener('submit', function(e){
    if (!form.checkValidity()) return;
    e.preventDefault();
    var btn = form.querySelector('button[type=submit]');
    btn.disabled = true; msg.className = 'msg'; msg.textContent = 'Enviando…';
    var data = {}; new FormData(form).forEach(function(v,k){ data[k] = v; });
    fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
      .then(function(r){ return r.json().then(function(j){ if (!r.ok || String(j.success) !== 'true') throw new Error(j.message || 'Error'); }); })
      .then(function(){ form.reset(); msg.textContent = 'Gracias. Te llamaremos en breve para concertar la visita.'; btn.disabled = false; })
      .catch(function(err){
        console.error('[Formulario]', err.message);
        if (/activ/i.test(err.message)) { msg.className = 'msg err'; msg.textContent = 'El formulario está pendiente de activación. Mientras tanto, llámanos al __TEL__.'; btn.disabled = false; }
        else { form.submit(); }
      });
  });

  // Compartir
  var shareText = __SHARE__;
  var wa = document.getElementById('share-wa'), cp = document.getElementById('share-copy');
  if (wa) wa.href = 'https://wa.me/?text=' + encodeURIComponent(shareText + ' ' + location.href.split('#')[0]);
  if (cp) cp.addEventListener('click', function(){
    var url = location.href.split('#')[0];
    function ok(){ cp.textContent = 'Enlace copiado'; setTimeout(function(){ cp.textContent = 'Copiar enlace'; }, 2500); }
    if (navigator.clipboard) navigator.clipboard.writeText(url).then(ok, function(){ prompt('Copia el enlace:', url); });
    else prompt('Copia el enlace:', url);
  });
})();
