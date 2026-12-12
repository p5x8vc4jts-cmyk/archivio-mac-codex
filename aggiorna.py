from pathlib import Path
import os,json,datetime,shutil,stat,sys,collections
os.umask(0o077)
from configura import DATA as B, KEY, PORT
SOURCE=Path(__file__).resolve().parent
H=Path.home()
os.environ.setdefault('TZ','Europe/Rome')
import time
time.tzset()
now=datetime.datetime.now()
day=str(now.date())
def date(t):return str(datetime.datetime.fromtimestamp(t).date())
def save(p,s):
 t=p.with_suffix('.tmp')
 t.write_text(s)
 t.replace(p)
prev=B/'.inventario.json'
old=json.loads(prev.read_text()) if prev.exists() else {}
rows={}
errors=[]
for root in 'Desktop Downloads Documents Pictures Movies Music'.split():
 for d,dirs,files in os.walk(H/root,onerror=lambda e:errors.append(str(e))):
  dirs[:]=[x for x in dirs if not x.startswith('.') and Path(d,x) not in (B,SOURCE) and not x.lower().endswith(('.app','.photoslibrary','.musiclibrary','.photolibrary','.bundle','.fcpbundle')) and not os.path.islink(os.path.join(d,x))]
  for n in files:
   if n.startswith(('.','~$')):continue
   p=Path(d,n)
   try:s=p.lstat()
   except OSError as e:errors.append(str(e));continue
   if not stat.S_ISREG(s.st_mode):continue
   k=f'{s.st_dev}-{s.st_ino}-{int(s.st_birthtime)}'
   path=str(p.relative_to(H))
   if k in rows:k+='-'+path
   before=old.get(k)
   birth=date(s.st_birthtime)
   first=before[3] if before else day if old else birth
   rows[k]=[path,s.st_size,date(s.st_mtime),first,birth]
if errors:print('Accessi incompleti',errors[:10])
if '--prima' in sys.argv:
 if not errors:save(B/'.prima.json',json.dumps(rows))
 print('File',len(rows),'GB',sum(x[1] for x in rows.values())/1e9)
 sys.exit(bool(errors))
pre=B/'.prima.json'
start=json.loads(pre.read_text()) if pre.exists() else {}
new=[v for k,v in rows.items() if (k not in old if old else v[4]==day)]
moves=[]
for k,v in rows.items():
 for a,b in [(old.get(k),start.get(k,v)),(start.get(k),v)]:
  if a and a[0]!=b[0]:moves.append(a[0]+' → '+b[0])
log=B/'Resoconti'
log.mkdir(exist_ok=True)
report=log/(now.strftime('%Y-%m-%d_%H-%M-%S')+'.txt')
free=shutil.disk_usage(H).free
total=sum(v[1] for v in rows.values())
def tech(v):return any(t in '/'+v[0] for t in ['/runtime/','/node_modules/','/__pycache__/','/site-packages/','/venv/','/CacheClip/','/huggingface/'])
def review(v):return v[0].startswith('Desktop/Duplicati da controllare/') and v[0]!='Desktop/Duplicati da controllare/README.txt'
rev=[v for v in rows.values() if review(v)]
header=f'{now:%d/%m/%Y %H:%M}   •   {len(rows)} file   •   {total/1e9:.3f} GB logici   •   {free/1e9:.2f} GB liberi\n{len(rev)} file in revisione ({sum(v[1] for v in rev)/1e9:.3f} GB)\n'
label='Prime rilevazioni dal controllo precedente' if old else 'Prima scansione • creazione locale di oggi, arrivi stimati'
def listing(vs):return ''.join(f'{v[1]:,} byte   ~/{v[0]}\n' for v in sorted(vs))
content=header+label+f' • {len(new)} file • {sum(v[1] for v in new)/1e6:.2f} MB\n'+listing([v for v in new if not tech(v)])+'\nSPOSTAMENTI\n'+'\n'.join(moves)+'\n\nIN REVISIONE\n'+listing(rev)+'\nFILE TECNICI RILEVATI\n'+listing([v for v in new if tech(v)])+'\n'.join(errors)
save(report,content)
print(header,label,len(new),sum(v[1] for v in new),len(moves),report)
print(listing([v for v in new if not tech(v)])[:1300])
data=[v+[int(tech(v)),int(review(v))] for v in rows.values()]
from catalogo import catalogo
extra=catalogo()
save(B/'.catalogo.json',json.dumps(extra))
page=(SOURCE/'modello.html').read_text().replace('@@PORT@@',str(PORT)).replace('@@KEY@@',KEY).replace('@@EXTRA@@',json.dumps(extra).replace('<','\\u003c')).replace('@@DATA@@',json.dumps([data,str(H),free,now.strftime('%d/%m/%Y · %H:%M'),day,len(errors),bool(old)],ensure_ascii=True).replace('<','\\u003c'))
save(B/'Dashboard.html',page)
if not errors:
 save(prev,json.dumps(rows))
 if pre.exists():pre.unlink()
