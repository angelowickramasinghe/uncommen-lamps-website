import {readFile,writeFile} from 'node:fs/promises';
const rows=JSON.parse(await readFile('dist/catalogue.json','utf8'));
if(new Set(rows.map(p=>p.id)).size!==rows.length)throw new Error('Duplicate model IDs');
for(const p of rows){if(!p.name||!p.image||!p.creator||!p.url?.startsWith('https://makerworld.com/en/models/'))throw new Error('Incomplete product '+p.id);}
const data='<script type="application/json" id="catalogueData">'+JSON.stringify(rows).replaceAll('<','\\u003c')+'</script>';
let html=await readFile('dist/index.html','utf8');html=html.replace(/<script type="application\/json" id="catalogueData">[\s\S]*?<\/script>/,()=>data);await writeFile('dist/index.html',html);console.log(`Prepared ${rows.length} original source-linked products.`);
