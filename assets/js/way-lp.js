/* ==========================================================
   WAY GROUP — Script compartilhado das landing pages
   Lê a configuração de window.WAY_LP (definida em cada página).
   ========================================================== */
(function () {
  var cfg = window.WAY_LP || {};

  /* ---------- Vídeo do YouTube ----------
     Aceita o link inteiro (watch?v=, youtu.be/, shorts/, embed/) ou só o ID. */
  function youtubeId(input) {
    if (!input) return "";
    input = String(input).trim();
    if (/^[\w-]{11}$/.test(input)) return input;
    var m = input.match(/(?:v=|youtu\.be\/|embed\/|shorts\/|live\/)([\w-]{11})/);
    return m ? m[1] : "";
  }

  document.querySelectorAll("[data-video]").forEach(function (box) {
    var id = youtubeId(box.getAttribute("data-video") || cfg.youtube);
    if (!id) return; // mantém o aviso "vídeo em breve"

    box.innerHTML =
      '<img class="video__thumb" alt="" loading="lazy" src="https://i.ytimg.com/vi/' + id + '/maxresdefault.jpg" ' +
      "onload=\"if(this.naturalWidth<=120&&this.src.indexOf('maxres')>-1)this.src='https://i.ytimg.com/vi/" + id + "/hqdefault.jpg'\" " +
      "onerror=\"this.onerror=null;this.src='https://i.ytimg.com/vi/" + id + "/hqdefault.jpg'\">" +
      '<button class="video__play" type="button" aria-label="Assistir ao vídeo">' +
      '<span><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></span></button>';

    box.querySelector(".video__play").addEventListener("click", function () {
      box.innerHTML =
        '<iframe src="https://www.youtube-nocookie.com/embed/' + id +
        '?autoplay=1&rel=0&modestbranding=1" title="Vídeo Way Group" ' +
        'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>';
    });
  });

  /* ---------- Links de WhatsApp ---------- */
  var waNumber = String(cfg.whatsapp || "").replace(/\D/g, "");
  var waLink = waNumber
    ? "https://wa.me/" + waNumber + "?text=" + encodeURIComponent(cfg.mensagem || "Olá! Vim pelo site da Way Group.")
    : "#contato";
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.setAttribute("href", waLink);
    if (waNumber) { a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener"); }
  });

  /* ---------- Menu mobile ---------- */
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open);
    });
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { nav.classList.remove("is-open"); toggle.setAttribute("aria-expanded", false); });
    });
  }

  /* ---------- Animação de entrada ---------- */
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-in"); });
  }

  var reduz = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Rolagem suave (Lenis) — dá o "deslizar" contínuo que as animações de rolagem precisam ---------- */
  var lenis = null;
  if (window.Lenis && !reduz) {
    var toque = window.matchMedia("(pointer: coarse)").matches;
    lenis = new Lenis({
      duration: toque ? 1.0 : 1.5,
      easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); },
      smoothWheel: true,
      wheelMultiplier: .85,
      touchMultiplier: 1.2
    });
    (function quadro(t) { lenis.raf(t); requestAnimationFrame(quadro); })(performance.now());
    // links internos (#secao) rolam pelo Lenis, descontando o header fixo
    document.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function (e) {
        var id = a.getAttribute("href");
        if (id.length < 2 || a.hasAttribute("data-wa")) return;
        var alvo = document.querySelector(id);
        if (!alvo) return;
        e.preventDefault();
        lenis.scrollTo(alvo, { offset: -76 });
      });
    });
  }

  /* ---------- Itens de uma mesma lista entram em sequência ---------- */
  document.querySelectorAll(".pains, .pillars, .steps, .audience, .compare, .team, .crew__row").forEach(function (grupo) {
    grupo.querySelectorAll(":scope > .reveal").forEach(function (el, i) {
      el.style.transitionDelay = (i * 0.09) + "s";
      // depois que entrou, tira o atraso para o hover responder na hora
      el.addEventListener("transitionend", function limpa(ev) {
        if (ev.propertyName === "opacity") { el.style.transitionDelay = ""; el.removeEventListener("transitionend", limpa); }
      });
    });
  });

  /* ---------- Linhas douradas se desenhando ao aparecer ---------- */
  if (!reduz && "IntersectionObserver" in window) {
    var paths = document.querySelectorAll(".swoosh:not(.swoosh--scrub):not(.swoosh--hero) path");
    var ioLinha = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          var p = e.target.querySelector("path");
          requestAnimationFrame(function () { p.classList.add("is-drawn"); });
          ioLinha.unobserve(e.target);
        }
      });
    }, { threshold: 0.2 });
    paths.forEach(function (p) {
      p.setAttribute("pathLength", "1");
      p.classList.add("is-drawable");
      ioLinha.observe(p.closest("svg"));
    });
  }

  /* ---------- Números do topo contando ---------- */
  if (!reduz) {
    document.querySelectorAll(".hero__proof strong").forEach(function (el) {
      var m = el.textContent.match(/^(\d+)(.*)$/);
      if (!m) return;
      var alvo = +m[1], resto = m[2], n = 0;
      el.textContent = "0" + resto;
      setTimeout(function () {
        var t = setInterval(function () {
          n++; el.textContent = n + resto;
          if (n >= alvo) clearInterval(t);
        }, 110);
      }, 700);
    });
  }

  /* ==========================================================
     ANIMAÇÕES POR ROLAGEM — tudo acompanha a posição do scroll
     ========================================================== */
  var vh = window.innerHeight;
  var cenas = [];
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  // 0 quando o topo do elemento está em "de" (fração da tela), 1 quando chega em "ate"
  function entrada(r, de, ate) { return clamp((vh * de - r.top) / (vh * (de - ate))); }
  function cena(el, fn) { if (el) cenas.push({ el: el, fn: fn }); }
  var desktop = window.matchMedia("(min-width: 981px)");

  /* Entregas: linha do tempo — o dourado preenche a linha conforme a rolagem
     e cada bolinha acende quando a linha chega no centro da frente (e fica acesa) */
  document.querySelectorAll("[data-timeline]").forEach(function (tl) {
    var track = tl.querySelector(".timeline__track"), fill = tl.querySelector(".timeline__fill");
    var itens = [].slice.call(tl.querySelectorAll(".tl-item"));
    if (reduz) { itens.forEach(function (it) { it.classList.add("is-on"); }); return; }
    tl.classList.add("is-armed");
    fill.style.transform = "scaleY(0)";
    var alvo = 0, atual = 0, rodando = false;
    function pintar() {
      var t = track.getBoundingClientRect(), h = t.height || 1;
      fill.style.transform = "scaleY(" + Math.min(1, atual / h).toFixed(4) + ")";
      itens.forEach(function (it) {
        if (it.classList.contains("is-on")) return;          // depois de acesa, fica acesa
        var d = it.querySelector(".tl-item__dot").getBoundingClientRect();
        if (atual >= d.top + d.height / 2 - t.top) it.classList.add("is-on");
      });
    }
    function passo() {
      atual += (alvo - atual) * .14;
      if (Math.abs(alvo - atual) < .5) { atual = alvo; rodando = false; } else requestAnimationFrame(passo);
      pintar();
    }
    cena(tl, function () {
      var t = track.getBoundingClientRect();
      // a ponta da linha acompanha ~60% da altura da tela
      alvo = Math.max(0, Math.min(t.height, vh * .6 - t.top));
      if (!rodando) { rodando = true; requestAnimationFrame(passo); }
    });
  });

  /* O caminho "abre" na cor: círculo dourado cresce a partir da ponta do tubo e toma a seção seguinte */
  document.querySelectorAll("[data-open]").forEach(function (sec) {
    var jb = document.querySelector("[data-timeline] .timeline__track");
    sec.classList.add("is-scrub");
    if (reduz) { sec.style.setProperty("--p", 1); return; }
    cena(sec, function (r) {
      if (jb) {
        var j = jb.getBoundingClientRect();
        var x = j.left + j.width / 2 - r.left;
        sec.style.setProperty("--ox", x.toFixed(1) + "px");
      }
      sec.style.setProperty("--p", entrada(r, .72, .12).toFixed(4));
    });
  });

  if (!reduz) {
    /* Títulos sobem de trás de uma "máscara" */
    document.querySelectorAll("main h2").forEach(function (h) {
      if (h.closest(".final-cta")) return;
      h.innerHTML = '<span class="rise"><span class="rise__in">' + h.innerHTML + "</span></span>";
      var inn = h.querySelector(".rise__in");
      cena(h, function (r) { inn.style.transform = "translateY(" + ((1 - entrada(r, .98, .72)) * 105).toFixed(2) + "%)"; });
    });

    /* Hero: foto desce mais devagar e o texto sobe e some */
    var heroBg = document.querySelector(".hero__bg"), heroTxt = document.querySelector(".hero__grid");
    cena(document.querySelector(".hero"), function (r) {
      var y = Math.max(0, -r.top);
      if (y > vh * 1.2) return;
      if (heroBg) heroBg.style.translate = "0 " + (y * .3).toFixed(1) + "px";
      if (heroTxt) { heroTxt.style.translate = "0 " + (-y * .15).toFixed(1) + "px"; heroTxt.style.opacity = clamp(1 - y / (vh * .7)).toFixed(3); }
    });

    /* Time: círculo marinho cresce até tomar a seção; cartões sobem em alturas diferentes */
    var time = document.querySelector(".team-section");
    if (time) {
      time.classList.add("is-scrub");
      cena(time, function (r) { time.style.setProperty("--r", (entrada(r, 1, .15) * 150).toFixed(1) + "%"); });
      time.querySelectorAll(".team .member").forEach(function (m, i) {
        cena(m, function (r) { m.style.translate = "0 " + ((1 - entrada(r, 1.05, .55)) * (90 + (i % 4) * 60)).toFixed(1) + "px"; });
      });
      // consultores: entram em "onda", um depois do outro
      time.querySelectorAll(".crew .member").forEach(function (m, i) {
        cena(m, function (r) {
          var p = entrada(r, 1.02 + i * .04, .62 + i * .04);
          m.style.translate = "0 " + ((1 - p) * 70).toFixed(1) + "px"; m.style.opacity = (.15 + p * .85).toFixed(3);
        });
      });
    }

    /* Linhas douradas: seguem a rolagem com suavização (mesmo "atraso" do caminho das frentes) */
    function suave(aplicar) {
      var alvo = 0, atual = 0, rodando = false;
      function passo() {
        atual += (alvo - atual) * .085;
        if (Math.abs(alvo - atual) < .0005) { atual = alvo; rodando = false; } else requestAnimationFrame(passo);
        aplicar(atual);
      }
      return function (v) { alvo = v; if (!rodando) { rodando = true; requestAnimationFrame(passo); } };
    }

    // seção 2: o tubo se desenha conforme a seção passa
    document.querySelectorAll(".swoosh--scrub path").forEach(function (p) {
      p.classList.remove("is-drawable", "is-drawn");
      p.setAttribute("pathLength", "1");
      p.style.strokeDasharray = "1 2"; p.style.strokeDashoffset = "1"; p.style.transition = "none";
      var ir = suave(function (v) { p.style.strokeDashoffset = (1 - v).toFixed(4); });
      cena(p.closest("svg"), function (r) { ir(entrada(r, 1, .25)); });
    });

    // hero: o tubo se desenha uma única vez ao abrir a página e depois fica completo, parado
    var linhaHero = document.querySelector(".swoosh--hero path");
    if (linhaHero) {
      linhaHero.setAttribute("pathLength", "1");
      linhaHero.style.strokeDasharray = "1 2"; linhaHero.style.strokeDashoffset = "1";
      var desenho = 0;
      var pintarHero = function () { linhaHero.style.strokeDashoffset = (1 - desenho).toFixed(4); };
      var t0 = null;
      (function entra(t) {
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0 - 450) / 1700);          // começa depois do título
        desenho = k <= 0 ? 0 : 1 - Math.pow(1 - k, 3);       // desacelera no fim
        pintarHero();
        if (k < 1) requestAnimationFrame(entra);
      })(performance.now());
    }

    /* CTA final cresce ao chegar */
    var cta = document.querySelector(".final-cta");
    cena(cta, function (r) { var p = entrada(r, 1, .55); cta.style.scale = (.9 + p * .1).toFixed(4); });

    /* Rodapé: marca gigante sobe do fundo */
    var giant = document.querySelector(".footer__giant span");
    cena(giant, function (r) { giant.style.translate = "0 " + ((1 - entrada(r, 1.15, .75)) * 60).toFixed(1) + "%"; });
  }

  var pedido = false;
  function rodar() {
    pedido = false; vh = window.innerHeight;
    cenas.forEach(function (c) { c.fn(c.el.getBoundingClientRect()); });
  }
  function pedir() { if (!pedido) { pedido = true; requestAnimationFrame(rodar); } }
  window.addEventListener("scroll", pedir, { passive: true });
  window.addEventListener("resize", pedir);
  rodar();

  /* ---------- Mapa do CTA: ativa ao clicar, desativa ao sair ---------- */
  document.querySelectorAll("[data-mapa]").forEach(function (m) {
    m.addEventListener("click", function () { m.classList.add("is-active"); });
    m.addEventListener("mouseleave", function () { m.classList.remove("is-active"); });
  });

  /* ---------- Header com sombra ao rolar ---------- */
  var header = document.querySelector(".header");
  if (header) {
    var aoRolar = function () { header.classList.toggle("is-scrolled", window.scrollY > 10); };
    window.addEventListener("scroll", aoRolar, { passive: true });
    aoRolar();
  }

  /* ---------- Ano no rodapé ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
