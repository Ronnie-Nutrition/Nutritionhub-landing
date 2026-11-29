"""Guarded deployment of /offer only (outside the verify registry maps)."""
import hashlib, pathlib, subprocess, datetime, json
root=pathlib.Path(__file__).resolve().parents[1]
host='root@64.23.156.59'
old={'index.html':'46de946a8b55c58c28239a4c8527dd33f1d598112679e63c90d5f620f5dae83a','tracking-consent.js':'a36f6c4ebd1d549a15ca1c84fc14add49e9a81ffc7dc899b7dcedd414772410e'}
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
stage='/tmp/nh-offer-'+stamp
subprocess.run(['ssh',host,'mkdir -p '+stage],check=True)
for name in old:
 subprocess.run(['scp',str(root/name),host+':'+stage+'/'+name],check=True)
new={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in old}
script='''import pathlib,hashlib,shutil,subprocess,os
base=pathlib.Path('/var/www/nutritionhub-home/offer')
stage=pathlib.Path(STAGE)
old=OLD
new=NEW
for name,digest in old.items():
 assert hashlib.sha256((base/name).read_bytes()).hexdigest()==digest, 'LIVE DRIFT: '+name
 assert hashlib.sha256((stage/name).read_bytes()).hexdigest()==new[name], 'Upload mismatch: '+name
backup=pathlib.Path('/root/deploy-backups/nh-offer')/stage.name
backup.mkdir(parents=True)
for name in old: shutil.copy2(base/name,backup/name)
try:
 for name in ['tracking-consent.js','index.html']:
  temp=base/(name+'.deploy');shutil.copyfile(stage/name,temp);os.chmod(temp,0o644);os.replace(temp,base/name)
 for name in old:
  data=subprocess.check_output(['curl','-fsS','--max-time','25','https://nutritionhub101.com/offer/'+name+'?deploy='+stage.name])
  assert hashlib.sha256(data).hexdigest()==new[name], 'LIVE PROBE MISMATCH: '+name
 print('PASS: live offer hashes match; backup '+str(backup))
except Exception:
 for name in old: shutil.copy2(backup/name,base/name)
 print('ROLLED BACK website files');raise
'''.replace('STAGE',repr(stage)).replace('OLD',repr(old)).replace('NEW',repr(new))
compile(script, '<remote-deploy>', 'exec')
subprocess.run(['ssh',host,'python3 -'],input=script,text=True,check=True)
