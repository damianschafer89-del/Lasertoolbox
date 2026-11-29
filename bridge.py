import json, gettext, base64, argparse, inspect
import boxes.generators
from boxes import Boxes
tr=gettext.translation('boxes.py','/engine/locale',languages=['de'],fallback=True)
classes={c.__name__:c for c in boxes.generators.getAllBoxGenerators().values()}
def catalog():
 return json.dumps([dict(name=n,group=str(c.ui_group),description=tr.gettext(inspect.cleandoc(c.__doc__ or ''))) for n,c in sorted(classes.items())])
def fields(name):
 b=classes[name](); result=[]
 for g in b.argparser._action_groups:
  for a in g._group_actions:
   if not a.option_strings or a.dest in ('help','output','format'): continue
   d=a.default
   if not isinstance(d,(str,int,float,bool,type(None))): d=str(d)
   result.append(dict(key=a.dest,flag=a.option_strings[0],default=d,choices=[str(x) for x in a.choices] if a.choices is not None else None,help=tr.gettext(a.help or ''),group=tr.gettext(g.title),boolean=isinstance(d,bool)))
 return json.dumps(result)
def generate(name,values,fmt):
 b=classes[name](); b.translations=tr
 args=[k+'='+str(v) for k,v in json.loads(values).items()]+['--format='+fmt]
 b.parseArgs(args)
 if getattr(b,'layout',None)=='__GENERATE__' and hasattr(b,'generate_layout'): b.layout=b.generate_layout()
 b.metadata['reproducible']=True
 b.open(); b.render(); data=b.close().getvalue()
 return base64.b64encode(data).decode()
