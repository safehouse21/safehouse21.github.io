import sys
G='https://play.google.com/store/apps/details?id='
HOUSE='<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M4 15.5 16 5l12 10.5M7 13.5V27h18V13.5" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M13 27v-8h6v8" fill="#e59a1f"/></svg>'
def page(title,desc,body,css,noindex=False):
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{'<meta name="robots" content="noindex">' if noindex else f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://safehouse21.github.io/img/red.jpg"><meta property="og:url" content="https://safehouse21.github.io/">'}
<link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap">{css}</head><body>
<header><a class="logo" href="/">{HOUSE}스튜디오 세이프하우스</a>
<button class="bt" id="mo" type="button" aria-label="메뉴 열기" aria-haspopup="dialog"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M3 7h20M3 13h20M3 19h20" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></header>
<dialog id="mn" aria-label="메뉴"><div class="mt">메뉴<button class="bt" id="mc" type="button" aria-label="메뉴 닫기"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="m5 5 16 16M21 5 5 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></div>
<nav class="m"><a href="/">첫 화면</a><h3>영상</h3><a href="/love/">사랑에 반칙이 있나요?</a><h3>게임</h3><a href="https://redsand.recordish.com/">붉은 모래</a><h3>앱</h3>
<div class="two"><a href="https://crosslesson.com/">크로스레슨</a><a href="{G}com.crosslesson.app" aria-label="크로스레슨 구글플레이">구글플레이</a></div>
<div class="two"><a href="https://recordish.com/">Recordish 메모중독</a><a href="{G}com.recordish.app" aria-label="Recordish 메모중독 구글플레이">구글플레이</a></div></nav></dialog>
<main>{body}</main>
<script>{{const m=document.getElementById('mn');document.getElementById('mo').onclick=()=>m.showModal();document.getElementById('mc').onclick=()=>m.close();m.onclick=e=>{{if(e.target==m||e.target.closest('a'))m.close()}}}}</script>
</body></html>'''
SOON=' <small class="soon">Coming soon</small>'
def card(k,dark,n,p,l):
    a=''.join(f'<a href="{u}" aria-label="{n} {t}">{t}</a>' for t,u in l)
    return f'<section class="c {k}{" dark" if dark else ""}"><div class="pic"><img src="img/{k}.jpg" alt=""></div><div class="tx"><h2>{n}{SOON if k=="love" else ""}</h2><p>{p}</p><div class="l">{a}</div></div></section>'
home='<div class="g">'+card('love',1,'사랑에 반칙이 있나요?','영상, 36초 드라마',[('회차 보기','/love/')])+card('red',1,'붉은 모래','게임, 화성에 혼자 남은 20일',[('게임 시작','https://redsand.recordish.com/')])+card('cross',0,'크로스레슨','앱, 서로 가르쳐 주는 재능교환',[('웹','https://crosslesson.com/'),('구글플레이',G+'com.crosslesson.app')])+card('rec',0,'Recordish 메모중독','앱, 나만 보거나 공개하는 메모',[('웹','https://recordish.com/'),('구글플레이',G+'com.recordish.app')])+'</div>'
open('index.html','w').write(page('스튜디오 세이프하우스','게임, 앱, 영상을 만드는 스튜디오 세이프하우스',home,'<link rel="stylesheet" href="/site.css?v=2">'))
if len(sys.argv)>1: exec(open(sys.argv[1]).read())
