// header.js가 불러온다. 공통 상단이 없는 /love/1/ 은 잠긴 내용 안에서 직접 불러온다.
// 방문 통계(/admin/). 주소, 들어온 곳, 화면 언어, 머문 시간, 누른 바깥 링크만 보내고 쿠키는 쓰지 않는다.
// 관리자 화면과, 거기서 '이 기기는 세지 않기'를 켠 기기는 세지 않는다.
{
  let off = !['safehousestory.com', 'safehouse21.github.io'].includes(location.hostname) || location.pathname.startsWith('/admin');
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
