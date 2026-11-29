#!/usr/bin/env python3
"""Read-only OCI image-layout inspector for directories and tar archives."""
import argparse,hashlib,io,json,tarfile,sys
from pathlib import Path

def inspect(source):
    if Path(source).is_dir():
        def read(name): return (Path(source)/name).read_bytes()
        def exists(name): return (Path(source)/name).is_file()
    else:
        tar=tarfile.open(source,'r:*')
        members={m.name:m for m in tar.getmembers() if m.isfile()}
        def read(name):
            m=members[name]; f=tar.extractfile(m)
            if f is None: raise ValueError('unreadable archive member '+name)
            return f.read()
        def exists(name): return name in members
    if not exists('oci-layout') or not exists('index.json'): raise ValueError('not an OCI image layout')
    index=json.loads(read('index.json')); report={'manifests':[],'errors':[]}
    for desc in index.get('manifests',[]):
        digest=desc.get('digest',''); algo,_,value=digest.partition(':'); blob=f'blobs/{algo}/{value}'
        if not algo or not value or not exists(blob): report['errors'].append('missing descriptor '+digest); continue
        raw=read(blob); actual=hashlib.new(algo,raw).hexdigest()
        if actual!=value: report['errors'].append('digest mismatch '+digest)
        manifest=json.loads(raw); item={'digest':digest,'mediaType':desc.get('mediaType',''),'size':len(raw),'layers':[]}
        config=manifest.get('config',{}); item['config_digest']=config.get('digest','')
        for layer in manifest.get('layers',[]):
            d=layer.get('digest',''); a,_,v=d.partition(':'); name=f'blobs/{a}/{v}'
            ok=exists(name)
            if ok:
                b=read(name); ok=hashlib.new(a,b).hexdigest()==v and len(b)==layer.get('size',len(b))
            if not ok: report['errors'].append('invalid layer '+d)
            item['layers'].append({'digest':d,'size':layer.get('size',0),'verified':ok})
        report['manifests'].append(item)
    if not Path(source).is_dir(): tar.close()
    report['valid']=not report['errors']; return report

def main(argv=None):
    p=argparse.ArgumentParser(description='Inspect OCI layouts without extracting image layers.')
    p.add_argument('source'); a=p.parse_args(argv)
    try: result=inspect(a.source)
    except (OSError,ValueError,KeyError,json.JSONDecodeError,tarfile.TarError) as e: print(f'error: {e}',file=sys.stderr); return 2
    print(json.dumps(result,indent=2)); return 0 if result['valid'] else 1
if __name__=='__main__': raise SystemExit(main())
