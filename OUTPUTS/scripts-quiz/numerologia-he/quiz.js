<script>
var RIN = (function () {
  var PYTH = { "א":1,"ב":2,"ג":3,"ד":4,"ה":5,"ו":6,"ז":7,"ח":8,"ט":9,"י":1,"כ":2,"ך":2,"ל":3,"מ":4,"ם":4,"נ":5,"ן":5,"ס":6,"ע":7,"פ":8,"ף":8,"צ":9,"ץ":9,"ק":1,"ר":2,"ש":3,"ת":4, A:1,B:2,C:3,D:4,E:5,F:6,G:7,H:8,I:9,J:1,K:2,L:3,M:4,N:5,O:6,P:7,Q:8,R:9,S:1,T:2,U:3,V:4,W:5,X:6,Y:7,Z:8 };
  var MAESTROS = [11, 22, 33, 44, 88];
  var BLOQ = [8, 5, 1];
  function soma(str) { return String(str).split("").reduce(function (a, d) { return a + (Number(d) || 0); }, 0); }
  function reduz(n) { n = Number(n) || 0; while (n > 9) n = soma(n); return n; }
  function pad(n) { return String(n).padStart(2, "0"); }
  function limpia(s) { return String(s || "").replace(/œ/g, "oe").replace(/Œ/g, "OE").replace(/æ/g, "ae").replace(/Æ/g, "AE").replace(/ß/g, "ss").normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function palabras(nome) {
    return String(nome || "").trim().split(/\s+/).map(function (w) {
      return limpia(w).replace(/[^A-Za-zא-ת]/g, "").toUpperCase().split("").map(function (ch) { return { ch: ch, v: PYTH[ch] || 0 }; });
    }).filter(function (w) { return w.length; });
  }
  function sumaNombre(nome) { var s = 0; palabras(nome).forEach(function (w) { w.forEach(function (l) { s += l.v; }); }); return s; }
  function destino(d, m, a) {
    var dS = pad(d), mS = pad(m), aS = String(a);
    var sD = soma(dS), rD = reduz(sD), sM = soma(mS), rM = reduz(sM), sA = soma(aS), rA = reduz(sA);
    var tot = rD + rM + rA;
    return { dS: dS, mS: mS, aS: aS, sD: sD, rD: rD, sM: sM, rM: rM, sA: sA, rA: rA, total: tot, destino: reduz(tot) };
  }
  function maestro(nome, d, m, a) {
    var k = (sumaNombre(nome) * 7 + Number(d) * 3 + Number(m) * 5 + Number(a)) % 5;
    return MAESTROS[k];
  }
  return { PYTH: PYTH, BLOQ: BLOQ, MAESTROS: MAESTROS, soma: soma, reduz: reduz, pad: pad, palabras: palabras, sumaNombre: sumaNombre, destino: destino, maestro: maestro, limpia: limpia };
})();
</script>
<script>
var BOTON_SEG = @@SEG@@;

var CFG = {
  producto: "הטקס העתיק של הנומרולוגיה ההודית", precio: 16.9, moneda: "USD", checkout: "/checkout",
  img_anaya: "@@ANAYA@@",
  img_777: "@@777@@",
  t: {
    mesi: ["ינואר","פברואר","מרץ","אפריל","מאי","יוני","יולי","אוגוסט","ספטמבר","אוקטובר","נובמבר","דצמבר"],
    portada: { kicker: "נומרולוגיה הודית", h1_hi: "3 לילות · 10 דקות", h1: "גלי את מספר המאסטר שלך ושחררי את 3 המספרים הבלתי נראים שעוצרים לך את הכסף",
      sub: "מבחן חינם של 2 דקות והטקס ההודי העתיק של 3 לילות.", guia: "עם <b>אנאיה שארמה</b>, מדריכה לנומרולוגיה הודית",
      stats: [["2", "דקות אורך המבחן"], ["10", "דקות הטקס"], ["3", "לילות של הפעלה"]], reassure: "צריך רק את תאריך הלידה ואת השם שלך.", boton: "להתחיל את המבחן בחינם" },
    capa: { kicker: "נומרולוגיה הודית", h1: "גלי את מספר המאסטר שלך", sub: "המבחן ההודי הזה יחשוף את המספרים שחוסמים את השפע שלך", alt: "אנאיה מחזיקה לוח זהב עם המספר 777", boton: "לגלות את המספר שלי" },
    mes: { h1: "בחרי את חודש הלידה שלך" },
    dia: { h1: "בחרי את יום הלידה שלך", premio_cuerpo: "לתאריך הזה יש הרבה מה לגלות…" },
    decada: { h1: "בחרי את העשור שבו נולדת" },
    anno: { h1: "בחרי את שנת הלידה שלך", premio_cuerpo: "אני מחשבת את המספרים הקדושים שלך…" },
    destino: { h2: "✨ מחשבת את המספרים הקדושים שלך…", giorno: "היום שלך:", mese: "החודש שלך:", anno: "השנה שלך:", totale: "סך הכול:", label: "🔢 מספר הגורל שלך הוא", titulo: "מספר הגורל",
      copy: ["בנומרולוגיה ההודית, זה המספר החשוב ביותר בכל החיים שלך.", "הוא חושף את הדרך שהייתה כתובה לך עוד לפני שנולדת: הייעוד שלך, הכוחות שלך והאתגרים הגדולים שלך.", "וגם את מה שאולי חוסם את כל מה שאת מנסה להשיג."], boton: "להמשיך" },
    nome: { h2: "אבל התאריך חושף רק חצי מהמספרים שלך", sub: "בנומרולוגיה ההודית, גם האותיות של השם שלך נושאות מספרים. הן אלה שמראות את החסימות שאף אחד לא רואה.",
      h_gold: "עכשיו, כתבי את השם המלא שלך", label: "שם:", placeholder: "שם פרטי ושם משפחה…", error: "כתבי את השם המלא (שם פרטי ושם משפחה).", boton: "לחשב את האנרגיות שלי",
      nota: "כתבי את <b>השם המלא</b> שלך, בדיוק כמו שהוא מופיע בתעודת הזהות. אם חסר חלק, התוצאה לא תהיה מדויקת." },
    letras: { h2: "✨ מחשבת את האותיות של השם שלך…" },
    karma: { badge: "🔴 3 מספרים לא במקום", h2: "{Nome}, המספרים שלך חשפו משהו חמור מאוד…",
      card: ["בנומרולוגיה ההודית, הגורל שלך נכתב מספר אחר מספר ביום שבו נולדת.", "אבל בשם שלך יש 3 מספרים שלא נמצאים במקום, וברגע זה ממש הם פועלים נגדך.", "בגלל זה הכסף בורח לך מהידיים. בגלל זה החשבונות מגיעים תמיד ברגע הכי גרוע. בגלל זה את מקריבה כל כך הרבה, ואף פעם לא נשאר לך כלום.", "זה לא חוסר מזל. בהודו קוראים לזה הצל הקארמי."], boton: "לחשוף את המספרים הבלתי נראים שלי" },
    resultado: { h1: "המספרים הבלתי נראים שחוסמים את החיים שלך", bloques: [["8","מספר 8","חסימה קארמית"],["5","מספר 5","קושי עם כסף"],["1","מספר 1","חוסר ביטחון"]], aria: "פירמידה עם המספרים הבלתי נראים מודגשים", boton: "לשחרר את המספרים שלי" },
    loading: { head: "טוען…", p: "אני מכינה את הטקס העתיק שישחרר את המספרים שלך ⏳" },
    vsl: { pildoras: ["🔒 גלי את הטקס העתיק", "שמסלק את 3 המספרים", "הבלתי נראים כבר מהיום."], sub: "צפי בסרטון הזה בתשומת לב 👇👇", placeholder: "הסרטון עומד להתחיל…",
      boton: "אני רוצה את הטקס שלי עכשיו", boton_debajo: "תשלום אחד ומאובטח · אחריות להחזר כספי של 30 יום" }
  }
};

(function () {
  "use strict";
  var T = CFG.t, MESI = T.mesi;
  var DECADAS = [1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000];
  var ORDEM = ["capa", "mes", "dia", "decada", "ano", "destino", "nome", "letras", "karma", "resultado", "loading", "vsl"];
  var st = { nome: "" }, Q = new URLSearchParams(location.search);
  function save() {}
  (function () { var p = new URLSearchParams(location.search); p.delete("vt"); st.qs = p.toString(); })();
  var hist = ["portada"], timers = [];
  var app = document.getElementById("app"), bar = document.getElementById("progress"), backBtn = document.getElementById("back"), topbar = document.getElementById("topbar");

  function mandala(petalos) {
    var n = petalos || 16, p = '<svg viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1">';
    for (var i = 0; i < n; i++) p += '<ellipse cx="100" cy="52" rx="13" ry="40" transform="rotate(' + (i * 360 / n) + ' 100 100)"/>';
    for (var j = 0; j < n; j++) p += '<circle cx="100" cy="8" r="3" transform="rotate(' + (j * 360 / n + 180 / n) + ' 100 100)"/>';
    p += '<circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="88" stroke-dasharray="2 4"/><circle cx="100" cy="100" r="30"/><circle cx="100" cy="100" r="20"/></g></svg>';
    return p;
  }
  document.getElementById("mbg").innerHTML = mandala(24);

  var pad = RIN.pad;
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function clearTimers() { timers.forEach(clearTimeout); timers = []; }
  function cap(w) { return w ? w.charAt(0).toUpperCase() + w.slice(1).toLowerCase() : ""; }
  function capW(w) { return w.split(/([-'’])/).map(function (p) { return /[-'’]/.test(p) ? p : cap(p); }).join(""); }
  var MINUSC = ["de", "del", "la", "las", "los", "y", "e", "von", "van", "da", "di"];
  function nomeCompleto() {
    return st.nome.trim().split(/\s+/).map(function (w, i) { return i > 0 && MINUSC.indexOf(w.toLowerCase()) !== -1 ? w.toLowerCase() : i > 0 && /^[dl]['’]./i.test(w) ? w.charAt(0).toLowerCase() + w.charAt(1) + capW(w.slice(2)) : capW(w); }).join(" ");
  }
  function nomeBonito() { return capW(st.nome.trim().split(/\s+/)[0] || ""); }
  function px(ev, data, custom) { try { if (window.fbq) fbq(custom ? "trackCustom" : "track", ev, data || {}); } catch (e) {} }
  function dataIt(d, m) { return d + " ב" + MESI[m - 1]; }

  function go(step) { hist.push(step); render(); }
  function back() {
    if (hist.length <= 1) return;
    hist.pop();
    while (["destino", "letras", "loading"].indexOf(hist[hist.length - 1]) !== -1 && hist.length > 1) hist.pop();
    render();
  }
  backBtn.addEventListener("click", back);

  function render() {
    clearTimers(); hideReward(); stopVideo();
    var step = hist[hist.length - 1], pos = ORDEM.indexOf(step);
    topbar.hidden = step === "portada";
    bar.style.width = Math.round(((pos + 1) / ORDEM.length) * 100) + "%";
    backBtn.hidden = step === "capa" || step === "portada";
    window.scrollTo(0, 0);
    document.body.classList.toggle("karma-mode", step === "karma");
    document.body.classList.toggle("destino-mode", step === "destino");
    document.body.classList.toggle("vsl-mode", step === "vsl");
    TELAS[step]();
    window.dataLayer = window.dataLayer || []; window.dataLayer.push({ event: "quiz_" + step });
    px("Quiz_" + step, {}, true);
  }
  function screen(html) { app.innerHTML = '<section class="screen">' + html + "</section>"; }

  var reward = document.getElementById("reward");
  function showReward(title, body, next) {
    document.getElementById("reward-title").textContent = title;
    document.getElementById("reward-body").textContent = body;
    reward.classList.add("show");
    later(function () { hideReward(); next(); }, 1900);
  }
  function hideReward() { reward.classList.remove("show"); }

  var TELAS = {
    portada: function () {
      var P = T.portada;
      screen('<div class="intro"><span class="kicker">' + esc(P.kicker) + '</span><h1><span class="hi">' + esc(P.h1_hi) + "</span>" + esc(P.h1) + "</h1>" +
        '<p class="sub">' + esc(P.sub) + "</p>" +
        '<div class="avatar-ring"><div class="halo">' + mandala(20) + '</div><img src="' + CFG.img_anaya + '" alt="אנאיה שארמה" width="420" height="420"></div>' +
        '<p class="guide">' + P.guia + "</p>" +
        '<div class="stats">' + P.stats.map(function (s) { return '<div class="stat"><b>' + esc(s[0]) + "</b><span>" + esc(s[1]) + "</span></div>"; }).join("") + "</div>" +
        '<button type="button" class="btn pulse mt" id="go">' + esc(P.boton) + "</button>" +
        '<p class="reassure">' + esc(P.reassure) + "</p></div>");
      document.getElementById("go").onclick = function () { go("capa"); };
    },
    capa: function () {
      screen('<span class="kicker">' + esc(T.capa.kicker) + "</span><h1>" + esc(T.capa.h1) + "</h1>" +
        '<p class="sub">' + esc(T.capa.sub) + "</p>" +
        '<div class="hero"><img src="' + CFG.img_777 + '" alt="' + esc(T.capa.alt) + '" width="896" height="1112"></div>' +
        '<button type="button" class="btn pulse mt" id="go">' + esc(T.capa.boton) + "</button>");
      document.getElementById("go").onclick = function () { go("mes"); };
    },
    mes: function () {
      var html = MESI.map(function (m, i) { return '<button type="button" class="opt" data-v="' + (i + 1) + '"><span class="dot"></span>' + esc(m) + "</button>"; }).join("");
      screen("<h1>" + esc(T.mes.h1) + '</h1><div class="grid g2">' + html + "</div>");
      bind(".opt", function (b) { st.mes = Number(b.dataset.v); save(); go("dia"); });
    },
    dia: function () {
      var html = "";
      var max = [31,29,31,30,31,30,31,31,30,31,30,31][st.mes - 1]; for (var d = 1; d <= max; d++) html += '<button type="button" class="opt center" data-v="' + d + '">' + pad(d) + "</button>";
      screen("<h1>" + esc(T.dia.h1) + '</h1><div class="grid g4">' + html + "</div>");
      bind(".opt", function (b) {
        st.dia = Number(b.dataset.v); save();
        showReward(dataIt(st.dia, st.mes) + ".", T.dia.premio_cuerpo, function () { go("decada"); });
      });
    },
    decada: function () {
      var html = DECADAS.map(function (d) { return '<button type="button" class="opt center" data-v="' + d + '">' + d + "</button>"; }).join("");
      screen("<h1>" + esc(T.decada.h1) + '</h1><div class="grid g3">' + html + '</div>');
      bind(".opt", function (b) { st.decada = Number(b.dataset.v); save(); go("ano"); });
    },
    ano: function () {
      var html = "";
      for (var i = 0; i < 9; i++) html += '<button type="button" class="opt center" data-v="' + (st.decada + i) + '">' + (st.decada + i) + "</button>";
      screen("<h1>" + esc(T.anno.h1) + '</h1><div class="grid g3">' + html + '</div><div class="solo"><button type="button" class="opt center" data-v="' + (st.decada + 9) + '">' + (st.decada + 9) + "</button></div>");
      bind(".opt", function (b) {
        st.ano = Number(b.dataset.v); save();
        showReward(dataIt(st.dia, st.mes) + " " + st.ano, T.anno.premio_cuerpo, function () { go("destino"); });
      });
    },
    destino: function () {
      var r = RIN.destino(st.dia, st.mes, st.ano), D = T.destino;
      st.destino = r.destino; save();
      function chips(str) { return str.split("").map(function (c) { return '<span class="chip">' + c + "</span>"; }).join(" + "); }
      function seta(s, x) { return s === x ? "" : ' → <span class="res">' + x + "</span>"; }
      var rows = [
        '<span class="lbl">' + esc(D.giorno) + '</span><span class="math">' + chips(r.dS) + ' = <span class="res">' + r.sD + "</span>" + seta(r.sD, r.rD) + "</span>",
        '<span class="lbl">' + esc(D.mese) + '</span><span class="math">' + chips(r.mS) + ' = <span class="res">' + r.sM + "</span>" + seta(r.sM, r.rM) + "</span>",
        '<span class="lbl">' + esc(D.anno) + '</span><span class="math">' + chips(r.aS) + ' = <span class="res">' + r.sA + "</span>" + seta(r.sA, r.rA) + "</span>",
        '<span class="lbl">' + esc(D.totale) + '</span><span class="math">' + chips(String(r.rD) + String(r.rM) + String(r.rA)) + ' = <span class="res">' + r.total + "</span>" + seta(r.total, r.destino) + "</span>"
      ];
      screen('<div id="calc-wrap"><h2>' + esc(D.h2) + '</h2><div class="calc"><div class="bar"><div id="cbar"></div></div>' +
        rows.map(function (x, i) { return '<div class="row" id="r' + i + '">' + x + "</div>"; }).join("") + "</div></div>");
      rows.forEach(function (_, i) {
        later(function () { document.getElementById("r" + i).classList.add("in"); document.getElementById("cbar").style.width = Math.round(((i + 1) / rows.length) * 100) + "%"; }, 700 + i * 950);
      });
      later(function () {
        screen('<div class="reveal"><div class="reveal-box"><div class="reveal-label">' + esc(D.label) + '</div>' +
          '<div class="num-wrap"><div class="ring">' + mandala(12) + '</div><span class="big-num">' + r.destino + '</span></div><div class="reveal-title">' + esc(D.titulo) + '</div><div class="copy">' +
          D.copy.map(function (p, i) { return "<p>" + (i === D.copy.length - 1 ? "<b>" + esc(p) + "</b>" : esc(p)) + "</p>"; }).join("") +
          '</div></div><button type="button" class="btn" id="go">' + esc(D.boton) + "</button></div>");
        document.getElementById("go").onclick = function () { go("nome"); };
      }, 700 + rows.length * 950 + 1300);
    },
    nome: function () {
      var N = T.nome;
      screen("<h2>" + esc(N.h2) + '</h2><p class="sub">' + esc(N.sub) + '</p><div class="ornament">✦</div>' +
        '<h2 class="h-gold">' + esc(N.h_gold) + '</h2><label class="label" for="nm">' + esc(N.label) + "</label>" +
        '<input id="nm" class="input" type="text" autocomplete="name" autocapitalize="words" placeholder="' + esc(N.placeholder) + '" value="' + esc(st.nome) + '">' +
        '<div class="err" id="err">' + esc(N.error) + '</div><button type="button" class="btn plain mt" id="go">' + esc(N.boton) + "</button>" +
        '<div class="note">' + N.nota + "</div>");
      var inp = document.getElementById("nm"), err = document.getElementById("err");
      inp.addEventListener("input", function () { err.classList.remove("show"); });
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") submit(); });
      document.getElementById("go").onclick = submit;
      function submit() {
        var v = inp.value.trim().replace(/\s+/g, " ");
        var partes = v.split(" ").filter(function (w) { return /[A-Za-zÀ-ÿא-ת]/.test(w); });
        if (partes.length < 2) { err.classList.add("show"); inp.focus(); return; }
        st.nome = v; st.nome_ok = nomeCompleto();
        st.maestro = RIN.maestro(v, st.dia, st.mes, st.ano);
        st.nascita = st.ano + "-" + pad(st.mes) + "-" + pad(st.dia);
        save(); px("Lead_nome", {}, true);
        go("letras");
      }
    },
    letras: function () {
      var palavras = RIN.palabras(st.nome), total = 0, k = 0;
      palavras.forEach(function (w) { total += w.length; });
      var html = palavras.map(function (w) {
        return '<div class="letters">' + w.map(function (l) { return '<div class="letter" id="l' + (k++) + '"><b>' + l.ch + "</b><span>" + l.v + "</span></div>"; }).join("") + "</div>";
      }).join("");
      screen("<h2>" + esc(T.letras.h2) + '</h2><div class="calc"><div class="calc-title">' + esc(nomeCompleto()) + '</div><div class="bar"><div id="cbar"></div></div>' + html + "</div>");
      var gap = Math.max(160, Math.min(380, 6500 / Math.max(total, 1)));
      for (var i = 0; i < total; i++) (function (i) {
        later(function () { document.getElementById("l" + i).classList.add("in"); document.getElementById("cbar").style.width = Math.round(((i + 1) / total) * 100) + "%"; }, 500 + i * gap);
      })(i);
      later(function () { go("karma"); }, 500 + total * gap + 1600);
    },
    karma: function () {
      var Kt = T.karma;
      screen('<div class="karma"><div class="karma-icon">⚠️</div><div class="badge">' + esc(Kt.badge) + "</div>" +
        "<h2>" + esc(Kt.h2.replace("{Nome}", nomeBonito())) + '</h2><div class="card">' +
        Kt.card.map(function (p) { return "<p>" + esc(p) + "</p>"; }).join("") +
        '</div><button type="button" class="btn red mt" id="go">' + esc(Kt.boton) + "</button></div>");
      document.getElementById("go").onclick = function () { go("resultado"); };
    },
    resultado: function () {
      var Rt = T.resultado, cls = { "8": "n8", "5": "n5", "1": "n1" };
      screen("<h1>" + esc(Rt.h1) + '</h1><div class="name-big">' + esc(nomeBonito()) + "</div>" + piramide() +
        '<div class="blocks">' + Rt.bloques.map(function (b) { return '<div class="block"><span class="n ' + cls[b[0]] + '">' + b[0] + "</span><span><b>" + esc(b[1]) + "</b> – " + esc(b[2]) + "</span></div>"; }).join("") +
        '</div><button type="button" class="btn pulse mt" id="go">' + esc(Rt.boton) + "</button>");
      document.getElementById("go").onclick = function () { go("loading"); };
    },
    loading: function () {
      screen('<div class="loading"><div class="loading-mandala">' + mandala(16) + '</div><div class="loading-head"><span>' + esc(T.loading.head) + '</span><span id="pct">0%</span></div><div class="bar"><div id="cbar"></div></div><p>' + esc(T.loading.p) + "</p></div>");
      var t0 = Date.now(), cb = document.getElementById("cbar"), pct = document.getElementById("pct");
      cb.style.transition = "none";
      (function tick() {
        var p = Math.min(100, ((Date.now() - t0) / 5000) * 100);
        cb.style.width = p + "%"; pct.textContent = Math.round(p) + "%";
        if (p >= 100) { go("vsl"); return; }
        later(tick, 50);
      })();
    },
    vsl: function () {
      var V = T.vsl, P = V.pildoras;
      screen('<div class="hl"><span class="hl-pill">' + esc(P[0]) + '</span><span class="hl-pill"><em>' + esc(P[1]) + '</em></span><span class="hl-pill"><em>' + esc(P[2]) + "</em></span></div>" +
        '<p class="sub" style="margin-top:18px">' + esc(V.sub).replace(/ (👇👇)$/, "&nbsp;$1") + "</p>" +
        '<div class="vbox" id="vbox"></div>' +
        '<div class="btnw" id="btnw"><a href="/checkout" class="btn green" id="comprar">' + esc(V.boton) + "</a><small>" + esc(V.boton_debajo) + "</small></div>");
      px("ViewContent", { content_name: CFG.producto, value: CFG.precio, currency: CFG.moneda });
      startVideo(document.getElementById("vbox"));
      document.getElementById("comprar").addEventListener("click", function (e) { e.preventDefault(); e.stopImmediatePropagation(); comprar(); }, true);
    }
  };

  var PIRAMIDE = [[3, 2, 1, 3, 4, 1, 5, 1], [5, 3, 4, 7, 5, 6, 6], [8, 7, 2, 3, 2, 3], [6, 9, 5, 5, 5], [6, 5, 1, 1], [2, 6, 2], [8, 8], [7]];
  var DESTAQUES = { 3: { de: 2, ate: 4, fundo: "#F4EEFF", cor: "#C8102E" }, 4: { de: 2, ate: 3, fundo: "#FFD84D", cor: "#3A1A00" }, 6: { de: 0, ate: 1, fundo: "#D9102E", cor: "#FFE14A" } };
  function piramide() {
    var W = 724, H = 543, TOPY = 113, LEFT = 156, RIGHT = 568, APEX = 452, y0 = 146, yN = 398;
    var R = PIRAMIDE.length, step = (yN - y0) / (R - 1);
    var w0 = (RIGHT - LEFT) * (APEX - y0) / (APEX - TOPY);
    var cell = (w0 * 0.92) / PIRAMIDE[0].length, fs = Math.round(Math.min(step * 0.8, cell * 0.72));
    var svg = '<svg viewBox="104 38 516 462" aria-hidden="true">' +
      '<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE9B0"/><stop offset=".45" stop-color="#E9A93A"/><stop offset=".75" stop-color="#B8641E"/><stop offset="1" stop-color="#FFD98A"/></linearGradient>' +
      '<radialGradient id="pf" cx=".5" cy=".25" r=".8"><stop offset="0" stop-color="#5A1C5E"/><stop offset=".6" stop-color="#34104A"/><stop offset="1" stop-color="#1A0628"/></radialGradient></defs>' +
      '<polygon points="122,92 602,92 362,488" fill="url(#pf)" stroke="url(#pg)" stroke-width="7" stroke-linejoin="round"/>' +
      '<polygon points="140,103 584,103 362,468" fill="none" stroke="url(#pg)" stroke-width="2"/>' +
      '<polygon points="152,110 572,110 362,456" fill="none" stroke="#F6C766" stroke-width="2" stroke-dasharray="1.5 7" stroke-linecap="round" opacity=".85"/>' +
      '<path d="M347 58 a20 20 0 1 0 30 0 a15 15 0 1 1 -30 0z" fill="url(#pg)"/>' +
      '<circle cx="362" cy="86" r="5" fill="#FFE3A3"/>' +
      '<path d="M362 418 l9 14 -9 14 -9 -14z" fill="url(#pg)"/>' +
      '<g fill="#FFE3A3"><circle cx="175" cy="120" r="2.5"/><circle cx="549" cy="120" r="2.5"/></g>';
    PIRAMIDE.forEach(function (r, ri) {
      var y = y0 + ri * step, x0 = W / 2 - ((r.length - 1) * cell) / 2, d = DESTAQUES[ri];
      if (d) {
        var xa = x0 + d.de * cell - cell * 0.48, xb = x0 + d.ate * cell + cell * 0.48, hh = step * 0.86;
        svg += '<rect x="' + xa + '" y="' + (y - hh / 2) + '" width="' + (xb - xa) + '" height="' + hh + '" rx="' + hh / 2 + '" fill="' + d.fundo + '" stroke="#FFF3C4" stroke-width="2.5"/>';
      }
      r.forEach(function (v, ci) {
        var x = x0 + ci * cell, on = d && ci >= d.de && ci <= d.ate;
        svg += '<text x="' + x + '" y="' + (y + fs * 0.36) + '" text-anchor="middle" font-family="Heebo, sans-serif" font-weight="' + (on ? 800 : 700) + '" font-size="' + fs + '" fill="' + (on ? d.cor : "#FFFFFF") + '"' + (on ? "" : ' stroke="#1A0628" stroke-width="1.2" paint-order="stroke"') + ">" + v + "</text>";
      });
    });
    svg += "</svg>";
    return '<div class="pyramid" role="img" aria-label="' + esc(T.resultado.aria) + '"><div class="smoke s1"></div><div class="smoke s2"></div>' + svg + "</div>";
  }

  var SIM = null, vInt = null, PT = -1, api = false;
  window.addEventListener("message", function (ev) {
    if (!/pandavideo\./.test(ev.origin || "")) return;
    var e = ev.data || {}; if (typeof e === "string") { try { e = JSON.parse(e); } catch (x) { return; } }
    if (e.message !== "panda_timeupdate" || e.isMutedIndicator) return;
    var t = Number(e.currentTime); if (!isNaN(t)) { PT = t; api = true; }
  });
  function stopVideo() { if (vInt) { clearInterval(vInt); vInt = null; } PT = -1; }
  function startVideo(box) {
    var btnw = document.getElementById("btnw"), tp = document.getElementById("vsl-template"), f = tp && tp.content.querySelector("iframe"), t0 = Date.now();
    if (f) box.appendChild(document.importNode(f, true));
    else { var ph = document.createElement("div"); ph.className = "ph"; ph.textContent = T.vsl.placeholder; box.appendChild(ph); }
    var vt = parseFloat(Q.get("vt") || ""); if (!isNaN(vt)) SIM = vt;
    vInt = setInterval(function () {
      var t = SIM !== null ? SIM : PT;
      if (f && !api && SIM === null) t = (Date.now() - t0) / 1000 - 15;   // respaldo si Panda no informa el tiempo
      if (t >= BOTON_SEG && !btnw.classList.contains("on")) { btnw.classList.add("on"); px("BotonVSL", { content_name: CFG.producto }, true); }
    }, 250);
  }
  function comprar() {
    if (!st.ic) { st.ic = 1; save(); }
    px("ClickComprar", { content_name: CFG.producto, value: CFG.precio, currency: CFG.moneda }, true);
    var q = st.qs;
    var url = CFG.checkout + (q ? "?" + q : "");
    window.__ultimoCheckout = url;
    setTimeout(function () { location.href = url; }, 250);
  }
  function bind(sel, fn) {
    Array.prototype.forEach.call(app.querySelectorAll(sel), function (b) {
      b.addEventListener("click", function () { b.classList.add("on"); later(function () { fn(b); }, 160); });
    });
  }

  [CFG.img_777].forEach(function (s) { var i = new Image(); i.src = s; });
  window.__rin = { ir: go, estado: function () { return st; } };
  render();
})();
</script>
