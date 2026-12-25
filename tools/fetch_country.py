"""Ganze Schweiz: alle Gebäude als orientierte Rechtecke, Hauptstrassen, Landesgrenze (Overture/OSM)."""
import sys,os,json,numpy as np,shapely,pyarrow.dataset as ds,pyarrow.compute as pc,pyarrow.parquet as pq,pyarrow.fs as fs
from pyproj import Transformer
REL='2026-12-16.0'; RAW='/home/user/bern-raw/'
s3=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY') or None,tls_ca_file_path='/root/.ccr/ca-bundle.crt')
D=lambda th,ty:ds.dataset(f'overturemaps-us-west-2/release/{REL}/theme={th}/type={ty}/',filesystem=s3,format='parquet')
b=lambda k:pc.field('bbox',k)
F=(b('xmin')<10.52)&(b('xmax')>5.94)&(b('ymin')<47.82)&(b('ymax')>45.81)
tr=Transformer.from_crs(4326,2056,always_xy=True)
proj=lambda g:shapely.transform(g,lambda c:np.stack(tr.transform(c[:,0],c[:,1]),1))
m=sys.argv[1]
if m=='border':
    t=D('divisions','division_area').to_table(columns=['geometry','subtype','country','names'],filter=F&(pc.field('country')=='CH')&(pc.field('subtype')=='country')); pq.write_table(t,RAW+'ch_border.parquet'); print(t.num_rows)
if m=='roads':
    t=D('transportation','segment').to_table(columns=['geometry','class','subclass','subtype','road_flags','level_rules','names'],filter=F&pc.field('class').isin(['motorway','trunk','primary','secondary','tertiary','standard_gauge'])); pq.write_table(t,RAW+'ch_roads.parquet'); print(t.num_rows)
if m=='buildings':
    out=[];n=0
    for k,bt in enumerate(D('buildings','building').to_batches(columns=['geometry','height','num_floors'],filter=F,batch_readahead=8,fragment_readahead=4)):
        if not bt.num_rows: continue
        g=proj(shapely.from_wkb(bt['geometry'].to_numpy(zero_copy_only=False)))
        ob=shapely.oriented_envelope(g); ar=shapely.area(g); ok=(ar>20)&(shapely.get_type_id(ob)==3)
        c=shapely.get_coordinates(ob[ok]).reshape(-1,5,2); e1=c[:,1]-c[:,0]; e2=c[:,2]-c[:,1]; l1=np.hypot(*e1.T); l2=np.hypot(*e2.T)
        sw=l2>l1; L=np.where(sw,l2,l1); W=np.where(sw,l1,l2); e=np.where(sw[:,None],e2,e1); an=np.arctan2(e[:,1],e[:,0])%np.pi
        cx=c[:,:4].mean(1); f=ar[ok]/(L*W+.01)
        h=bt['height'].to_numpy(zero_copy_only=False).astype(float)[ok]; fl=bt['num_floors'].to_numpy(zero_copy_only=False).astype(float)[ok]
        out.append(np.stack([cx[:,0],cx[:,1],L,W,an,f,np.nan_to_num(h),np.nan_to_num(fl)],1).astype(np.float64)); n+=len(L)
        if k%200==0: print(k,n,flush=True)
    np.save(RAW+'ch_buildings.npy',np.concatenate(out)); print('done',n)

if m=='water':
    t=D('base','water').to_table(columns=['geometry','subtype','class','names'],filter=F&pc.field('subtype').isin(['lake','river','reservoir','water','canal'])); g=shapely.from_wkb(t['geometry'].to_numpy(zero_copy_only=False)); k=(shapely.get_type_id(g)>=3); t=t.filter(k); pq.write_table(t,RAW+'ch_water.parquet'); print(t.num_rows)
if m=='air':
    t=D('base','infrastructure').to_table(columns=['geometry','subtype','class','names','source_tags'],filter=F&(pc.field('subtype')=='airport')); pq.write_table(t,RAW+'ch_air.parquet'); print(t.num_rows)
if m=='parts':
    F2=(b('xmin')<7.525)&(b('xmax')>7.385)&(b('ymin')<46.985)&(b('ymax')>46.895)
    t=D('buildings','building_part').to_table(filter=F2); pq.write_table(t,RAW+'bern_part.parquet'); print(t.num_rows)
if m=='places':
    t=D('divisions','division').to_table(columns=['geometry','subtype','class','names','country','population'],filter=F&(pc.field('country')=='CH')&pc.field('subtype').isin(['locality','county','region'])); pq.write_table(t,RAW+'ch_places.parquet'); print(t.num_rows)
