import sys
HTTPS="<script>/* http로 오면 https로. 암호 풀기는 https에서만 된다 */location.protocol=='http:'&&/(^|\\.)safehousestory\\.com$/.test(location.hostname)&&location.replace('https'+location.href.slice(4))</script>"
def page(title,desc,body,css,noindex=False):
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">{HTTPS}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{'<meta name="robots" content="noindex">' if noindex else f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://safehousestory.com/img/redsand.jpg"><meta property="og:url" content="https://safehousestory.com/">'}
<link rel="icon" href="/icon.svg?v=3" type="image/svg+xml"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap">{css}</head><body>
<script src="/header.js?v=17"></script>
<main>{body}</main>
</body></html>'''
SOON={'love':' <small class="soon">In Progress</small>','taiwan':' <small class="soon wait">Queued</small>','three':' <small class="soon wait">Queued</small>'}
BETA=' <small class="soon beta">BETA</small>'
# 한글 제목 밑에 작게 붙는 영어 제목(포스터 표기와 같게)
EN={'love':'All’s Fair in Love?'}
# 영어 음성으로 내는 작품은 반대로: 영어를 크게, 한글 제목을 그 밑에 작게
KO={'three':'버림받은 남자 셋, 제가 거뒀습니다','taiwan':'타이완, 바다를 건너는 이름'}
def card(k,dark,n,p,l):
    BADGE=SOON[k] if k in SOON else BETA if k in ("redsand","normandy") else ""
    a=''.join(f'<a href="{u}" aria-label="{n.replace("<br>"," ")} {t}">{t}</a>' for t,u in l)
    return f'<section class="c {k}{" dark" if dark else ""}"><div class="pic"><img src="img/{k}.jpg" alt=""></div><div class="tx"><h2{" lang=\"en\"" if k in KO else ""}>{(n.replace("<br>",BADGE+"<br>",1) if "<br>" in n else n+BADGE)}</h2>{f"""<p class="en" lang="en">{EN[k]}</p>""" if k in EN else ""}{f"""<p class="en">{KO[k]}</p>""" if k in KO else ""}<p>{p}</p><div class="l">{a}</div></div></section>'
# 지금은 첫 페이지에서 뺐다. 다시 넣으려면 home의 '</div>' 앞에 +BOOKS
BOOKS='<section class="c books"><div class="pic"><img src="img/book-all.jpg" alt=""><img src="img/book-battle.jpg" alt=""><img src="img/book-love.jpg" alt=""></div><div class="tx"><h2>Safehouse Books</h2><p>책, 노르망디 이야기 세 권</p><div class="l"><a href="https://books.recordish.com/?v=4" aria-label="Safehouse Books 책 읽기">책 읽기</a></div></div></section>'
home='<div class="g">'+card('love',1,'사랑에 반칙이 있나요?','영상, 36초 드라마',[('회차 보기','/love/')])+card('three',1,'I Took In<br>Three Abandoned Men','Video, Romance Fantasy',[('Episodes','/three/')])+card('taiwan',1,'Taiwan','Video, Drama Series',[('Episodes','/taiwan/')])+card('redsand',1,'Red Sand','게임, 화성에 혼자 남은 20일',[('게임 시작','https://redsand.recordish.com/')])+card('normandy',1,'Normandy D-Day','게임, 1944년 노르망디 상륙작전',[('게임 시작','https://normandy.recordish.com/')])+card('rec',0,'Recordish 메모중독','앱, 나만 보거나 공개하는 메모',[('웹에서 열기','https://recordish.com/')])+card('princess',1,'Talk with Princess','앱, 공주와 나누는 대화',[('대화하기','https://princess.recordish.com/')])+'</div>'
open('index.html','w').write(page('STUDIO SAFEHOUSE','게임, 앱, 영상을 만드는 STUDIO SAFEHOUSE',home,'<link rel="stylesheet" href="/site.css?v=27">'))
# 스튜디오 소개
about="""<figure class="ab"><img src="/img/about-dawn.jpg" width="1536" height="864" alt="바닷가 언덕, 문이 열린 집을 나선 사람이 떠오르는 해를 바라본다. 문에서 날아 나온 종이가 하얀 새가 되어 날아간다"></figure><div class="abt"><h1 class="big" lang="en">Stories that move the heart move people.</h1><p class="eng">마음을 움직이는 이야기가 사람을 움직입니다.</p><p lang="en">Being moved gives us strength for the day. We believe in that strength, and it is why we make dramas, games and apps.</p><p class="eng">그 감동은 오늘을 살아갈 힘이 됩니다. 우리는 그 힘을 믿고 드라마와 게임, 앱을 만듭니다.</p><p lang="en">For inquiries, send us a DM on Instagram.</p><p class="eng">문의와 제안은 인스타그램 DM으로 보내 주세요.</p><a class="ig" href="https://www.instagram.com/studio.safehouse" target="_blank" rel="noopener"><i class="igi" aria-hidden="true"></i><span lang="en">Contact us</span> <small>인스타그램으로 연락하기</small></a></div>"""
import os
os.makedirs('about',exist_ok=True)
open('about/index.html','w').write(page('스튜디오 소개 | STUDIO SAFEHOUSE','드라마와 게임, 앱을 만드는 STUDIO SAFEHOUSE를 소개합니다',about,'<link rel="stylesheet" href="/site.css?v=27">').replace('/img/redsand.jpg','/img/about-dawn.jpg').replace('content="https://safehousestory.com/"','content="https://safehousestory.com/about/"'))
if len(sys.argv)>1: exec(open(sys.argv[1]).read())
