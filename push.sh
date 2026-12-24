set -e
# stop if another chat has published since the last take-over (.stand = last known commit of the branch "source")
git -C /home/claude/subversiv-rec fetch -q origin source
N=$(git -C /home/claude/subversiv-rec log --format='%an %h %s' "$(cat /home/claude/sv/.stand 2>/dev/null || echo none)..FETCH_HEAD" 2>/dev/null | grep -v '^instagram-job' || true)
if [ ! -s /home/claude/sv/.stand ] || [ -n "$N" ]; then echo "STOPP: auf GitHub liegt Neueres, erst uebernehmen (tools, src, root, UEBERGABE.md), dann .stand setzen:"; echo "$N"; exit 4; fi
# take over what the nightly job added since the last push (posts.json is merged by code)
cd /home/claude/subversiv-rec && git fetch -q origin main source && git checkout -q source && git reset -q --hard FETCH_HEAD 2>/dev/null; git fetch -q origin source && git reset -q --hard FETCH_HEAD
python3 - <<'P'
import json,shutil,os
a='/home/claude/subversiv-rec/ig/';b='/home/claude/sv/ig/'
A=json.load(open(a+'posts.json'));B=json.load(open(b+'posts.json'));k={x['code'] for x in B};n=[x for x in A if x['code'] not in k]
for x in n: shutil.copy(a+'posts/%s.jpg'%x['code'],b+'posts/')
if n: json.dump(sorted(B+n,key=lambda x:-x['time']),open(b+'posts.json','w'),ensure_ascii=False,indent=1);print('neue Posts uebernommen:',len(n),'- bitte neu bauen');raise SystemExit(3)
P
git checkout -q main && git fetch -q origin main && git reset -q --hard FETCH_HEAD
cd /home/claude/subversiv-rec && git checkout -q main && find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .github ! -name README.md -exec rm -rf {} + && cp -a /home/claude/sv/site/. . && git add -A && (git diff --cached --quiet || git commit -qm "$1") && git push origin main 2>&1 | tail -1
git checkout -q source && rm -rf tools ig yt covers && cp -a /home/claude/sv/tools /home/claude/sv/ig /home/claude/sv/yt . && ([ -d /home/claude/sv/covers ] && cp -a /home/claude/sv/covers . || true) && rm -rf instagram src && cp -a /home/claude/sv/src . && rm -rf src/Bilder/_aussortiert && rm -rf root && cp -a /home/claude/sv/root . && cp /home/claude/sv/birds-web.mp4 /home/claude/sv/birds.jpg /home/claude/sv/greif-logo.png /home/claude/sv/subvrsv-wortmarke.png /home/claude/sv/xndl-maske.png /home/claude/sv/xndl-logo.svg /home/claude/sv/clown.mp4 /home/claude/sv/poster.jpg /home/claude/sv/push.sh . && cp /home/claude/sv/README-source.md README.md && cp /home/claude/sv/UEBERGABE.md . && rm -rf tools/__pycache__ && git add -A && (git diff --cached --quiet || git commit -qm "$1") && git push origin source 2>&1 | tail -1; git checkout -q main
git -C /home/claude/subversiv-rec rev-parse source > /home/claude/sv/.stand
