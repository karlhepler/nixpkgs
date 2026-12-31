// Collects what the owner wrote in a claude.ai chat, and the artifacts it links to. Run in the chat's own tab with the browser's
// JavaScript tool; how, and how to save it: references/prototype.md. It reads the page and presses only "Load earlier messages".
//   1. paste this whole file            2. await newGame.top()    again until "atTop": true
//   3. await newGame.sweep()  again until "done": true            4. newGame.part(0), part(1) … up to "parts"
// (Off-screen messages are dropped from the page, so one look at it finds only some of them: 133 of 272, 2026-12-30.)
window.newGame = (() => {
  const LIMIT = 20000, PIECE = 900, PER_PART = 45;   // the tool stops a long run, cuts long strings and cuts long lists
  const found = { messages: [], links: new Set(), cards: new Set() }, seen = new Set();
  let at = 0;
  const wait = ms => new Promise(done => setTimeout(done, ms));
  const mine = () => [...document.querySelectorAll('[data-testid="user-message"]')];
  const earlier = () => [...document.querySelectorAll("button")].find(b => /^Load earlier messages$/i.test(b.innerText.trim()) && !b.disabled);
  const scroller = () => {
    let e = mine()[0];
    while (e && !(e.scrollHeight > e.clientHeight + 50 && /auto|scroll/.test(getComputedStyle(e).overflowY))) e = e.parentElement;
    return e || document.scrollingElement;
  };
  const look = () => {
    for (const e of mine()) {
      const text = e.innerText.trim();
      if (text && !seen.has(text)) { seen.add(text); found.messages.push(text); }
    }
    for (const a of document.querySelectorAll('a[href*="/artifact"]')) if (/\/artifacts?\/[\w-]+/.test(a.href)) found.links.add(a.href.split(/[?#]/)[0]);
    for (const [link] of document.body.innerText.matchAll(/https:\/\/claude\.ai\/(?:public\/)?artifacts?\/[\w-]+/g)) found.links.add(link);
    // (What the chat made is mostly a card with a name and no address: "View Open for business". The name finds it among the artifacts.)
    for (const e of document.querySelectorAll('[data-testid="transcript-row"] [aria-label^="View "]')) found.cards.add(e.ariaLabel.slice(5, 125));
  };
  const pieces = () => found.messages.flatMap((text, i) => {
    const of = Math.max(1, Math.ceil(text.length / PIECE));
    return Array.from({ length: of }, (_, k) => `@@${i + 1}/${found.messages.length} ${k + 1}/${of}|${text.slice(k * PIECE, (k + 1) * PIECE)}`);
  });
  return {
    async top() {
      if (!mine().length) return JSON.stringify({ problem: "no messages on this page: still loading, signed out, or claude.ai has changed" });
      const began = Date.now(); let still = 0;
      while (Date.now() - began < LIMIT && still < 6) {
        const height = scroller().scrollHeight, button = earlier();
        if (button) button.click();
        scroller().scrollTop = 0;
        await wait(600);
        still = earlier() || scroller().scrollHeight !== height ? 0 : still + 1;
      }
      at = 0;
      return JSON.stringify({ atTop: still >= 6, first: mine()[0]?.innerText.slice(0, 80) });
    },
    async sweep() {
      const began = Date.now(), box = scroller(); let done = false;
      while (Date.now() - began < LIMIT && !done) {
        box.scrollTop = at;
        await wait(140);
        look();
        done = at >= box.scrollHeight - box.clientHeight;
        at += Math.max(300, Math.floor(box.clientHeight * 0.7));
      }
      return JSON.stringify({ done, at, height: box.scrollHeight, messages: found.messages.length, parts: Math.ceil(pieces().length / PER_PART), links: [...found.links], cards: [...found.cards] });
    },
    part: n => pieces().slice(n * PER_PART, (n + 1) * PER_PART),
  };
})();
"ready";
