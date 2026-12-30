// Installed native filesystem provider only: no profile boot, session, or inference.
import path from 'node:path';
import fs from 'node:fs/promises';
import os from 'node:os';
import { pathToFileURL } from 'node:url';
const [modulePath,stagePath]=process.argv.slice(2);
if(!modulePath||!stagePath)throw Error('usage: node dsh_discovery.mjs INSTALLED_PROVIDER_MODULE STAGE');
const stage=path.resolve(stagePath),pack=JSON.parse(await fs.readFile(path.join(stage,'PACK.json'),'utf8'));
if(pack.family!=='dsh')throw Error('expected verified DSH stage');
const {FileSystemSkillProvider}=await import(pathToFileURL(path.resolve(modulePath)));
const home=await fs.mkdtemp(path.join(os.tmpdir(),'orca-dsh-discovery-'));
const controller=new AbortController();
const ctx={inject(){},get(){return undefined},logger:{warn(){},debug(){},error(){},info(){}}};
const provider=new FileSystemSkillProvider(ctx,{signal:controller.signal,invalidate(){}},{includeDefaultRoots:true,dshHome:home,agentsHome:home,bundledSkillDir:home,watch:false});
try{
  const observed=await provider.list({cwd:stage});
  const entries=Array.isArray(observed)?observed:observed.candidates;
  const names=entries.map(x=>x.name).sort(),loaded=[];
  for(const item of entries){const d=await provider.get(item,{cwd:stage});if(d)loaded.push(item.name);}
  console.log(JSON.stringify({names,loaded,complete:Array.isArray(observed)||observed.complete===true,inferenceTurns:0,scope:'native filesystem provider only'}));
}finally{await provider.dispose();await fs.rm(home,{recursive:true,force:true});}
