import {createServer} from 'node:http';
import {createReadStream,statSync} from 'node:fs';
import {resolve,extname,sep} from 'node:path';
const root=resolve(import.meta.dirname,'..'),port=Number(process.env.PORT||8000);
const mime={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.json':'application/json'};
createServer((req,res)=>{try{const path=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(path!==root&&!path.startsWith(root+sep)){res.writeHead(403).end();return;}const file=statSync(path).isDirectory()?resolve(path,'index.html'):path;const stat=statSync(file);if(!stat.isFile()){res.writeHead(404).end();return;}res.writeHead(200,{'Content-Type':mime[extname(file)]||'application/octet-stream','Content-Length':stat.size});createReadStream(file).pipe(res);}catch{res.writeHead(404).end('Not found');}}).listen(port,'127.0.0.1',()=>console.log(`BABYMETALCLUB / CONCEPT DEMO: http://127.0.0.1:${port}`));
