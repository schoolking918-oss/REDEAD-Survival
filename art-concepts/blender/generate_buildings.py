import bpy, math, os
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
os.makedirs('building-models',exist_ok=True)
def mat(name,c):
 m=bpy.data.materials.new(name); m.diffuse_color=(*c,1); return m
brick=mat('Faded brick',(0.32,0.16,0.11))
roof=mat('Charcoal roof',(0.10,0.12,0.13))
wood=mat('Weathered timber',(0.32,0.23,0.14))
glass=mat('Dark glass',(0.06,0.12,0.14))
trim=mat('Concrete',(0.43,0.42,0.36))
def cube(name,loc,scale,material):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
 return o
def export(name):
 bpy.ops.export_scene.gltf(filepath=os.path.abspath('building-models/'+name+'.glb'),export_format='GLB')
def building(name,w,d,h,floors):
 bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
 cube('Structure',(0,0,h/2),(w,d,h),brick)
 cube('Foundation',(0,0,.12),(w+.3,d+.3,.24),trim)
 cube('Roof',(0,0,h+.12),(w+.35,d+.35,.24),roof)
 for z in range(floors):
  level=(z+.55)*h/floors
  for i in range(max(2,int(w/1.7))):
   x=-w/2+(i+.5)*w/max(2,int(w/1.7))
   cube('Window frame',(x,-d/2-.05,level),(1.05,.12,1.2),trim)
   cube('Window',(x,-d/2-.13,level),(.88,.06,1.02),glass)
   if (i+z)%2==0:
    o=cube('Board',(x,-d/2-.2,level),(.98,.07,.16),wood); o.rotation_euler[1]=.2
 cube('Door',(0,-d/2-.22,1.05),(1,.15,2.1),wood)
 cube('Blank sign',(0,-d/2-.25,h-.4),(min(w-1,3),.12,.45),roof)
 # Exterior details and side elevations
 for side in [-1,1]:
  for z in range(floors):
   level=(z+.55)*h/floors
   for i in range(max(2,int(d/1.8))):
    y=-d/2+(i+.5)*d/max(2,int(d/1.8))
    cube('Side frame',(side*(w/2+.05),y,level),(.12,1.05,1.2),trim)
    cube('Side glass',(side*(w/2+.13),y,level),(.06,.88,1.02),glass)
  cube('Roof parapet',(side*(w/2),0,h+.32),(.18,d,.5),trim)
 for y in [-d/2,d/2]:
  cube('Roof parapet',(0,y,h+.32),(w,.18,.5),trim)
 for i in range(2):
  x=(-.25+i*.5)*w
  cube('Roof ventilation',(x,0,h+.48),(1.1,.85,.65),roof)
  for j in range(4):
   cube('Vent grille',(x-.4+j*.26,-.44,h+.5),(.09,.04,.4),trim)
 cube('Entry awning',(0,-d/2-.55,2.35),(2.1,1.1,.16),roof)
 cube('Entry step',(0,-d/2-.65,.13),(2,1.2,.26),trim)
 for z in range(1,floors):
  cube('Floor ledge',(0,-d/2-.08,z*h/floors),(w,.2,.14),trim)
 if name=='hospital':
  cube('Medical sign horizontal',(0,-d/2-.34,h-.4),(.65,.1,.18),trim)
  cube('Medical sign vertical',(0,-d/2-.35,h-.4),(.18,.1,.65),trim)
 if name=='warehouse':
  cube('Loading door',(w*.27,-d/2-.22,1.35),(2,.15,2.7),roof)
  for i in range(7):
   cube('Roller shutter',(w*.27,-d/2-.32,.25+i*.36),(1.9,.05,.07),trim)
 if name=='house':
  cube('Chimney',(w*.3,d*.2,h+.65),(.65,.65,1.3),brick)
 export(name)
for args in [('store',8,6,4,1),('house',7,6,5.5,2),('apartments',10,7,12,4),('hospital',14,9,9,3),('warehouse',13,10,6,1),('city-block',10,8,8,2)]:
 building(*args)
