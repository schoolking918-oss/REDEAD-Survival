import bpy, math, os
from mathutils import Vector
os.makedirs('character-models', exist_ok=True)
def material(name, rgb):
 m=bpy.data.materials.new(name); m.diffuse_color=(*rgb,1); return m
skin=material('Skin',(.52,.31,.21))
cloth=material('Weathered jacket',(.12,.20,.16))
pants=material('Denim',(.08,.12,.17))
dark=material('Boots and straps',(.055,.06,.065))
hair=material('Hair',(.10,.065,.045))
pack=material('Canvas pack',(.26,.22,.14))
pale=material('Infected skin',(.36,.42,.31))
rust=material('Worn fabric',(.24,.16,.13))
def shape(name,loc,scale,mat,round=False):
 if round: bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,location=loc)
 else: bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=bpy.context.object; o.name=name
 o.scale=scale; o.data.materials.append(mat)
 if not round:
  bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
  mod=o.modifiers.new('Soft edges','BEVEL'); mod.width=.035; mod.segments=2
  bpy.ops.object.modifier_apply(modifier=mod.name)
 else:
  for p in o.data.polygons:p.use_smooth=True
 return o
def export(name):
 bpy.ops.export_scene.gltf(filepath=os.path.abspath('character-models/'+name+'.glb'),export_format='GLB')
for name,infected in [('survivor',False),('infected',True),('scavenger',False)]:
 bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
 s=pale if infected else skin
 c=rust if infected else cloth
 shape('Torso',(0,0,1.22),(.49,.28,.58),c)
 shape('Pelvis',(0,0,.89),(.43,.27,.22),pants)
 shape('Head',(0,-.015,1.68),(.17,.16,.21),s,True)
 shape('Hair',(0,.015,1.83),(.18,.17,.09),hair,True)
 shape('Neck',(0,0,1.48),(.14,.14,.16),s)
 for side in [-1,1]:
  shape('Leg',(side*.13,0,.55),(.18,.23,.56),pants)
  shape('Boot',(side*.13,-.07,.13),(.20,.38,.19),dark)
  shape('Sleeve',(side*.32,0,1.27),(.17,.24,.43),c)
  shape('Forearm',(side*.33,-.015,.99),(.14,.18,.25),s)
  shape('Hand',(side*.33,-.02,.84),(.085,.09,.12),s,True)
  shape('Eye',(side*.065,-.16,1.71),(.025,.015,.018),dark,True)
 if not infected:
  shape('Backpack',(0,.22,1.21),(.39,.20,.43),pack)
  for side in [-1,1]:shape('Strap',(side*.15,-.15,1.29),(.055,.035,.4),pack)
 else:
  shape('Torn sleeve',(.33,-.02,1.13),(.19,.22,.13),rust)
 export(name)
