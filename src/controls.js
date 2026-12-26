export function createControls(canvas){
 const stick=document.querySelector('#stick'),knob=document.querySelector('#knob');
 let moveId=null,lookId=null,x=0,y=0,lookX=0,lookY=0,lastX=0,lastY=0;
 const keys=new Set();
 function move(e){const r=stick.getBoundingClientRect();let dx=e.clientX-r.left-r.width/2,dy=e.clientY-r.top-r.height/2;
 const len=Math.hypot(dx,dy),max=38;if(len>max){dx*=max/len;dy*=max/len;}x=dx/max;y=dy/max;knob.style.transform=`translate(${dx}px,${dy}px)`;}
 stick.addEventListener('pointerdown',e=>{if(moveId!==null)return;moveId=e.pointerId;stick.setPointerCapture(e.pointerId);move(e);});
 stick.addEventListener('pointermove',e=>{if(e.pointerId===moveId)move(e);});
 function stop(e){if(e.pointerId===moveId){moveId=null;x=y=0;knob.style.transform='';}}
 stick.addEventListener('pointerup',stop);stick.addEventListener('pointercancel',stop);stick.addEventListener('lostpointercapture',stop);
 canvas.addEventListener('pointerdown',e=>{if(lookId!==null)return;lookId=e.pointerId;lastX=e.clientX;lastY=e.clientY;canvas.setPointerCapture(e.pointerId);});
 canvas.addEventListener('pointermove',e=>{if(e.pointerId===lookId){lookX+=e.clientX-lastX;lookY+=e.clientY-lastY;lastX=e.clientX;lastY=e.clientY;}});
 const end=e=>{if(e.pointerId===lookId)lookId=null;};
 canvas.addEventListener('pointerup',end);canvas.addEventListener('pointercancel',end);canvas.addEventListener('lostpointercapture',end);
 addEventListener('keydown',e=>keys.add(e.code));addEventListener('keyup',e=>keys.delete(e.code));
 addEventListener('blur',()=>{keys.clear();moveId=lookId=null;x=y=lookX=lookY=0;knob.style.transform='';});
 return {update(){let a=x+(keys.has('KeyD')?1:0)-(keys.has('KeyA')?1:0),b=y+(keys.has('KeyS')?1:0)-(keys.has('KeyW')?1:0);const l=Math.hypot(a,b);if(l>1){a/=l;b/=l;}const out={x:a,y:b,lookX,lookY};lookX=lookY=0;return out;}};
}