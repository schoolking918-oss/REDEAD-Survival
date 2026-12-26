import * as THREE from 'three';
export function createWorld(scene){
 scene.add(new THREE.HemisphereLight(0xdceeff,0x665c4c,1.8));
 const sun=new THREE.DirectionalLight(0xffedce,2.2);sun.position.set(15,30,12);scene.add(sun);
 function box(w,h,d,x,y,z,color){
  const mesh=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),new THREE.MeshStandardMaterial({color,roughness:0.85}));
  mesh.position.set(x,y,z);scene.add(mesh);return mesh;
 }
 box(70,0.2,80,0,-0.15,0,0x69746c);
 box(8,0.03,70,0,0,0,0x333940);
 for(let z=-30;z<30;z+=5)box(0.12,0.01,2,0,0.025,z,0xd9c89b);
 for(let z=-25;z<=15;z+=10){
  box(7,5,7,-9,2.5,z,0x897b6d);
  box(7,7,7,9,3.5,z,0x75838c);
 }
}