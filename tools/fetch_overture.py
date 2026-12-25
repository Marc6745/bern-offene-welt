"""Lädt Overture-Maps-Daten (OpenStreetMap u.a.) aller Regionen als Parquet.  fetch_overture.py <out> <theme/type> ..."""
import sys,os,json,pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq,pyarrow.fs as fs
from concurrent.futures import ThreadPoolExecutor
REL='2026-12-16.0'
R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'regions.json')))
out=sys.argv[1]
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY') or None,tls_ca_file_path='/root/.ccr/ca-bundle.crt')
def one(a):
    d,n,ty=a; w,s,e,no=R[n]['bbox']; f=f'{out}/{n}_{ty}.parquet'
    if os.path.exists(f): return
    b=lambda k:pc.field('bbox',k)
    t=d.to_table(filter=(b('xmin')<e)&(b('xmax')>w)&(b('ymin')<no)&(b('ymax')>s))
    pq.write_table(t,f); print(n,ty,t.num_rows,flush=True)
for tt in sys.argv[2:]:
    th,ty=tt.split('/')
    d=ds.dataset(f'overturemaps-us-west-2/release/{REL}/theme={th}/type={ty}/',filesystem=s3,format='parquet')
    with ThreadPoolExecutor(5) as ex: list(ex.map(one,[(d,n,ty) for n in R]))
