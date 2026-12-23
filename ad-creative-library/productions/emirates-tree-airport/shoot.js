const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const sv=http.createServer((q,a)=>{const f=path.join(__dirname,q.url.split('?')[0]);if(!fs.existsSync(f)){a.writeHead(404);return a.end()}a.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':'text/html'});a.end(fs.readFileSync(f))}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text().slice(0,300)));
await p.goto(`http://localhost:${sv.address().port}/scene.html`);await p.waitForFunction('window.ready',null,{timeout:12000});
for(const k of process.argv.slice(2)){const t=Date.now();const d=await p.evaluate(k=>window.go(k),k);fs.writeFileSync(k+'.jpg',Buffer.from(d.split(',')[1],'base64'));console.log(k,Date.now()-t)}await b.close();sv.close()})();
