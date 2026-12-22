// share pictures: the middle square (WhatsApp) works on its own, the full picture too
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1200,height:1900}});await p.goto('file:///home/claude/sv/npm/share.html');
await p.evaluate(s=>{document.getElementById('lo').innerHTML=s},fs.readFileSync('../xndl-logo.svg','utf8').replace(/fill="[^"]*"/,'fill="#c01616"'));await p.waitForTimeout(900);
for(const [i,o] of [['u','../ig/share-dach.jpg'],['x','../ig/share-xndl.jpg'],['l','../ig/share-start.jpg']])await p.locator('#'+i).screenshot({path:o,type:'jpeg',quality:86});await b.close()})()
