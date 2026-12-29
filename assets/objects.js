// Local Three.js modules are copied at build time. The original illustration
// stays in place until a complete WebGL frame has rendered.
const host = document.querySelector('.showroom');
const target = host.querySelector('.stage');
const turn = host.querySelector('.turn');
const motion = matchMedia('(prefers-reduced-motion: reduce)');
const seed=Number(host.dataset.seed);
const aborter = new AbortController();
let teardown=()=>{};
async function mount(){
  const T=await import('./three.module.js');
  const {RoomEnvironment}=await import('./RoomEnvironment.js');
  const renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power'});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio,1.6));
  renderer.toneMapping=T.ACESFilmicToneMapping;
  renderer.toneMappingExposure=1.04;
  const scene=new T.Scene(), body=new T.Group(), holder=new T.Group();
  scene.add(holder);holder.add(body);
  const camera=new T.OrthographicCamera(-3.4,3.4,3.4,-3.4,.1,35);
  camera.position.set(0,1.45,12);camera.lookAt(0,0,0);
  const pmrem=new T.PMREMGenerator(renderer);
  const room=new RoomEnvironment();
  const env=pmrem.fromScene(room,.035);
  room.dispose();pmrem.dispose();
  scene.environment=env.texture;scene.environmentIntensity=.85;
  const key=new T.DirectionalLight(0xfff0dc,2.1);
  key.position.set(4,7,5);scene.add(key);
  const rim=new T.DirectionalLight(0xc8eaff,2.5);
  rim.position.set(-3,3,-2);scene.add(rim);
  function finish(color,metalness=.15,roughness=.25,options={}){
    return new T.MeshStandardMaterial({color,metalness,roughness,...options});
  }
  const chrome=finish(0xe7eff7,.96,.15),gold=finish(0xeaba68,.91,.21);
  const black=finish(0x171621,.46,.22),ivory=finish(0xffedca,.28,.23);
  const trim=seed%2?gold:chrome;
  const jewel=[0x961436,0x164754,0xab335e,0x52245e,0xb12821,0x154339,0x373481][seed%7];
  const enamel=new T.MeshPhysicalMaterial({color:target.style.getPropertyValue("--shade")||jewel,roughness:.23,clearcoat:1,clearcoatRoughness:.1});
  function mesh(g,m,x=0,y=0,z=0,parent=body){
    const obj=new T.Mesh(g,m);obj.position.set(x,y,z);parent.add(obj);return obj;
  }
  function cylinder(r,h,y,m,top=r){
    return mesh(new T.CylinderGeometry(top,r,h,64),m,0,y);
  }
  function bead(x,y,z,r,m){return mesh(new T.SphereGeometry(r,32,20),m,x,y,z)}
  function ring(x,y,z,r,w,m){return mesh(new T.TorusGeometry(r,w,12,48),m,x,y,z)}
  function lathe(points,m){
    return mesh(new T.LatheGeometry(points.map(p=>new T.Vector2(...p)),64),m);
  }
  function ink(paint){
    const c=document.createElement('canvas');c.width=c.height=512;
    paint(c.getContext('2d'));const tx=new T.CanvasTexture(c);
    tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=Math.min(4,renderer.capabilities.getMaxAnisotropy());
    return tx;
  }
  function badge(y,z,r,tilt=0){
    const mark=ink(ctx=>{
      ctx.fillStyle='#171821';ctx.fillRect(0,0,512,512);ctx.strokeStyle='#f6cf89';
      ctx.lineWidth=16;ctx.beginPath();ctx.arc(256,256,235,0,Math.PI*2);ctx.stroke();
      ctx.fillStyle='#ffedce';ctx.font='bold 204px Georgia,serif';ctx.textAlign='center';
      ctx.textBaseline='middle';ctx.fillText(host.dataset.mark,256,270,382);
    });
    mesh(new T.CircleGeometry(r,64),finish(0xffffff,.06,.44,{map:mark}),0,y,z).rotation.x=tilt;
    ring(0,y,z,r,.025,gold).rotation.x=tilt;
  }
  let drum;
  switch(host.dataset.model){
    case 'elite':{
      // The striped drum turns inside a fixed glass sleeve and brass housing.
      const brass=finish(0xd7a04e,.89,.26);
      const lacquer=finish(0x1c100c,.52,.2);
      const stripes=ink(ctx=>{
        ctx.fillStyle='#f9ead1';ctx.fillRect(0,0,512,512);
        for(let j=0;j<7;j++){
          ctx.fillStyle=j%2?'#80121a':'#101c36';
          ctx.beginPath();ctx.moveTo(0,128*j);ctx.lineTo(512,128*j-256);
          ctx.lineTo(512,128*j-191);ctx.lineTo(0,128*j+65);ctx.fill();
          ctx.fillStyle='#bd8847';
          ctx.beginPath();ctx.moveTo(0,128*j+92);ctx.lineTo(512,128*j-164);
          ctx.lineTo(512,128*j-158);ctx.lineTo(0,128*j+98);ctx.fill();
        }
      });
      drum=cylinder(.665,3.14,0,new T.MeshPhysicalMaterial({map:stripes,roughness:.31,clearcoat:.7}));
      cylinder(.721,3.1,0,new T.MeshPhysicalMaterial({color:0xfff9e8,metalness:.3,
        roughness:.15,clearcoat:.95,opacity:.16,transparent:true,depthWrite:false}));
      for(const side of [-1,1]){
        const cap=lathe([[.76,1.77],[.83,1.87],[.79,1.96],[.65,2.08],[.52,2.19],
          [.32,2.25],[.24,2.34],[.01,2.35]],brass);
        if(side<0)cap.rotation.x=Math.PI;
        cylinder(.82,.27,side*1.64,lacquer);
        for(const [y,r,h] of [[1.48,.785,.06],[1.55,.87,.07],[1.73,.87,.07],[1.82,.91,.09],[1.92,.835,.04],[2.29,.34,.055],[2.4,.22,.08]]){
          cylinder(r,h,y*side,gold);
        }
        bead(0,side*2.54,0,.157,brass);
        for(let k=0;k<16;k++){
          const a=k*Math.PI/8;
          bead(.822*Math.sin(a),1.64*side,.822*Math.cos(a),.037,gold);
        }
      }
      badge(0,.755,.415);
      key.intensity=1.45;rim.color.setHex(0xffcd88);
      scene.environmentIntensity=.64;
      break;
    }
    case 'pole':{
      const wrap=ink(ctx=>{
        ctx.fillStyle='#fff9ed';ctx.fillRect(0,0,512,512);
        for(let j=-1;j<=6;j++){
          ctx.fillStyle=j%2?'#bd1427':'#10367a';
          ctx.beginPath();ctx.moveTo(0,128*j);ctx.lineTo(512,128*j-256);
          ctx.lineTo(512,128*j-190);ctx.lineTo(0,128*j+66);ctx.fill();
        }
      });
      cylinder(.72,2.76,0,new T.MeshPhysicalMaterial({map:wrap,clearcoat:1,roughness:.25}));
      for(const side of [-1,1]){
        cylinder(.84,.18,1.4*side,trim);
        cylinder(.88,.08,1.53*side,black);
        cylinder(.86,.12,1.61*side,chrome);
        bead(0,1.65*side,0,.79,chrome).scale.y=.6;
        cylinder(.25,.12,2.1*side,trim);bead(0,2.22*side,0,.16,trim);
        cylinder(.74,.055,1.25*side,trim);
      }
      badge(0,.738,.375);
      break;
    }
    case 'polish':{
      lathe([[0,-2.16],[.88,-2.16],[1,-2.09],[1.05,-1.94],[1.05,-.4],[1,-.22],[.87,-.12],[.52,-.02],[.48,.1],[0,.1]],enamel);
      cylinder(1.01,.11,-2.09,trim);cylinder(.56,.22,.1,gold);
      cylinder(.565,1.86,1.12,black,.43);cylinder(.44,.075,2.07,trim);
      for(let i=0;i<3;i++)cylinder(.562-i*.009,.022,.33+i*.12,trim);
      badge(-1.08,1.072,.53);
      break;
    }
    case 'perfume':{
      const faceted=new T.CylinderGeometry(.92,1.24,2.16,10);
      mesh(faceted,enamel,0,-.65).rotation.y=Math.PI/10;
      cylinder(1.21,.11,-1.78,gold);
      cylinder(.93,.32,.57,trim,.44);
      cylinder(.39,.46,.95,black);cylinder(.5,.13,1.15,gold);
      mesh(new T.OctahedronGeometry(.94),finish(0xf6be9e,.56,.14,{flatShading:true}),0,1.68).scale.y=.65;
      // Align the seal with the tapered front face.
      badge(-.65,1.08*Math.cos(Math.PI/10)+.036,.54,-Math.atan(.32*Math.cos(Math.PI/10)/2.16));
      break;
    }
    case 'shears':{
      for(const side of [-1,1]){
        const arm=new T.Group();body.add(arm);arm.rotation.z=side*.38;arm.position.z=side*.066;
        const blade=new T.Shape();
        blade.moveTo(-.14,-.25);blade.lineTo(-.09,2.45);
        blade.quadraticCurveTo(.19,1.94,.15,-.24);blade.closePath();
        mesh(new T.ExtrudeGeometry(blade,{depth:.065,bevelSize:.026,bevelThickness:.018,bevelSegments:3}),chrome,0,0,0,arm);
        mesh(new T.CylinderGeometry(.11,.085,1.17,24),trim,0,-.67,0,arm);
        mesh(new T.TorusGeometry(.45,.1,16,48),trim,0,-1.66,0,arm).scale.y=1.14;
        mesh(new T.TorusGeometry(.335,.043,12,48),black,0,-1.66,0,arm).scale.y=1.14;
      }
      bead(0,0,.18,.19,gold).scale.z=.46;bead(0,0,.26,.078,black);
      break;
    }
  }
  holder.position.y=.18;holder.rotation.z=(seed%2?1:-1)*(.17+(seed%4)*.035);
  if(drum){holder.rotation.z=-.105;holder.position.y=0;holder.scale.setScalar(1.12)}
  const canvas=renderer.domElement;
  let frame=0,angle=0,desired=0,disposed=false;
  let spinning=true,visible=false,previous=0;
  const running=()=>drum && spinning && visible && !motion.matches && !document.hidden;
  function paint(){
    frame=0;if(disposed)return;
    angle=motion.matches?desired:angle+(desired-angle)*.19;
    if(Math.abs(desired-angle)<.003)angle=desired;
    if(running()){
      const now=performance.now();
      drum.rotation.y+=Math.min(60,now-previous)*.00072;
      previous=now;
    }
    body.rotation.y=angle;
    renderer.render(scene,camera);
    if(angle!==desired || running())frame=requestAnimationFrame(paint);
  }
  function resize(){
    const size=Math.max(1,Math.round(target.clientWidth));
    renderer.setSize(size,size,false);
    if(!frame)paint();
  }
  const observer=new ResizeObserver(resize);
  const signal=aborter.signal;
  target.addEventListener('shade',event=>{
    enamel.color.set(event.detail);
    enamel.metalness=event.detail==='#ACB3C4' ? .81 : .1;
    desired=2*Math.PI*Math.round(desired/(2*Math.PI));
    if(!motion.matches)angle=desired-.82;
    if(!frame)paint();
  },{signal});
  if(drum){
    const button=host.querySelector('#motion');
    const wake=()=>{if(!frame && !disposed)paint()};
    const watch=new IntersectionObserver(entries=>{
      visible=entries[entries.length-1].isIntersecting;wake();
    });
    watch.observe(target);
    signal.addEventListener('abort',()=>watch.disconnect(),{once:true});
    button.addEventListener('click',()=>{
      spinning=!spinning;
      button.setAttribute('aria-pressed',String(spinning));wake();
    },{signal});
    document.addEventListener('visibilitychange',wake,{signal});
    motion.addEventListener('change',()=>{button.hidden=motion.matches;wake()},{signal});
  }
  teardown=()=>{
    if(disposed)return;
    disposed=true;aborter.abort();cancelAnimationFrame(frame);observer.disconnect();
    target.classList.remove('live');turn.hidden=true;canvas.remove();
    body.traverse(obj=>{obj.geometry?.dispose();obj.material?.map?.dispose();obj.material?.dispose()});
    env.dispose();renderer.dispose();
  };
  canvas.addEventListener('webglcontextlost',teardown,{signal});
  let anchor;
  canvas.addEventListener('pointerdown',e=>{
    canvas.setPointerCapture(e.pointerId);anchor={x:e.clientX,start:desired};
  },{signal});
  canvas.addEventListener('pointermove',e=>{
    if(!anchor||!canvas.hasPointerCapture(e.pointerId))return;
    desired=anchor.start+(e.clientX-anchor.x)*6/target.clientWidth;
    if(!frame)paint();
  },{signal});
  canvas.addEventListener('lostpointercapture',()=>anchor=null,{signal});
  turn.querySelector('button').addEventListener('click',()=>{
    desired+=Math.PI/3;if(!frame)paint();
  },{signal});
  resize();
  if(renderer.getContext().isContextLost())return teardown();
  target.append(canvas);target.classList.add('live');turn.hidden=false;observer.observe(target);
}
if(!navigator.connection?.saveData && 'IntersectionObserver' in window){
  const visibility=new IntersectionObserver(entries=>{
    if(!entries.some(x=>x.isIntersecting))return;
    visibility.disconnect();mount().catch(()=>teardown());
  },{rootMargin:'300px'});
  visibility.observe(host);
  window.addEventListener('pagehide',e=>{if(!e.persisted){visibility.disconnect();teardown()}});
}
