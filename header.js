// 모든 페이지가 함께 쓰는 상단(로고, 스튜디오 이름, 메뉴). 여기만 고치면 암호로 잠긴 페이지까지 모두 바뀐다.
// 쓰는 법: <body> 바로 다음에 <script src="/header.js"></script>, <head>에 /site.css
// 공개되는 파일이라 잠긴 페이지의 내용이나 암호는 넣지 않는다.
document.currentScript.insertAdjacentHTML('afterend', `
<header><a class="logo" href="/"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 15.5 16 5l12 10.5M7 13.5V27h18V13.5" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M13 27v-8h6v8" fill="#e59a1f"/></svg>스튜디오 세이프하우스</a>
<button class="bt" id="mo" type="button" aria-label="메뉴 열기" aria-haspopup="dialog"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M3 7h20M3 13h20M3 19h20" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></header>
<dialog id="mn" aria-label="메뉴"><div class="mt">메뉴<button class="bt" id="mc" type="button" aria-label="메뉴 닫기"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="m5 5 16 16M21 5 5 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></div>
<nav class="m"><a href="/">첫 화면</a><h3>영상</h3><a href="/love/">사랑에 반칙이 있나요?</a><h3>게임</h3><a href="https://redsand.recordish.com/">Red Sand</a><a href="https://normandy.recordish.com/">Normandy D-Day</a><h3>앱</h3>
<a href="https://recordish.com/">Recordish 메모중독</a><a href="https://princess.recordish.com/">Talk with Princess</a></nav></dialog>`);
{
  const menu = document.getElementById('mn');
  document.getElementById('mo').onclick = () => menu.showModal();
  document.getElementById('mc').onclick = () => menu.close();
  menu.onclick = e => { if (e.target == menu || e.target.closest('a')) menu.close(); };
}
// 방문 통계(/admin/). 주소, 들어온 곳, 화면 언어, 머문 시간, 누른 바깥 링크만 보내고 쿠키는 쓰지 않는다.
// 관리자 화면과, 거기서 '이 기기는 세지 않기'를 켠 기기는 세지 않는다.
{
  let off = location.hostname !== 'safehouse21.github.io' || location.pathname.startsWith('/admin');
  try { off = off || localStorage.getItem('safehouse-nocount') === '1'; } catch (e) {}
  if (!off) try {
    // 페이지를 떠나는 순간에도 보내지도록 sendBeacon을 먼저 쓴다
    const send = (to, o) => {
      const url = 'https://stats.recordish.com/' + to, body = JSON.stringify(o);
      if (!(navigator.sendBeacon && navigator.sendBeacon(url, body))) fetch(url, { method: 'POST', body, keepalive: true }).catch(() => {});
    };
    const id = Date.now().toString(36) + Math.random().toString(36).slice(2, 12), p = location.pathname;
    send('hit', { id, p, r: document.referrer, u: new URLSearchParams(location.search).get('utm_source') || '', l: navigator.language, t: navigator.maxTouchPoints });
    // 화면이 실제로 보인 시간만 더한다
    let sum = 0, from = document.hidden ? 0 : performance.now(), last = 0;
    const stop = () => {
      if (from) { sum += performance.now() - from; from = 0; }
      const s = Math.round(sum / 1000);
      if (s > last) send('leave', { id, s: last = s });
    };
    document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); else if (!from) from = performance.now(); });
    addEventListener('pagehide', stop);
    addEventListener('pageshow', e => { if (e.persisted && !from) from = performance.now(); });
    document.addEventListener('click', e => {
      const a = e.target.closest && e.target.closest('a[href]');
      if (a && /^https?:$/.test(a.protocol) && a.host !== location.host) send('click', { p, t: a.href });
    }, true);
  } catch (e) {}
}
