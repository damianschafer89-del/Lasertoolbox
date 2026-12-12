import json, gettext, base64, argparse, inspect
import boxes.generators
from boxes import Boxes
tr=gettext.translation('boxes.py','/engine/locale',languages=['de'],fallback=True)
classes={c.__name__:c for c in boxes.generators.getAllBoxGenerators().values()}
def catalog():
 return json.dumps([dict(name=n,group=str(c.ui_group),description=tr.gettext(inspect.cleandoc(c.__doc__ or ''))) for n,c in sorted(classes.items())])
def fields(name,lang="de"):
 t=translations(lang)
 b=classes[name](); result=[]
 for g in b.argparser._action_groups:
  for a in g._group_actions:
   if not a.option_strings or a.dest in ('help','output','format'): continue
   d=a.default
   if not isinstance(d,(str,int,float,bool,type(None))): d=str(d)
   result.append(dict(key=a.dest,flag=a.option_strings[0],default=d,choices=[str(x) for x in a.choices] if a.choices is not None else None,label=(DE_FIELDS.get(a.dest,t.gettext(a.dest)) if lang=='de' else t.gettext(a.dest)),help=t.gettext(a.help or ''),group=t.gettext(g.title),type=getattr(a.type,"__name__",""),boolean=isinstance(d,bool)))
 return json.dumps(result)
def generate(name,values,fmt):
 b=classes[name](); b.translations=tr
 params=json.loads(values)
 fit=float(params.pop('--cv-fit',0))
 args=[k+'='+str(v) for k,v in params.items()]+['--format='+fmt]
 b.parseArgs(args)
 import math
 if not math.isfinite(fit) or fit<0 or fit>=b.thickness/2: raise ValueError("Ungültiges Passungsübermass")
 b.cv_fit=fit
 if fit:
  settings=b.edgesettings.setdefault("FingerJoint", {})
  settings["play"]=float(settings.get("play",0))-fit/b.thickness
  if min(float(settings.get("finger",2)),float(settings.get("width",1)))*b.thickness + settings["play"]*b.thickness <= 2*b.burn: raise ValueError("Fingeröffnung zu klein")
 if getattr(b,'layout',None)=='__GENERATE__' and hasattr(b,'generate_layout'): b.layout=b.generate_layout()
 b.metadata['reproducible']=True
 b.open(); b.render(); data=b.close().getvalue()
 return base64.b64encode(data).decode()

# CUTVION V19: same finger edges as ABox, separate 100 mm test strips.
from boxes import edges, Color
class CVCorner19(Boxes):
 def __init__(self):
  super().__init__()
  self.addSettingsArgs(edges.FingerJointSettings)
 def render(self):
  for edge in ('f','F','h'):
   def mark():
    self.text(f'FIT {self.cv_fit:.3f} MM', 50, 13, align='middle center', fontsize=3, color=Color.ETCHING)
   self.rectangularWall(100,25,[edge,'e','e','e'],callback=[mark],move='up')
classes['CVCorner19']=CVCorner19
# Internal calibration model must not appear in the public catalog.
def translations(lang):
 return gettext.translation('boxes.py','/engine/locale',languages=[lang],fallback=True)
langs=('de','fr','en')
DE_NAMES={'Lamp':'Lampe', 'ABox': 'Einfache Box', 'WallHopper': 'Wandbefestigte Entnahmebox', 'WallStackableBin': 'Stapelbare Wandbox', 'SlantedTray': 'Schräges Ablagefach', 'OttoLegs': 'Otto-Roboterbeine', 'Rotary': 'Drehvorrichtung', 'RoundedTrapezoidBox': 'Abgerundete Trapezbox', 'Rack19Box': '19-Zoll-Rackgehäuse', 'DoubleFlexDoorBox': 'Box mit zwei flexiblen Türen', 'Keypad': 'Tastenfeld', 'WallDrillBox': 'Wand-Bohrerbox', 'Matrix': 'LED-Matrixgehäuse', 'Dispenser': 'Spender für flache Gegenstände', 'WallPinRow': 'Wand-Stiftleiste', 'TriangularWall': 'Dreieckige Wand', 'SlidingLidBox': 'Schiebedeckelbox', 'Desksign': 'Tischschild', 'HobbyCase': 'Hobby-Sortierkoffer', 'Keyboard': 'Tastatur', 'FlexTest2': 'Flex-Test 2D', 'WallXXX': 'Wand-Testgenerator', 'RobotArm': 'Roboterarm', 'SideDoorHousing': 'Gehäuse mit Seitentüren', 'WallPlaneHolder': 'Wandhalter für Hobel', 'BreadBox': 'Brotkasten', 'AgricolaInsert': 'Agricola-Spieleinsatz', 'LaptopStand': 'Laptopständer', 'EuroRackSkiff': 'Eurorack-Gehäuse', 'PenHolderBox': 'Stiftebox', 'PhotoFrame': 'Bilderrahmen', 'SlidingDrawer': 'Schubladenbox', 'NemaPattern': 'NEMA-Motorlochbild', 'FilamentSpool': 'Filamentspule', 'CarbonFilter': 'Aktivkohlefilter', 'RegularStarBox': 'Sternbox', 'FrameLoom': 'Webrahmen', 'WallRack': 'Wandregal', 'BeeQueenTransportBox': 'Transportbox für Bienenköniginnen', 'WallConsole': 'Wandkonsole', 'DrillStand': 'Bohrerständer', 'GridfinityBase': 'Gridfinity-Grundplatte', 'BottleTag': 'Flaschenanhänger', 'WallHook': 'Wandhaken', 'FrontPanel': 'Frontplatte', 'SmallPartsTray2': 'Kleinteileablage mit Schräge', 'CoffeeCapsuleHolder': 'Kaffeekapselhalter', 'HolePattern': 'Lochmuster', 'RackBox': 'Rackgehäuse', 'ZBeam': 'Z- oder U-Profil', 'SkadisStand': 'Skadis-Standfüsse', 'GridfinityDrillBox': 'Gridfinity-Bohrerbox', 'FillTest': 'Lochfüllungstest', 'JigsawPuzzle': 'Puzzle', 'BOX': 'Box-Testgenerator', 'CoinDisplay': 'Münzvitrine', 'GridfinityTrayLayout': 'Gridfinity-Facheinteilung', 'FlexBox3': 'Flexbox 3', 'SpicesRack': 'Gewürzregal', 'OttoBody': 'Otto-Roboterkörper', 'Ramp': 'Rampe', 'PhoneHolder': 'Handyhalter', 'BookHolder': 'Buchständer', 'DinRailBox': 'Hutschienenbox', 'CoinBankSafe': 'Spardosen-Tresor', 'Rack10Box': '10-Zoll-Rackgehäuse', 'SevenSegmentPattern': 'Sieben-Segment-Lochmuster', 'WallSlottedHolder': 'Wand-Schlitzhalter', 'Tetris': 'Tetris-Formen', 'FanHole': 'Lüfterlochbild', 'Sphere': 'Kugelähnlicher Körper', 'WallPliersHolder': 'Wand-Zangenhalter', 'BirdHouse': 'Vogelhaus', 'NightLightBox': 'Nachtlichtbox', 'FlexBook': 'Buchförmige Flexbox', 'BasedBox': 'Geschlossene Box mit Sockel', 'SevenSegmentClock': 'Sieben-Segment-Uhr', 'Stachel': 'Bassblockflöten-Stachel', 'FlexBox4': 'Flexbox mit linken Rundungen', 'FlexBox2': 'Flexbox mit oberen Rundungen', 'BayonetBox': 'Rundbox mit Bajonettverschluss', 'Edges': 'Kantenübersicht', 'BottleStack': 'Flaschenstapelhalter', 'DiceBox': 'Würfelbox', 'Linkage': 'Gelenkmechanismus', 'WallEdges': 'Wandkantenübersicht', 'Console2': 'Konsole mit Wartungsklappen', 'DrillGauge': 'Bohrerlehre', 'HalfBox': 'Halbbox', 'SmallPartsTray': 'Kleinteileablage', 'Rack19HalfWidth': 'Halbes 19-Zoll-Rackgehäuse', 'Clock': 'Zeigeruhr', 'StackableBin': 'Stapelbare Entnahmebox', 'Kamishibai': 'Japanisches Bildtheater', 'BurnTest': 'Burn-Kalibrierung', 'PaperBox': 'Papierschachtel', 'Coffin': 'Sargbox', 'FlexTest': 'Flex-Kalibrierung', 'DiceTower': 'Würfelturm', 'CompartmentBox': 'Fächerbox mit Schiebedeckel', 'JointPanel': 'Verbindungsplatte', 'OttoSoles': 'Otto-Robotersohlen', 'PizzaShovel': 'Pizzaschaufel', 'CanStorage': 'Dosenaufbewahrung', 'FlexBox5': 'Flexbox mit Rundungen', 'TrayLayoutFile': 'Facheinteilungsdatei', 'BeeQueenCage': 'Bienenköniginnenkäfig', 'SBCMicroRack': 'Mini-Computer-Rack', 'KeyHolder': 'Schlüsselhalter', 'Console': 'Schrägkonsole', 'Spool': 'Spule', 'Shoe': 'Schuhförmige Box', 'WallCaliper': 'Wandhalter für Messschieber', 'BrickSorter': 'Steinesortiersieb', 'LaserHoldfast': 'Laser-Wabentischhalter', 'RoundedRegularBox': 'Abgerundete Vieleckbox', 'WallRollHolder': 'Wand-Rollenhalter', 'Shadowbox': 'Schaukasten', 'SideHingeBox': 'Box mit Seitenscharnier', 'TriangleLamp': 'Dreieckige LED-Lampe', 'StevensonScreenBox': 'Wetterhütte', 'UBox': 'U-Box mit Deckeloptionen', 'CardHolder': 'Kartenhalter', 'DividerTray': 'Ablage mit Trennwänden', 'Crate': 'Transportkiste', 'WallChiselHolder': 'Wand-Meisselhalter', 'RollHolder': 'Rollenhalter', 'EngravingFrame': 'Gravurrahmen', 'Platonic': 'Platonische Körper', 'WallStairs': 'Wand-Stufenhalter', 'Atreus21': 'Atreus21-Tastatur', 'WallWrenchHolder': 'Wand-Schraubenschlüsselhalter', 'WallTypeTray': 'Wand-Sortierbox', 'PirateChest': 'Piratentruhe', 'SkadisBoard': 'Skadis-Lochplatte', 'AirPurifier': 'Luftreinigergehäuse'}
DE_GROUPS={'Box':'Boxen','FlexBox':'Flexboxen','Tray':'Ablagen und Schubladeneinsätze','Shelf':'Regale','WallMounted':'Wandmontage','Holes':'Lochmuster','Part':'Teile und Muster','Misc':'Diverses','Unstable':'Experimentell'}
DE_FIELDS={'thickness':'Materialstärke','burn':'Burn','spacing':'Abstand','debug':'Debug-Modus','labels':'Beschriftungen','tabs':'Haltestege','qr_code':'QR-Code','inner_corners':'Innenecken','output':'Ausgabe','format':'Format','x':'Breite','y':'Tiefe','h':'Höhe','sx':'Fachbreiten','sy':'Fachtiefen','outside':'Aussenmasse','bottom_edge':'Unterkante','top_edge':'Oberkante','hopper_depth':'Vorratstiefe','dispenser_depth':'Entnahmetiefe','dispenser_height':'Entnahmehöhe','slope_ratio':'Neigungsverhältnis','reference':'Referenzmass'}
def catalog():
 result=[]
 ts={lang:translations(lang) for lang in langs}
 for n,c in sorted(classes.items()):
  if n=='CVCorner19': continue
  doc=c.__doc__ or ''
  group=str(c.ui_group)
  title=boxes.generators.ui_groups_by_name.get(group)
  title=title.title if title else group
  labels={}
  for lang in langs:
   t=ts[lang]; desc=t.gettext(doc)
   if desc==doc: desc=t.gettext(inspect.cleandoc(doc))
   name=t.gettext(n); category=t.gettext(title)
   if lang=='de':
    if name==n: name=DE_NAMES.get(n,n)
    if category==title: category=DE_GROUPS.get(group,title)
    if inspect.cleandoc(desc)==inspect.cleandoc(doc): desc=name if not doc else name+' — '+inspect.cleandoc(doc)
   labels[lang]=dict(name=name,description=inspect.cleandoc(desc),group=category)
  result.append(dict(name=n,group=group,description=labels['en']['description'],labels=labels))
 return json.dumps(result)
