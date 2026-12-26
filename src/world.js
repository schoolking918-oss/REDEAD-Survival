import * as THREE from 'three';
export function createWorld(scene){
 scene.add(new THREE.HemisphereLight(0xdceeff,0x665c4c,1.8));
 const sun=new THREE.DirectionalLight(0xffedce,2.2);sun.position.set(35,65,25);scene.add(sun);
 const mats=new Map(), geo=new THREE.BoxGeometry(1,1,1);
 function mat(c){if(!mats.has(c))mats.set(c,new THREE.MeshStandardMaterial({color:c,roughness:.85}));return mats.get(c);}
 function box(w,h,d,x,y,z,c,parent=scene){const m=new THREE.Mesh(geo,mat(c));m.scale.set(w,h,d);m.position.set(x,y,z);parent.add(m);return m;}
 const asphalt=0x333940,concrete=0x858780,brick=0x897b6d,glass=0x344e5d,metal=0x30343b;
 box(220,.2,240,0,-.16,0,0x69746c);
 box(12,.04,210,0,0,0,asphalt);
 for(let z=-100;z<100;z+=7)box(.15,.015,3,0,.03,z,0xd9c89b);
 for(let z=-90;z<=90;z+=30){
  box(180,.03,9,0,.01,z,asphalt);
  for(const side of [-1,1]){
   box(3,.16,23,side*7.5,.05,z+14,concrete);
   for(let row=0;row<3;row++){
    const x=side*(17+row*25),bz=z+14,h=5+((z+120+row*3)%5);
    box(15,h,18,x,h/2,bz,row%2?0x75838c:brick);
    box(16,.35,19,x,h+.15,bz,metal);
    box(.12,2.3,1.6,x-side*7.55,1.15,bz,metal);
    for(let k=-1;k<=1;k++)for(let floor=0;floor<2;floor++)
     box(.13,1.1,1.8,x-side*7.56,2.8+floor*1.8,bz+k*4,glass);
   }
  }
 }
 // Stylized game NPCs, with articulated limbs and distinct clothing.
 function npc(x,z,shirt,skin,heading=0){
  const g=new THREE.Group();scene.add(g);g.position.set(x,0,z);g.rotation.y=heading;
  box(.48,.62,.28,0,1.15,0,shirt,g);box(.34,.36,.32,0,1.64,0,skin,g);
  box(.36,.1,.34,0,1.84,0,0x39302a,g);
  for(const s of [-1,1]){box(.19,.65,.22,s*.13,.48,0,0x343b46,g);box(.21,.12,.36,s*.13,.08,-.05,metal,g);box(.16,.5,.22,s*.34,1.12,0,shirt,g);box(.14,.18,.18,s*.34,.8,0,skin,g);}
 }
 npc(-4,-10,0x566c58,0xc58d70,.4);npc(4,-27,0x7d5548,0x9b684e,2);npc(-5,-53,0x4e6079,0xd3a27c,1);
 // Decorative, nonfunctional stylized weapon pickup props.
 function pickup(x,z,type){
  const g=new THREE.Group();scene.add(g);g.position.set(x,.9,z);g.rotation.y=.5;
  box(.9,.12,.14,0,0,0,metal,g);box(.15,.25,.13,-.25,-.14,0,0x594638,g);
  box(.35,.08,.11,.48,0,0,0x22272d,g);
  if(type===1)box(.25,.16,.14,-.45,-.03,0,0x6b5038,g);
  if(type===2)box(.2,.22,.12,0,-.15,0,0x44494d,g);
  box(1.3,.12,.65,x,.06,z,0x62635d);
 }
 pickup(-3,3,0);pickup(3,-13,1);pickup(-3,-35,2);
}
