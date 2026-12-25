"""Archive data: links WordPress posts to Discogs ids. Ids were read from Discogs label pages and tracklists."""
# post id: (artist line, title, year, catalogue number, discogs path)
REL = {
2263:("Various","Offbeats Vol. 1",2002,"VK/OB|001/2002","master/1246852"),
2260:("Omid / Josh Martinez","Offbeats 7″ Series Vol. 1",2002,"VK/OB|002/2002","master/444450"),
2258:("The Escape Artists","Plot Against Theme",2002,"VK/OB|003/2002","release/72096"),
2253:("Cavemen Speak","Wooden Cast",2003,"VK/OB|004/2003","release/108447"),
2255:("Awol One & Daddy Kev","Number 3 On The Phone",2003,"VK 005","release/102866"),
2249:("Mnemotrauma","Der Audiopath",2003,"VK/OB|006/2003","release/114734"),
2245:("Elusive","Concepts Of Sound",2003,"VK|OB/007/2003","release/137108"),
2241:("Elon.is","Atomik Age",2003,"VK/OB|008/2003","release/137106"),
2243:("Deeskee","Blacklight Sessions",2003,"VK|OB/009/2003","release/141025"),
2237:("Plague Language","Farewell Archetypes",2003,"VK/OB|010/2003","release/207697"),
2235:("The Grouch, Daddy Kev & D-Styles","Sound Advice",2003,"VK/OB|011/2003","release/192441"),
2231:("The Chicharones","Boss Hogs EP",2004,"VK/OB|012/2003","release/288899"),
2225:("Bleubird","Sloppy Doctor",2004,"VK/OB|013/2003","release/240666"),
2219:("Restiform Bodies","Newbliette",2004,"VK|OB/014/2004","master/337535"),
2217:("The Farthest Artists","The Thickest Fog",2004,"VK/OB|015/2004","release/354605"),
2227:("Various","Beyond Space Compilation Vol. 1",2004,"VK/OB|016/2004","release/260954"),
2213:("Neila / Busdriver","Operating Instructions / Smart Buyer",2004,"VK/OB|017/2004","release/294378"),
2215:("Plague Language","Farewell Archetypes Vol. 2",2004,"VK|OB/018/2004","release/317429"),
2223:("The World After 4/02","Vikings & Waffles",2004,"VK/OB|019/2004","release/317436"),
2189:("The Shape Shifters vs. Mnemotrauma","Language Differences / Homesick",2004,"VK/OB|020/2004","release/329077"),
2193:("NgaFsh","Offbeats 7″ Series Vol. 2",2004,"VK/OB|021/2004","release/329080"),
2195:("Gunporn","Pretty, Pretty, Please",2004,"VK|OB/022/2004","release/363624"),
2187:("Thesis Sahib","Wartime Theme Songs For The Modern Ego",2004,"VK/OB|023/2004","release/363640"),
2178:("Various","Offbeats 2.1",2005,"VK/OB|024/2005","release/437315"),
2180:("Epic","Local Only",2005,"VK/OB|025/2005","release/479116"),
2167:("Scott Da Ros","They Made Me Do It",2005,"VK/OB|026/2005","release/483820"),
2185:("Disflex.6","Robot Dreams",2005,"VK/OB|027/2005","release/483986"),
2176:("Soso","Tenth Street And Clarence",2005,"VK|OB/028/2005","release/673164"),
2150:("Various","Shadowanimals Winter Collection 2005",2006,"VK|OB/029/2005","release/628906"),
2161:("Mattr. & Rushya","Plastic / Rush Ya",2005,"ZH/SV|030/2005","release/526068"),
2140:("The Shape Shifters","Adopted By Aliens",2006,"VK|OB/031/2006","release/698853"),
2121:("Astronautalis / Babel Fishh","Split Series Vol. 2",2006,"SV|OB/32/2006","release/868381"),
2129:("Various","Third World Cup 2006",2006,"SUV033","release/743086"),
2116:("XNDL","Still There",2007,"S*V/044/2007","release/868533"),
2105:("Various","Subversion Vol. 1",2007,"SV|045/2007","release/910761"),
2247:("Various","The Offbeaters: The Promotion Assault",2003,"OB|SV/001/2003","release/135803"),
2239:("CFX & XNDL","The Beginning",2003,"OB|SV/002/2003","release/169269"),
2251:("Scheiterhaufen","O.K.!",2003,"SV|OB/003/2003","release/318813"),
2233:("CFX & XNDL","Progress",2003,"OB|SV/004/2003","release/237379"),
2229:("CFX & XNDL","Lofi Music For A Hifi Society",2004,"SV|OB/005/2004","release/562162"),
2221:("CFX & XNDL","Welcome To The Planet Of The Apes",2004,"OB|SV/006/2004","release/526310"),
2169:("XNDL","Primitive Music For Demanding People",2005,"OB|SV/007/2005","release/1046152"),
2156:("XNDL","16bit",2005,"SV|OB/010/2005","release/555888"),
2135:("Various","Offbeats 3.0",2006,"SV|ZH/011/2006","release/674456"),
2153:("Gunporn","Pretty, Pretty, Please (Japan Edition)",2006,"SV|UV/001/2006","release/1171782"),
2289:("STOICH","Official Live Bootleg",2022,"SV|046/2022","release/24014993"),
2284:("STOICH","Instrumentals #1",2022,"SV|047/2022","release/24358196"),
2281:("XNDL","Songs I Really Don't Care About",2007,"CD/DIGITAL/001/2007","release/1149910"),
2278:("XNDL","Bewusstlos",2008,"C*D|002|03/08","release/1282098"),
2275:("XNDL","Orgelstunde",2009,"C*D|003|03/08","release/2060130"),
2271:("XNDL","MMXIV",2014,"C*D|004|12/15","release/6504312"),
2265:("Elektrojudas & XNDL","Elektrojudas / XNDL",2014,"C*D/AC I LP I 004","release/6647174"),
2386:("Various","Ponowai Flora Sampler",2008,"FLORA SP","release/1295119"),
2382:("Various","Intrication",2014,"","release/5488001"),
2378:("Various","Imputed",2013,"","release/4526421"),
2375:("Chryso & Edward Atlantis","Lipstick Of The Reddest Color",2013,"","release/4555858"),
2372:("Various","Goose Bumps 4.0",2010,"","release/2610500"),
2370:("Various","Goose Bumps Vol. 3",2009,"","release/2004482"),
2364:("Various","Memory",2010,"mism04","release/2193015"),
2354:("Various","Hold Yr Tongue",2008,"","release/1839084"),
2351:("Brzowski","Blooddrive Vol. 2",2008,"","master/1103455"),
2348:("Various","The Heart On The Right Spot",2007,"","release/1135438"),
2344:("Soda","Feat. Soda",2007,"AR06","release/1162369"),
2340:("The Mole","Mutamigradaptation",2006,"","master/296386"),
2337:("Various","Calderas Of Mind",2006,"","release/722579"),
2334:("Various","Best Friends",2006,"","release/650185"),
2328:("Various","Wisdom In Chains",2004,"HHV006 / PMC001","release/557015"),
2314:("Various","Dark Rooms",2002,"","master/339300"),
2311:("Various","Tightclub 3",2001,"","release/4216207"),
}
D="release/"
EXTRA=[
dict(key='stoich-bibbity',cat='sv',artist='STOICH',title='Bibbity',year=2024,no='',dg='release/39531569',cover='/home/claude/sv/covers/stoich-bibbity.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '1 March 2024'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='Single by STOICH, with its own video.',tracks=['1 Bibbity']),
dict(key='stoich-down-south',cat='sv',artist='STOICH',title='Down South (XNDL Remix, Vinyl Version)',year=2024,no='',dg='',cover='/home/claude/sv/covers/stoich-down-south.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '14 March 2024'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='The vinyl version of the track from Rejection Of Pleasure as a single, remixed by XNDL.',tracks=['1 Down South (XNDL Remix, Vinyl Version)']),
dict(key='stoich-long-road',cat='sv',artist='STOICH',title='Long Road (XNDL Remix)',year=2024,no='',dg='',cover='/home/claude/sv/covers/stoich-long-road.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '11 January 2024'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='Remix by XNDL, released as a single.',tracks=['1 Long Road (XNDL Remix)']),
dict(key='stoich-abracadabra',cat='sv',artist='STOICH',title='Abracadabra (Vinyl Version, US/CA)',year=2023,no='',dg='',cover='/home/claude/sv/covers/stoich-abracadabra.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '1 December 2023'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='The version for the United States and Canada, released as a single.',tracks=['1 Abracadabra (Vinyl Version, US/CA)']),
dict(key='stoich-million-masks',cat='sv',artist='STOICH',title='Million Masks (Extended Vinyl)',year=2023,no='',dg='',cover='/home/claude/sv/covers/stoich-million-masks.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '1 December 2023'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='The extended vinyl version, released as a single.',tracks=['1 Million Masks (Extended Vinyl)']),
dict(key='xndl-uar-extended-edition',cat='sv',artist='XNDL',title='UAR (Extended Edition)',year=2026,no='',dg='',cover='/home/claude/sv/covers/uar-extended.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, WAV'), ('Released', '12 May 2026'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='The extended edition of UAR with a new master and two exclusive bonus tracks. The concept album about humanity’s incorrigibility. Released exclusively for the artist network Subvert.',tracks=['1 UAR begins', '2 this is UAR', '3 logical consequence', '4 beast from the east', '5 local UAR', '6 UAR is over', '7 bomb-ay-the-harder-way (bonus track)', '8 es war einmal (bonus track)']),
dict(key='xndl-schoenheit',cat='sv',artist='XNDL',title='Schönheit',year=2026,no='',dg='release/39531554',cover='/home/claude/sv/covers/schoenheit.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '5 January 2026')],intro='',tracks=['1 Schönheit']),
dict(key='xndl-uar',cat='sv',artist='XNDL',title='UAR',year=2024,no='',dg='release/32140443',cover='/home/claude/sv/covers/uar.jpg',bc='2174483145',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, 6 × File, WAV'), ('Released', '20 October 2024'), ('Artwork', 'XNDL / SUBVRSV*RTS')],intro='The concept album about humanity’s incorrigibility. All tracks were produced in 2024.',tracks=['1 UAR begins', '2 this is UAR', '3 logical consequence', '4 beast from the east', '5 local UAR', '6 UAR is over']),
dict(key='xndl-bibbity',cat='sv',artist='XNDL',title='Bibbity (Instrumental Version)',year=2024,no='',dg='',cover='/home/claude/sv/covers/bibbity.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Single'), ('Released', '18 May 2024')],intro='',tracks=['1 Bibbity (Instrumental Version)']),
dict(key='stoich-xndl-rejection-of-pleasure-instrumentals-i',cat='sv',artist='STOICH / XNDL',title='Rejection Of Pleasure, Instrumentals I',year=2024,no='',dg='release/29824900',cover='/home/claude/sv/covers/rop-instrumentals.jpg',det=[('Label', 'subversiv*rec'), ('Format', 'Digital, Album'), ('Released', '11 February 2024')],intro='The vinyl instrumentals of Rejection Of Pleasure, produced by XNDL.',tracks=['1 million masks (extended vinyl instrumental)', '2 time lapse (vinyl instrumental)', '3 mystics (vinyl instrumental)', '4 down south (vinyl instrumental)', '5 rejection of pleasure (vinyl instrumental)', '6 bread crumbs to empathy (vinyl instrumental)', '7 poison (vinyl instrumental)', '8 abracadabra (extended vinyl instrumental)', '9 the long road (vinyl instrumental)']),
dict(key='xndl-schattenwelten',cat='cd',artist='XNDL',title='Schattenwelten',year=2014,no='',dg='',cover='/home/claude/sv/covers/bc-schattenwelten.jpg',bc='1513443736',det=[('Format', 'Digital, Album'), ('Released', '6 December 2014')],intro='A collection of previously unreleased tracks and versions, made between 2004 and 2014.',tracks=['1 felicific calculus', '2 Donnergrollen', '3 Sensi', '4 Falle', '5 Depression', '6 Personal Jesus', '7 Zwischenfall', '8 S.O.S.', '9 XNDL live @ Subversion 2011']),
dict(key='cfx-xndl-the-plague',cat='co',artist='CFX & XNDL',title='The Plague',year=2004,no='enfant 01',dg='release/309800',cover='/home/claude/sv/covers/the-plague.jpg',det=[('Label', 'Enfant Terrible – enfant 01'), ('Format', 'Vinyl, LP, 520 copies'), ('Country', 'Netherlands'), ('Released', '16 July 2004'), ('Genre', 'Electronic'), ('Style', 'Abstract, Electro, Experimental')],intro='Split LP by CFX and XNDL on the Dutch label Enfant Terrible, with a remix by Radikale Analog Fraktion.',tracks=['A1 CFX – Esined', 'A2 CFX – Clinic', 'A3 CFX – Glad To See', 'A4 CFX – Startrek', 'B1 XNDL – The Plague', 'B2 XNDL – Monstrous', 'B3 XNDL – Terrorizer', 'B4 XNDL – Bad', 'B5 XNDL – Mother (Radikale Analog Fraktion Remix)']),
dict(key='xndl-sir-cut-mediacontrast-show',cat='co',artist='XNDL & Sir Cut',title='Mediacontrast Show',year=2001,no='',dg='release/3312954',cover='/home/claude/sv/covers/mediacontrast.jpg',det=[('Label', 'Mucho Tapez'), ('Format', 'Cassette, Mixed'), ('Released', '2001')],intro='Mixtape by Sir Cut and XNDL. Underground hip hop and turntablism on cassette, made with Punchline Magazine.',tracks=[]),
dict(key="stoich-rejection-of-pleasure-lp",cat="sv",artist="STOICH",title="Rejection Of Pleasure",year=2024,no="SV|050|2024",dg=D+"29820616",cover="Bilder/01_Cover/STOICH-rejection-of-pleasure-press-kit.webp",
 det=[("Label","subversiv*rec"),("Format","Vinyl, LP, Limited Edition, Numbered, Dark Green Transparent"),("Released","2024")],
 intro="The vinyl edition of the first STOICH album. Vocals by DRUNKEN CHILD, production by XNDL.",
 tracks=["A1 Million Masks","A2 Time Lapse","A3 Mystics","A4 Down South","A5 Rejection Of Pleasure","B1 Bread Crumbs To Empathy","B2 Poison feat. StapleMouth","B3 Abracadabra","B4 The Long Road"]),
dict(key="stoich-total-rejection-of-pleasure",cat="sv",artist="STOICH",title="Total Rejection Of Pleasure",year=2023,no="SV|048|2023, SV|049|2023",dg=D+"29835139",cover="__preorder__",bc="993547199",
 det=[("Label","subversiv*rec"),("Format","CD and Cassette, Album, Limited Edition"),("Released","2023")],
 intro="The first full album by STOICH on CD and cassette. Vocals by DRUNKEN CHILD, production by XNDL.",
 tracks=["1 Million Masks","2 Time Lapse","3 Mystics (Tape Version)","4 Bread Crumbs To Empathy","5 Poison feat. StapleMouth","6 Abracadabra","7 Rejection Of Pleasure","8 Circus (Bonus Track)","9 Down South","10 The Long Road","11 One Of Them","12 Medieval Times","13 The Intromental","14 Legba","15 SD Alley feat. Gelly F1sh","16 Counting Pennies","17 Sunrise Over Tijuana"]),
dict(key="gunporn-xndl-instrumentals",cat="sv",artist="Gunporn / XNDL",title="Pretty, Pretty, Please Instrumentals",year=2005,no="SV|OB/009/2005",dg=D+"363327",cover="/home/claude/sv/covers/gunporn-instrumentals.jpg",bc="4153741840",
 det=[("Label","subversiv*rec"),("Format","CDr"),("Released","2005")],intro="",
 tracks=["01 Sun Up, Gun Down","02 Rappity Rap Rap","03 Pretty, Pretty, Please","04 Deaf People Dance","05 Sandcastle Carnage","06 Dawgville","07 My Cunt Tree Tis Of Thee","08 It´s Funny Cus It´s True","09 Safe And Away","10 U Get On My Tits","11 Go West","12 Aliens","13 Loungin´4 Life"]),
dict(key="rushya-a-modern-day-mccarthy",cat="co",artist="Rushya",title="A Modern Day McCarthy",year=2006,no="FLORA 11",dg=D+"715711",cover="/home/claude/sv/covers/rushya-mccarthy.jpg",bc="3796887376",
 det=[("Label","Ponowai Flora, subversiv*rec"),("Format","CD, Album"),("Released","May 2006"),("Genre","Electronic, Hip Hop"),("Artwork","Chojin")],
 intro="The first album by Rushya. Vocals by Ancient Mith from Denver, production and audio mastering by XNDL from Augsburg.",
 tracks=["1 Red Alert Ain´t Just A DJ","2 The Monarchists Of My Town","3 Horse And Buggy Crossing Signs","4 1980","5 Coffinshakers","6 Knight Riders feat. Sentence","7 West Side Of The Rockies","8 Slowenien","9 Suicide Musical Notes","10 Gypsy The Roadie feat. Bleubird","11 Robbin´ The Childhood","12 Six Million Ways To Live feat. Demune","13 Sky Scraper Safety Classroom, Safety"]),
dict(key="ohmacht-sprachlos",cat="sv",artist="Ohmacht",title="Sprachlos",year=2007,no="zappendust01",dg=D+"1044148",cover="/home/claude/sv/covers/ohmacht.jpg",
 det=[("Label","Zappendust, subversiv*rec"),("Format","CD, Album"),("Released","2007")],intro="",
 tracks=["1 Muur","2 Chrüz","3 Tagebuech","4 Sprachlos","5 Badwanne feat. Notthesame","6 Pedaloboot","7 Schueschachtle","8 Träne","9 Fride feat. Materpfahl","10 Fridhof","11 Grabe","12 Schaf","13 Pyjama","14 Gloube","15 Maisfäud","16 Ängle / Hidden Track"]),
dict(key="xndl-dharma",cat="sv",artist="XNDL",title="Dharma",year=1999,no="OTM03/99",dg=D+"526323",cover="/home/claude/sv/covers/dharma.jpg",det=[("Label","subversiv*rec"),("Format","CDr, Mixed"),("Released","1999")],intro="Early DJ mix by XNDL, made before the label was founded.",tracks=[]),
dict(key="xndl-syntax-autism",cat="sv",artist="XNDL & Syntax",title="Autism",year=1998,no="",dg=D+"35635738",cover="/home/claude/sv/covers/autism.jpg",det=[("Label","subversiv*rec"),("Format","2 × CDr, Mixed, Mixtape"),("Released","1998")],intro="Early mixtape, made before the label was founded.",tracks=[]),
]
BC={2116:"2381009835",2156:"2876993078",2289:"4052991193",2284:"2029605769",2271:"731008013"}
BCS={"xndl-bewusstlos":"1319316899","cfx-xndl-lofi-music-for-a-hifi-society":"1252445429","xndl-orgelstunde":"286992439","stoich-xndl-rejection-of-pleasure-instrumentals-i":"4250738438"}
BCURL={"1319316899":"https://xndl.bandcamp.com/album/bewusstlos","1252445429":"https://xndl.bandcamp.com/album/lofi-music-for-a-hifi-society","286992439":"https://xndl.bandcamp.com/album/orgelstunde-2","4250738438":"https://stoich.bandcamp.com/album/rejection-of-pleasure-instrumentals-i","4153741840":"https://xndl.bandcamp.com/album/gunporn-instrumentals","2174483145":"https://xndl.bandcamp.com/album/uar","3796887376":"https://ancientmith.bandcamp.com/album/a-modern-day-mccarthy","2381009835":"https://xndl.bandcamp.com/album/still-there","2876993078":"https://xndl.bandcamp.com/album/16-bit","4052991193":"https://xndl.bandcamp.com/album/official-live-bootleg-stoich","2029605769":"https://xndl.bandcamp.com/album/stoich-instrumentals-1","731008013":"https://xndl.bandcamp.com/album/mmxiv","993547199":"https://stoich.bandcamp.com/album/total-rejection-of-pleasure","1513443736":"https://xndl.bandcamp.com/album/schattenwelten","1217097490":"https://drunkenchild.bandcamp.com/album/spit-shine-derivatives"}
YT=[("utmkabxIDl8","XNDL - Antestor",["XNDL"]),("3ZcyCF6CHoQ","Bibbity",["STOICH"]),("jCAMMjHtduA","Operation Weirdo (video version)",["STOICH","Drunken Child"]),("QQg-KNOpa7Q","Counting Pennies",["STOICH","Drunken Child"]),("eb8S3-XcEGs","Total Rejection Of Pleasure (official teaser)",["STOICH"]),("GVzSgi-pvrA","The Introduction",["STOICH"]),("n0SIcuJgFyw","Legba",["Drunken Child","STOICH"]),("ipQtes-vNJA","S.D. Alley",["Drunken Child","STOICH"]),("Qq9grLe5x_U","XNDL - Daaark",["XNDL"]),("_AAv5chhGyw","O.T.M. at X-Large Festival I",["O.T.M."]),("-pdzPsW1jX4","Rejection Of Pleasure (official teaser)",["STOICH"]),("PGFUTDsfkN8","Rejection Of Pleasure (intro)",["STOICH"]),("483uAHh3fTk","XNDL - No Fyah",["XNDL"]),("JUWNThuOQx8","XNDL - Brecher",["XNDL"])]
# name | discogs id | regex (None = name itself) | restrict to post ids (for ambiguous names)
A=r"""XNDL|48914||
STOICH|14183110||
O.T.M.|43170|Offbeat Turntable Mechanics|2263
Drunken Child|11570555||
CFX|92215||
Scheiterhaufen|43173||
Mnemotrauma|43169||
Gunporn|249477||
Rushya|301957||
Soda|222825|So-DA\b|Soda\b|2247,2344,2156
Elektrojudas|751417||
Syntax|80832||
Omid|44359|Omid|
Josh Martinez|44360||
The Escape Artists|50430|Escape Artists|
Cavemen Speak|79717||
Awol One|57509||
Daddy Kev|64774||
Elusive|100394||2245
Elon.is|223805||
Deeskee|99384||
Plague Language|137575||
The Grouch|82947||
D-Styles|53529||
The Chicharones|183229|Chicharones|
Bleubird|172579||
Restiform Bodies|106995||
The Farthest Artists|419754|Farthest Artists|
Neila|103272||
Busdriver|46108|Bus ?driver|
The World After 4/02|179235|World After 4/02|
The Shape Shifters|203728|Shape ?shifters|
NgaFsh|212667|Nga ?Fi?sh|
Thesis Sahib|100958||
Scott Da Ros|319775||
Disflex.6|30154|Disflex\.? ?6|
Ohmacht|883263||
Mattr.|302465|Mattr\b|
Soso|179230|SoSo|2176,2180
Epic|226649||2180,2150,2116
Astronautalis|335035||
Babel Fishh|459824||
Dichotomy|43167||
Anonymous Inc.|43168|Anonymous Inc|
Buck 65|35528||
Kunga 219|157229||
DJ Moves|157232||
White Collar Criminals|240096||
Sixtoo|43174||
Stacs Of Stamina|43175||
Why?|336745|Why\?|2247
Dday One|94044|Dday.?One|
Emynd|83466||
Alias|48536||2227,2225,2187
Sole|48506||2227,2225
Bomarr Monk|205751||
Telephone Jim Jesus|64772||
Passage|55553||2227
JD Walker|205752||
Odd Nosdam|32301||
Ognihs|205754||
John Tsunam|137588||
Myn Dwun|301956||
Existereo|103267||
Metfly|148055||
Subtitle|103261||
Id Obelus|301960||
Nomar Slevik|214926||
K-the-I???|137579|K-the-(\?\?\?|I\?\?\?|-\?\?\?)|
Brzowski|301958||
Raj|103270|Raj\b|Rajibot|2243,2178
Iami|301959||
Calm|501278||2135
Univac|459825||
Brenmar|501277||
Tapemouth|501279||
Mr. Cooper|310583|Mr\. ?Cooper|2135
Curse Ov Dialect|138689||
Seven Star|161966||
Gordon|171694||2135
Shadow Huntaz|153840||
Kareem|26687||
Nomad|214934||2135,2150,2195
My New Face|501280||
LFO Demon|74367||
Proteus|316308||
Normablock|342913||
Deviant|546700||2129
Boom & Birds|212223||
Manuvers|111153||
Epstein|144548||
Miles|304548||2129
La Mano Fria|306943||
Doshy|166126||
Lakritze|197678||
Sputnik Booster|154158||
Kashmir|753255||2105
Loki|753254||2105
Ytcracker|753253||
Le Siff|166121||
Zet|166119||2105
Aceyalone|53608||
Murs|58554||
Mikah 9|20773|Mikah ?9|
Self Jupiter|82957||
Peace|18515||2245
LuckyiamPSC|136564|PSC\.? ?Luckyiam|
Phoenix Orion|190280||
2Mex|57508||
Liferexall|103257|Life ?rexall|
Doc Lewd|103258||
Matre|103259||
Maleko|103260||
Joe Dub|309379||
Nonaim|103269||
Tommy V|57510||
Die|197949|feat\. Die\b|2243
Zez One|103263||
Eye Cue|173653||
Rashinel|103265||
Dave Dub|315233||
Longevity|103273||
Xololanxinxo|82962||
Spaceranger|103271||
Halekost|103246||
Z-Man|58209||
Dublin|103247||2241
Sunset Leagues|103248||
Mercury|103249||2241,2185
Noah23|137576|Noah ?23|
Kaeoflux|137578||2237
Orphan|137582||2237,2215
Distant Relatives|137580||
Troubadour|206849||
Intercomm|137581||
iCON the Mic King|108545||
David Ramos|137583||
Aloeight|137591||
StapleMouth|137585||
Helix|137586||2237,2215
Whimbly Smallfry|137587||
Unauthordox|137589||
Shoshin|137584||
Ceschi|221777||
Penny|178467||2215
Of Proliteariots|220234|Proliteariots|
Desolate|221779||2215
Demune|214913||
Athena|221780||2215
Paul Fava|221781||
Zucchini Drive|441651||
Siaz|214933|Siaz|2150,2229,2253,2195
Marcus Graap|332167|Marcus\b|2150,2195
Nuccini!|458036|Nuccini|
DJ Shortrock|458037|Shortrock|
Dan The Idiot|179229|Dan (& )?the Idiot|
Pip Skid|235773||
Micill Write|606846||
Conspiracy|229351||2180
Time|591494||2116
Gelly F1sh|11570558||
Ancient Mith|302464|Ancient Mith|Edward Atlantis|
Kegs|228360|Kegs|2193
Extra Kool|313866|Extra Kool|
Circus||feat\. Circus|2189
Haiir|179233|Haiir|
Ahmuse|179227|Ahmuse|
Jo Da Great|179228|Jo Da Great|
Kommissar Hjuler Und Frau|526739|Kommissar Hjuler|
Cyne|93025|Cyne|
Amateur Dramatics|338393|Amateur Dramatics|
Betties Blues|320954|Betties Blues|
Mystified|249584|Mystified|
Chryso|986467|Chryso|
The Mole|214930|The Mole|2340,2187"""

# streaming links: release key -> (Spotify album, Apple Music album, Amazon Music address); None = not found there
# checked 2026-12-25 by title, artist and year. Left out on purpose because Spotify plays (almost) nothing of them:
# Atomik Age, Offbeats 3.0, Goose Bumps 4.0, Lipstick Of The Reddest Color. Farewell Archetypes 1 and 2 are one album there.
# UAR (Extended Edition) is only on Subvert (SUBV in render.py)
STREAM={
 'stoich-bibbity':('1G6wCa6n5gtypv3KkC3tsF', 'bibbity-single/1777552549', None),
 'stoich-down-south':('7vmawIu20pQziF0XHS5koq', 'down-south-feat-drunken-child-xndl-remix-vinyl-version/1734360809', None),
 'stoich-long-road':('07JxYoFv4wpQa8j5eAGTpY', 'long-road-feat-drunken-child-xndl-remix-single/1723875967', None),
 'stoich-abracadabra':('4QltaJEND9X4t5cCO0R4z6', 'abracadabra-vinyl-version-us-ca-single/1720305642', None),
 'stoich-million-masks':('0rxsM59A0rakaRWttbO5tZ', 'million-masks-feat-drunken-child-xndl-extended-vinyl/1716861622', None),
 2289:('11djEdt7hNWJ136dOCITiv', 'official-live-bootleg-feat-drunken-child-single/1634535091', None),
 2255:('6G09CFKtIhlPL9HHOweQCc', 'number-3-on-the-phone/1695602835', 'https://www.amazon.com/music/player/albums/B00860RSLU'),
 2243:('2xAgRepcQmOk1lIgezU8GF', None, 'https://www.amazon.com/dp/B0010GKDKU'),
 2241:(None, 'atomik-age/1730628800', 'https://www.amazon.com/music/player/albums/B0CV7J2ZJJ'),
 2237:('6iW1PGL6Tlzx7Cs9mFYx3O', None, 'https://music.amazon.com/albums/B00OKGDZ7A'),
 2235:('3hh0R9pLuqxxv9d8aSLICB', 'sound-advice/1694116396', 'https://www.amazon.com/dp/B000SHJ5HY'),
 2231:('1z00XkhOIDg3tDHHwnJSgj', 'boss-hogs/650227723', 'https://www.amazon.com/dp/B00CWLNEF8'),
 2225:('7ulzHSTdYsflAafCNMiNbD', 'sloppy-doctor/327875653', 'https://www.amazon.com/dp/B000S51TSO'),
 2187:('4fNKl8XwzncCtmUA3suGZP', 'war-time-theme-songs-for-the-modern-ego/518972707', 'https://www.amazon.com/dp/B007U74Y08'),
 2176:('4x9jAZZwC2b8uENQowUa2w', 'tenth-street-and-clarence/327876749', 'https://www.amazon.com/dp/B000SY5FBC'),
 2140:('3oQGw7G0rLnVwANWzeCsoK', 'adopted-by-aliens/1693521100', 'https://www.amazon.com/dp/B0C8SFGFTX'),
 2258:('5I5CEai7rJSBjjjE08H1K0', 'plot-against-theme/1601288562', 'https://www.amazon.com/dp/B07Z847VFM'),
 2253:('26R790ClfjrJqgQdMt9jiK', 'wooden-cast/1119410899', 'https://www.amazon.com/dp/B01GGU3O0U'),
 2337:('0Qqu5i4stUIkPDsO5tJbA6', 'calderas-of-mind/1674708467', 'https://www.amazon.de/dp/B00R3JAR4A'),
 'rushya-a-modern-day-mccarthy':('6vzB3jpGgE8nMyo3Ks9Em6','a-modern-day-mccarthy/262419802', 'https://www.amazon.com/dp/B001668VO4'),
 2215:('6iW1PGL6Tlzx7Cs9mFYx3O',None,'https://music.amazon.com/albums/B00OKGDZ7A'),
 2180:('5xpzmQhfJkpONrT1s2ahm8','local-only/1105842135',None),
 2185:('1TRl9ZktueroIAAcuou50B',None,None),
 2344:('7HD0vRFh7jFuAuBZfCwDMn','feat-soda/1713926223',None),
 2348:('48wwiLnO960pMN9hT0i3cl','the-heart-on-the-right-spot/1688090748',None),
 2161:('6LwOB0uTZUh0ciGPYoxZZQ',None,None),  # only Mattr's half (Plastic EP)
 2271:('3wGyhhYKCkIjNaLoEWeeo1', 'mmxiv/1509440066', 'https://www.amazon.com/dp/B087G5ZQYJ'),
 'xndl-schattenwelten':('3IaxLRvRcmvWBrlgV8cnbx', 'schattenwelten/1612036277', None),
 2284:('6XhJ1ePdcKNh3nuqC0MeZt', 'stoich-instrumentals-1-instrumental-version-ep/1643182603', None),
 'stoich-xndl-rejection-of-pleasure-instrumentals-i':('5H2B3WHysIJdykv07vtL57', 'rejection-of-pleasure-instrumentals-i/1731002964', 'https://music.amazon.com/albums/B0CVFXL3N3'),
 'xndl-uar':('2P104OuaBwuP1NqKe8lOhI', 'uar-ep/1775716196', None),
 'xndl-bibbity':('35HgaO0YYgahzOqGGDRV6p', 'bibbity-instrumental-version-single/1747669444', None),
 'xndl-schoenheit':('1vk6JAZTeQnm3s7oqTJ81O', 'schoenheit-single/1866306101', None),
}
