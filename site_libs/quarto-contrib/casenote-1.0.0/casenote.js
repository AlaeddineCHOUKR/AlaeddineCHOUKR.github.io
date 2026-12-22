/* Case Note: tap or click a marked term to open a small explanation card.
 * Desktop: the card floats next to the term. Phones: it slides up from the bottom.
 * Close with the × button, a tap outside, or Escape.
 * Custom avatar: add <meta name="casenote-avatar" content="path/to/your-image.png"> to the page head.
 * Several avatars: separate paths with commas; each card picks one of them at random.
 */
(function () {
  "use strict";

  var scriptSrc = document.currentScript ? document.currentScript.src : "";
  var defaultAvatar = scriptSrc ? new URL("avatar.svg", scriptSrc).href : "";
  var SHEET_QUERY = "(max-width: 760px)";
  var current = null; // { term, card, backdrop }

  // Paths without a leading "/" or a scheme are relative to the site root, so the site also works
  // when it is served from a sub-folder (GitHub Pages project sites, Quarto Pub).
  function fromRoot(path) {
    if (/^([a-z]+:|\/)/i.test(path)) return path;
    var off = document.querySelector('meta[name="quarto:offset"]');
    return (off ? off.content : "") + path;
  }

  function avatarList() {
    var meta = document.querySelector('meta[name="casenote-avatar"]');
    var list = meta && meta.content
      ? meta.content.split(",").map(function (s) { return s.trim(); }).filter(Boolean).map(fromRoot)
      : [];
    return list.length ? list : [defaultAvatar];
  }

  // A random avatar for each card; if that image fails to load, fall back to another one.
  function setAvatar(img) {
    var list = avatarList();
    var start = Math.floor(Math.random() * list.length), tries = 0;
    img.onerror = function () {
      tries += 1;
      if (tries < list.length) img.src = list[(start + tries) % list.length];
      else if (img.src !== defaultAvatar) { img.onerror = null; img.src = defaultAvatar; }
    };
    img.src = list[start];
  }

  function isSheet() {
    return window.matchMedia && window.matchMedia(SHEET_QUERY).matches;
  }

  function close(restoreFocus) {
    if (!current) return;
    current.term.setAttribute("aria-expanded", "false");
    current.term.classList.remove("cn-active");
    current.card.remove();
    if (current.backdrop) current.backdrop.remove();
    if (restoreFocus) current.term.focus();
    current = null;
  }

  function buildCard(cn) {
    var card = document.createElement("div");
    card.className = "cn-card";
    card.setAttribute("role", "dialog");
    card.setAttribute("aria-label", cn.dataset.title || "Case note");

    var head = document.createElement("div");
    head.className = "cn-head";

    var img = document.createElement("img");
    img.className = "cn-avatar";
    img.alt = "";
    setAvatar(img);

    var heading = document.createElement("div");
    heading.className = "cn-heading";
    var kicker = document.createElement("span");
    kicker.className = "cn-kicker";
    kicker.textContent = "Case note";
    var title = document.createElement("span");
    title.className = "cn-title";
    title.textContent = cn.dataset.title || "";
    heading.appendChild(kicker);
    heading.appendChild(title);

    var btn = document.createElement("button");
    btn.className = "cn-close";
    btn.type = "button";
    btn.setAttribute("aria-label", "Close note");
    btn.innerHTML = "&times;";
    btn.addEventListener("click", function () { close(true); });

    head.appendChild(img);
    head.appendChild(heading);
    head.appendChild(btn);

    var body = document.createElement("div");
    body.className = "cn-body";
    var def = cn.querySelector(".cn-def");
    body.innerHTML = def ? def.innerHTML : "";

    var tail = document.createElement("span");
    tail.className = "cn-tail";

    card.appendChild(head);
    card.appendChild(body);
    card.appendChild(tail);
    return card;
  }

  function place(card, term) {
    if (isSheet()) {
      card.classList.add("cn-sheet");
      return;
    }
    var gap = 12, margin = 12;
    var r = term.getBoundingClientRect();
    var cw = card.offsetWidth, ch = card.offsetHeight;
    var vw = document.documentElement.clientWidth, vh = window.innerHeight;

    var left = r.left + r.width / 2 - cw / 2;
    left = Math.max(margin, Math.min(left, vw - cw - margin));

    var top = r.bottom + gap;
    if (top + ch > vh - margin && r.top - gap - ch > margin) {
      top = r.top - gap - ch;
      card.classList.add("cn-above");
    }

    card.style.left = left + window.scrollX + "px";
    card.style.top = top + window.scrollY + "px";
    var tailX = r.left + r.width / 2 - left;
    card.querySelector(".cn-tail").style.left = Math.max(18, Math.min(tailX, cw - 18)) + "px";
  }

  function open(term) {
    var cn = term.closest(".cn");
    if (!cn) return;
    if (current && current.term === term) { close(false); return; }
    close(false);

    var card = buildCard(cn);
    var backdrop = null;
    if (isSheet()) {
      backdrop = document.createElement("div");
      backdrop.className = "cn-backdrop";
      backdrop.addEventListener("click", function () { close(false); });
      document.body.appendChild(backdrop);
    }
    card.style.visibility = "hidden";
    document.body.appendChild(card);
    place(card, term);
    card.style.visibility = "";
    requestAnimationFrame(function () { card.classList.add("cn-open"); });

    term.setAttribute("aria-expanded", "true");
    term.classList.add("cn-active");
    current = { term: term, card: card, backdrop: backdrop };
  }

  function init() {
    document.querySelectorAll(".cn > .cn-term").forEach(function (term) {
      term.setAttribute("role", "button");
      term.setAttribute("tabindex", "0");
      term.setAttribute("aria-expanded", "false");
      term.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); open(term); });
      term.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(term); }
      });
    });

    document.addEventListener("click", function (e) {
      if (current && !current.card.contains(e.target)) close(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") close(true);
    });
    window.addEventListener("resize", function () { close(false); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
