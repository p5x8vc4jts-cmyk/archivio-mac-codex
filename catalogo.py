from pathlib import Path
import os,json,subprocess,collections,datetime,re
H=Path.home()
def catalogo():
 items=[]
 def add(p,n,b,g,note=''):
  items.append([str(p),b,str(datetime.date.fromtimestamp(p.lstat().st_mtime)),'','',0,0,n,g,note])
 apps=[]
 for root in [Path('/Applications'),H/'Applications']:
  for d,ds,fs in os.walk(root):
   for name in ds[:]:
    p=Path(d)/name
    if name.endswith('.app'):
     ds.remove(name)
     if not p.is_symlink():apps.append(p)
    elif name.startswith('.') or len(p.relative_to(root).parts)>=3:ds.remove(name)
 if apps:
  info=subprocess.run(['du','-sk',*map(str,apps)],capture_output=True,text=True)
  for line in info.stdout.splitlines():
   b,s=line.split('\t',1)
   p=Path(s)
   add(p,p.stem,int(b)*1024,'App','Solo pacchetto app')
  if info.stderr:print('App parzialmente leggibili',info.stderr[:180])
 hub=H/'.cache/huggingface/hub'
 maps={}
 for p in hub.glob('models--*'):
  if p.is_symlink():continue
  paths=set()
  for f in p.rglob('*'):
   if not f.is_file():continue
   z=f.resolve()
   if hub not in z.parents:continue
   if z.name.endswith('.incomplete'):
    if not f.is_symlink():add(z,p.name[8:].replace('--','/')+' · '+z.name[:8],z.stat().st_blocks*512,'Parziale','Download incompleto · verificare se attivo')
   else:paths.add(z)
  maps[p]=paths
 oll=H/'.ollama/models'
 for p in (oll/'manifests').rglob('*'):
  if not p.is_file():continue
  try:
   obj=json.loads(p.read_text())
   paths={oll/'blobs'/x['digest'].replace(':','-') for x in obj['layers']+[obj['config']] if re.fullmatch('sha256:[a-f0-9]{64}',x['digest'])}
   maps[p]={x for x in paths if x.is_file()}
  except (ValueError,KeyError):continue
 owners=collections.Counter(z for paths in maps.values() for z in paths)
 for p,paths in maps.items():
  b=sum(z.stat().st_blocks*512 for z in paths if owners[z]==1)
  group='Ollama' if oll in p.parents else 'Hugging Face'
  name=p.parent.name+':'+p.name if group=='Ollama' else p.name[8:].replace('--','/')
  add(p,name,b,group,'Spazio esclusivo stimato')
 for root in [oll/'blobs',hub/'blobs']:
  b=sum(z.stat().st_blocks*512 for z in root.rglob('*') if z.is_file() and not z.is_symlink() and owners[z]!=1)
  if b:add(root,root.parent.name+' · dati condivisi o non attribuiti',b,'Condivisi','Da analizzare prima di qualsiasi intervento')
 for p in (H/'.cache/whisper').glob('*.pt'):
  if not p.is_symlink():add(p,p.name,p.stat().st_blocks*512,'Whisper')
 return items
