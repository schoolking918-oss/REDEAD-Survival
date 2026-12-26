// RE:DEAD — standalone visual concepts. Not imported by the game.
// Procedural stylized art studies; not rigged production assets.
import * as THREE from 'three';
const materials=new Map();
function material(c){if(!materials.has(c))materials.set(c,new THREE.MeshStandardMaterial({color:c,roughness:.8}));return materials.get(c);}
function part(g,geometry,c,x,y,z){const m=new THREE.Mesh(geometry,material(c));m.position.set(x,y,z);g.add(m);return m;}
function block(g,c,x,y,z,w,h,d){return part(g,new THREE.BoxGeometry(w,h,d),c,x,y,z);}
function oval(g,c,x,y,z,w,h,d){const m=part(g,new THREE.SphereGeometry(1,12,10),c,x,y,z);m.scale.set(w,h,d);return m;}
export function survivor({jacket=0x596b52,skin=0xc48c70,pants=0x39414a}={}){
 const g=new THREE.Group();g.name='Survivor concept';
 const boot=0x302d29, hair=0x39302b;
 block(g,jacket,0,1.22,0,.48,.58,.27);
 block(g,pants,0,.88,0,.41,.18,.25);
 oval(g,skin,0,1.66,0,.16,.2,.15);
 oval(g,hair,0,1.79,.015,.17,.11,.16);
 block(g,0x34302b,0,1.48,0,.18,.09,.19);
 block(g,0x51473b,0,1.25,.18,.35,.43,.17);
 for(const s of [-1,1]){
  block(g,pants,s*.12,.59,0,.19,.49,.22);
  block(g,pants,s*.12,.28,0,.16,.23,.19);
  block(g,boot,s*.12,.09,-.045,.19,.16,.32);
  block(g,jacket,s*.32,1.26,0,.16,.42,.21);
  block(g,jacket,s*.33,.99,0,.14,.2,.18);
  oval(g,skin,s*.33,.86,0,.08,.12,.08);
  block(g,0x303b36,s*.14,1.26,-.15,.045,.43,.035);
 }
 return g;
}
export function infected(){const g=survivor({jacket:0x655b50,skin:0x849180,pants:0x44484a});g.name='Infected concept';g.rotation.z=.08;return g;}
// Abstract, nonfunctional inventory icon sculpture, not a weapon design.
export function inventoryProp(tint=0x48535c){
 const g=new THREE.Group();g.name='Fictional inventory prop';
 block(g,tint,0,0,0,.55,.16,.13);
 block(g,0x242b30,-.13,-.12,0,.13,.19,.12);
 block(g,0x87949b,.29,.01,0,.13,.08,.09);
 block(g,0x9a6843,-.08,.09,0,.2,.025,.09);
 return g;
}
export const concepts={survivor,infected,inventoryProp};
