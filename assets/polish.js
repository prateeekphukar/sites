// Progressive enhancement. The CSS sampler stays usable without WebGL or the CDN.
async function enhance() {
  const host = document.querySelector('.tips');
  if (!host || navigator.connection?.saveData) return;
  const THREE = await import('https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.min.js');
  const renderer = new THREE.WebGLRenderer({alpha:true, antialias:true});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-5,5,3.125,-3.125,.1,30);
  camera.position.z=12;
  const finish = new THREE.MeshPhysicalMaterial({clearcoat:1,roughness:.31,clearcoatRoughness:.17});
  const shape = new THREE.SphereGeometry(1,48,32);
  const nails = new THREE.Group();
  scene.add(nails,new THREE.HemisphereLight(0xfffafa,0xffc2ba,1.6));
  for(let i=-2;i<=2;i++){
    const nail=new THREE.Mesh(shape,finish);
    nail.scale.set(.84,2.58-Math.abs(i)*.38,.56);
    nail.position.x=i*1.9;
    nail.rotation.z=-i*.038;
    nails.add(nail);
  }
  for(const x of [-4,5]){
    const light=new THREE.DirectionalLight(0xffffff,x<0?3:1);
    light.position.set(x,4,5);
    scene.add(light);
  }
  function draw(){
    finish.color.set(getComputedStyle(host).getPropertyValue('--coat').trim());
    renderer.render(scene,camera);
  }
  function resize(){
    renderer.setSize(host.clientWidth,host.clientHeight,false);
    draw();
  }
  resize();
  const canvas=renderer.domElement;
  canvas.style.cssText='width:100%;height:100%;position:absolute;inset:0';
  host.style.position='relative';
  host.append(canvas);
  host.querySelectorAll('i').forEach(el=>el.style.display='none');
  new ResizeObserver(resize).observe(host);
  document.querySelector('fieldset').addEventListener('change',draw);
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
    host.onpointermove=e=>{nails.rotation.y=(e.clientX-host.getBoundingClientRect().left)/host.clientWidth-.5;draw()};
    host.onpointerleave=()=>{nails.rotation.y=0;draw()};
  }
  canvas.addEventListener('webglcontextlost',()=>{
    canvas.remove();
    host.querySelectorAll('i').forEach(el=>el.style.display='');
  });
}
enhance().catch(()=>{ /* Keep the CSS version. */ });
