# Baut die Einzelblätter (PDF) für STOICH, GUNPORN und RUSHYA aus kit.html und texte.html
import re,html
from PIL import Image
S='/home/claude/sv/';B=S+'src/Bilder/'
Image.open(B+'01_Cover/Gunporn-pretty-pretty-please-JAP.webp').convert('RGB').save('gunporn-jap.jpg',quality=92)
Image.open(B+'03_Flyer-Artwork/RushYaPoster1.webp').convert('RGB').save('rushya-flyer.jpg',quality=95)
k=open('kit.html',encoding='utf8').read();head=k[:k.index('<section')].replace('<title>XNDL press kit','<title>@@ press kit')
tail=k[k.rindex('</section>')+10:]
t=open(S+'tools/presskit/texte.html',encoding='utf8').read()
txt=lambda n:''.join(re.findall('<p>.*?</p>',t.split('<h2>%s</h2>'%n)[1].split('<h2>')[0],re.S))
foot=lambda l,n:'<div class="f"><span>Contact: <a href="mailto:info@subvrsv.de">info@subvrsv.de</a></span><span><a href="%s">%s</a></span></div>'%(l,n)
def w(n,sec): open('sheet-%s.html'%n.lower(),'w',encoding='utf8').write(head.replace('@@',n)+sec+tail)
i=k.index('>STOICH</h1>');s=k.rindex('<section',0,i);st=k[s:k.index('</section>',s)+10]
w('STOICH',re.sub('<div class="f">.*?</div>',foot('https://stoich.bandcamp.com','stoich.bandcamp.com'),st,flags=re.S))
tb=lambda R:'<table>%s</table>'%''.join('<tr><td>%s</td><td>%s</td></tr>'%r for r in R)
def sheet(n,img,facts,rel,img2,cap,w2,f,more=''):
    w(n,'<section class="p"><div class="two" style="align-items:end;margin-bottom:8mm"><img class="im" src="%s" alt=""><div><h1 class="fit" style="width:83mm;margin-bottom:4mm">%s</h1>%s</div></div>%s<div class="two" style="grid-template-columns:1fr %dmm;margin-top:8mm;align-items:start"><div><h2>Releases</h2><table class="rl">%s</table></div><div><img class="im" src="%s" alt=""><p style="font-size:8.5pt;color:#ccc;margin:2mm 0 0">%s</p></div></div>%s</section>'%(img,n,tb(facts),txt(n),w2,''.join('<tr><td>%s</td><td style="text-align:left;color:#fff">%s</td></tr>'%r for r in rel)+more,img2,cap,foot(*f)))
sheet('GUNPORN','gunporn.jpg',[('Vocals','Bleubird, Siaz, Nomad, Marcus Graap'),('Music','XNDL'),('Years','2004 to 2005')],[('2006','Pretty, Pretty, Please, Japan Edition, CD'),('2005','Pretty, Pretty, Please, Instrumentals'),('2004','Pretty, Pretty, Please, LP')],'gunporn-jap.jpg','Japan Edition, 2006, limited to 1000 copies',72,('https://xndl.bandcamp.com/album/gunporn-instrumentals','Listen: Gunporn Instrumentals'))
sheet('RUSHYA','rushya.jpg',[('Vocals','Ancient Mith, Denver'),('Music','XNDL, Augsburg'),('Mastering','XNDL'),('Formed','2003')],[('2006','A Modern Day McCarthy, CD album'),('2005','Plastic / Rush Ya, split LP with Mattr.')],'rushya-flyer.jpg','Flyer, album release party, Larimer Lounge',58,('https://ancientmith.bandcamp.com/album/a-modern-day-mccarthy','Listen: A Modern Day McCarthy'),'</table><h3 style="margin:5mm 0 1.5mm">Compilations</h3><table class="rl">'+''.join('<tr><td>%s</td><td style="text-align:left;color:#fff">%s</td></tr>'%r for r in [('2008','“Heart Called Machine”, Ponowai Flora Sampler'),('2006','“Monarchist Of Town”, Offbeats 3.0'),('2005','“1980”, Offbeats 2.1')]))
