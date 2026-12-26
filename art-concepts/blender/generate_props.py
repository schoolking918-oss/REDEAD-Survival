import bpy, math, os
os.makedirs('prop-models',exist_ok=True)
def mat(n,c):
 m=bpy.data.materials.new(n); m.diffuse_color=(*c,1); return m
wood=mat('Weathered wood',(.24,.16,.09))
steel=mat('Dull steel',(.15,.18,.19))
red=mat('Faded red',(.38,.09,.06))
green=mat('Olive paint',(.18,.24,.15))
dark=mat('Rubber',(.045,.05,.055))
def box(n,loc,dim,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=bpy.context.object; o.name=n; o.scale=dim; o.data.materials.append(m)
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 b=o.modifiers.new('Rounded edges','BEVEL'); b.width=.025; b.segments=2
 bpy.ops.object.modifier_apply(modifier=b.name)
 return o
def cylinder(n,loc,r,depth,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=r,depth=depth,location=loc)
 o=bpy.context.object; o.name=n; o.data.materials.append(m)
def clear():
 bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def save(n):
 bpy.ops.export_scene.gltf(filepath=os.path.abspath('prop-models/'+n+'.glb'),export_format='GLB')
clear()
box('Crate body',(0,0,.5),(1,1,1),wood)
for x in [-.43,.43]:
 for y in [-.51,.51]: box('Corner brace',(x,y,.5),(.12,.07,1),steel)
for z in [.1,.9]:
 for y in [-.52,.52]: box('Rim',(0,y,z),(1.05,.08,.13),wood)
save('supply-crate')
clear()
cylinder('Drum',(0,0,.6),.42,1.2,red)
for z in [.1,.4,.85,1.18]: cylinder('Rim',(0,0,z),.44,.05,steel)
cylinder('Cap',(.2,0,1.23),.09,.07,dark)
save('barrel')
clear()
box('Case',(0,0,.3),(.85,.5,.6),green)
box('Lid',(0,0,.59),(.88,.52,.12),steel)
box('Handle',(0,0,.72),(.34,.12,.12),dark)
for x in [-.28,.28]: box('Latch',(x,-.27,.5),(.09,.05,.2),steel)
save('supply-case')
clear()
box('Seat',(0,0,.5),(1.6,.48,.12),wood)
box('Back',(0,.2,.85),(1.6,.1,.5),wood)
for x in [-.6,.6]: box('Leg',(x,0,.24),(.12,.4,.48),steel)
save('bench')
clear()
box('Post',(0,0,1),(.12,.12,2),steel)
box('Sign',(0,0,1.7),(.85,.12,.55),red)
box('Base',(0,0,.07),(.5,.5,.14),steel)
save('street-sign')
clear()
box('Bin',(0,0,.5),(.65,.65,1),green)
box('Lid',(0,0,1),(.72,.72,.12),dark)
for x in [-.25,.25]: box('Rib',(x,-.34,.5),(.05,.04,.8),steel)
save('trash-bin')
