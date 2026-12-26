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
 export(name)
for args in [('store',8,6,4,1),('house',7,6,5.5,2),('apartments',10,7,12,4),('hospital',14,9,9,3),('warehouse',13,10,6,1),('city-block',10,8,8,2)]:
 building(*args)
