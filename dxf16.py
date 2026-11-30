import io,json,math
import ezdxf
from ezdxf import transform
from ezdxf.math import Matrix44
from ezdxf.path import make_path
from ezdxf.addons import Importer
from ezdxf.colors import aci2rgb
ALLOWED={'LINE','CIRCLE','ARC','ELLIPSE','SPLINE','LWPOLYLINE','POLYLINE'}
UNITS={1:25.4,2:304.8,4:1,5:10,6:1000,9:.0254,13:.001}
def read16(s): return ezdxf.read(io.StringIO(s))
def expand16(entities,depth=0):
 if depth>24: raise ValueError('Nested or cyclic BLOCK')
 for e in entities:
  if e.dxftype()=='INSERT':
   def skipped(ent,reason): raise ValueError('BLOCK: '+reason)
   for ins in (e.multi_insert() if e.mcount>1 else [e]):
    yield from expand16(ins.virtual_entities(skipped_entity_callback=skipped),depth+1)
  elif e.dxftype() in ALLOWED: yield e
  else: raise ValueError('Unsupported DXF entity: '+e.dxftype())
def import16(text,unit):
 doc=read16(text); scale=unit or UNITS.get(doc.units)
 if not scale: raise ValueError('DXF: select a unit explicitly')
 out=ezdxf.new('R2013'); imp=Importer(doc,out); paths=[]
 for e in expand16(doc.modelspace()):
  if e.dxftype()=='POLYLINE' and not (e.is_2d_polyline or e.is_3d_polyline): raise ValueError('Mesh not supported')
  if e.dxf.is_supported('thickness') and abs(e.dxf.get('thickness',0))>1e-8: raise ValueError('3D thickness not supported')
  p=make_path(e); pts=list(p.flattening(.005/scale,segments=8))
  if not pts or any(abs(v.z)>1e-7 or not all(math.isfinite(a) for a in v) for v in pts): raise ValueError('Non-planar or invalid DXF')
  if len(pts)>200000: raise ValueError('DXF contour too complex')
  col=e.dxf.get('color',256); layer=doc.layers.get(e.dxf.layer) if e.dxf.layer in doc.layers else None
  rgb=e.rgb or (layer.rgb if layer and col==256 else None)
  if rgb is None:
   c=abs(layer.color) if layer and col==256 else col
   rgb=aci2rgb(c) if 0<c<256 and c!=7 else (0,0,0)
  d='M '+' L '.join(f'{v.x*scale:.9f} {-v.y*scale:.9f}' for v in pts)
  if p.is_closed: d+=' Z'
  paths.append(dict(d=d,color='#%02x%02x%02x'%tuple(rgb)))
  if col!=7: e.rgb=tuple(rgb)
  imp.import_entity(e)
 imp.finalize()
 if not paths: raise ValueError('Empty DXF')
 out.units=4; buf=io.StringIO();out.write(buf)
 return json.dumps(dict(paths=paths,source=buf.getvalue(),scale=scale))
def export16(payload):
 data=json.loads(payload);out=ezdxf.new('R2013');out.units=4
 for part in data:
  doc=read16(part['source']); entities=list(doc.modelspace());s=part['scale'];x,y=part['x'],part['y'];angle=part['angle'];h=part['height']
  mat=Matrix44.scale(s,s,s) @ Matrix44.z_rotate(-angle) @ Matrix44.translate(x,h-y,0)
  log=transform.inplace(entities,mat)
  if len(log): raise ValueError('DXF transform: '+str(list(log)))
  imp=Importer(doc,out);imp.import_entities(entities);imp.finalize()
 buf=io.StringIO();out.write(buf);return buf.getvalue()
