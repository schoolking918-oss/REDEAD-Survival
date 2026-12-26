import * as THREE from 'three';
import './style.css';
import { createWorld } from './world.js';
import { createControls } from './controls.js';
const canvas=document.querySelector('#world');
const renderer=new THREE.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
renderer.setPixelRatio(Math.min(devicePixelRatio,1.5));
renderer.outputColorSpace=THREE.SRGBColorSpace;
const scene=new THREE.Scene();
scene.background=new THREE.Color(0x9db9cc);
scene.fog=new THREE.FogExp2(0x9db9cc,0.012);
const camera=new THREE.PerspectiveCamera(65,1,0.1,150);
createWorld(scene);
const player=new THREE.Vector3(0,1.7,8);
const controls=createControls(canvas);
let yaw=0,pitch=0;
function resize(){renderer.setSize(innerWidth,innerHeight,false);camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();}
addEventListener('resize',resize);resize();
document.querySelector('#reset').onclick=()=>{player.set(0,1.7,8);yaw=0;pitch=0;};
let last=performance.now();
function frame(now){
 const dt=Math.min((now-last)/1000,0.05);last=now;
 const input=controls.update();
 yaw-=input.lookX*0.004;pitch=THREE.MathUtils.clamp(pitch-input.lookY*0.004,-1.2,1.2);
 camera.rotation.order='YXZ';camera.rotation.set(pitch,yaw,0);
 const speed=4*dt;
 player.x+=(-Math.sin(yaw)*-input.y+Math.cos(yaw)*input.x)*speed;
 player.z+=(-Math.cos(yaw)*-input.y-Math.sin(yaw)*input.x)*speed;
 player.x=THREE.MathUtils.clamp(player.x,-100,100);
 player.z=THREE.MathUtils.clamp(player.z,-105,105);
 camera.position.copy(player);renderer.render(scene,camera);requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
requestAnimationFrame(()=>{const screen=document.querySelector('#loading');if(screen)screen.classList.add('loaded');});