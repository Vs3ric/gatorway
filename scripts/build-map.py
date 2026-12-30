"""Turn the OSM API bbox download into a locally served vector map (ODbL)."""
import json,sys,xml.etree.ElementTree as ET
r=ET.parse(sys.argv[1]).getroot()
tags=lambda el:{t.attrib['k']:t.attrib['v'] for t in el.findall('tag')}
nodes={n.attrib['id']:[round(float(n.attrib['lon']),7),round(float(n.attrib['lat']),7)] for n in r.findall('node')}
ways={w.attrib['id']:w for w in r.findall('way')}
rels={v.attrib['id']:v for v in r.findall('relation')}
def coords(w): return [nodes[n.attrib['ref']] for n in w.findall('nd') if n.attrib['ref'] in nodes]
bbox=(-122.485,37.719,-122.474,37.729)
def inside(p): return bbox[0]<=p[0]<=bbox[2] and bbox[1]<=p[1]<=bbox[3]
def feat(geometry,kind,t,id): return {'type':'Feature','geometry':geometry,'properties':{'kind':kind,'name':t.get('name',''),'subtype':t.get('highway',t.get('amenity','')),'osm':id}}
def poly(p): return {'type':'Polygon','coordinates':[p if p[0]==p[-1] else p+[p[0]]]}
def line(p): return {'type':'LineString','coordinates':p}
f=[]
for id,w in ways.items():
 t=tags(w); c=coords(w)
 if len(c)<2 or not any(inside(p) for p in c): continue
 closed=len(c)>3 and c[0]==c[-1]
 if t.get('building') and closed and t.get('amenity')!='university': kind='building';g=poly(c)
 elif t.get('highway') in ('primary','secondary','tertiary','residential','unclassified','service','living_street','footway','path','pedestrian','cycleway','steps','track','primary_link','secondary_link','tertiary_link'):
  kind='path' if t['highway'] in ('footway','path','pedestrian','cycleway','steps','track') else 'road';g=line(c)
 elif closed and (t.get('natural')=='water' or t.get('water')):kind='water';g=poly(c)
 elif closed and (t.get('landuse') in ('grass','forest','recreation_ground','meadow','village_green') or t.get('leisure') in ('park','garden','pitch','playground','nature_reserve') or t.get('natural') in ('wood','scrub')):kind='green';g=poly(c)
 else: continue
 f.append(feat(g,kind,t,'way/'+id))
# For building multipolygons, named outer closed ways are usable footprints.
for id,rel in rels.items():
 t=tags(rel)
 if not t.get('building'):continue
 for m in rel.findall('member'):
  if m.attrib.get('type')!='way' or m.attrib.get('role') not in ('outer',''):continue
  w=ways.get(m.attrib['ref']);c=coords(w) if w is not None else []
  if len(c)>3 and c[0]==c[-1] and any(inside(p) for p in c):f.append(feat(poly(c),'building',t,'relation/'+id))
for n in r.findall('node'):
 t=tags(n);p=nodes[n.attrib['id']]
 if t.get('name') and inside(p) and t.get('amenity') in ('restaurant','cafe','fast_food','food_court','library','pharmacy','bank','bus_station'):
  kind='poi-food' if t.get('amenity') in ('restaurant','cafe','fast_food','food_court') else 'poi'
  f.append(feat({'type':'Point','coordinates':p},kind,t,'node/'+n.attrib['id']))
matches={'MWC':('way','634526276'),'MON':('way','338711148'),'VIL':('relation','4793463'),'SSB':('way','338711171'),'HUM':('relation','4793454'),'BH':('way','338711133'),'FA':('relation','4793452'),'CCSC':('relation','4793449'),'LIB':('way','338711158'),'GYM':('relation','4793453'),'SEIC':('way','1308023118'),'TH':('way','338711179'),'SCI':('way','338711167'),'HH':('way','338711156'),'HSS':('way','338711154'),'BUS':('way','338711134'),'ADM':('way','338711131'),'CA':('way','338711147'),'PARK':('way','338711164'),'TEMP':('way','338711177')}
def center(kind,id):
 if kind=='way':p=coords(ways[id])
 else:p=[v for m in rels[id].findall('member') if m.attrib.get('type')=='way' and m.attrib.get('role') in ('outer','') and m.attrib['ref'] in ways for v in coords(ways[m.attrib['ref']])]
 if not p:raise ValueError(id)
 return [round(sum(x[1] for x in p)/len(p),7),round(sum(x[0] for x in p)/len(p),7)]
pins={k:{'latlng':center(*v),'osm':'/'.join(v)} for k,v in matches.items()}
# Approximate TEMP anchor is T-R, not the entire complex; distinguish in UI.
data={'source':'OpenStreetMap contributors','license':'ODbL 1.0 https://opendatacommons.org/licenses/odbl/1-0/','checked':'2026-12-30','bbox':bbox,'pins':pins,'features':f}
with open(sys.argv[2],'w') as out:json.dump(data,out,separators=(',',':'),ensure_ascii=False)
print('Actual geographic map:',len(f),'features,',len(pins),'documented pins')
