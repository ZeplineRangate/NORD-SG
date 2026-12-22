const $ = id => document.getElementById(id)
const stage = $('stage'), flat = $('flat'), ctx = flat.getContext('2d')
const reduced = matchMedia('(prefers-reduced-motion: reduce)')
const models = [
    {name:'HK416 A5', url:stage.dataset.hk, offsets:[
        [0,0,0],[-.76,0,0],[1.65,0,0],[-.12,-.86,0],[-.32,.7,0],[.31,.67,0],[-.32,.7,0]
    ]},
    {name:'M4A1', url:stage.dataset.m4, offsets:[
        [0,0,0],[-.9,0,0],[1.1,0,0],[0,-.86,0],[0,.85,0],[.6,.42,0],[0,-.58,0]
    ]},
    {name:'Mosin–Nagant', url:stage.dataset.mosin, offsets:[
        [0,0,0],[0,-.65,0],[.48,.65,0],[1,.65,0],[0,-1,0],[0,.72,0],[-.6,-1,0]
    ]}
]
const count = 79912
const transitionMs = 2000
// The second wave starts as the first reaches the middle of the rifle.
const sweep = .48
const gatherStart = sweep/2
const travel = 1-sweep-gatherStart
let renderer, scene, camera, cloud, uniforms, width, height
let yaw=.29, zoom=1, opening=0, apart=false, playing=!reduced.matches
let hover=false, drag=null, current=0, elapsed=0, transition=null
const available = []

async function load(model) {
    const response = await fetch(model.url)
    if (!response.ok) throw Error(model.name)
    const data = new DataView(await response.arrayBuffer())
    if (data.byteLength !== count*10) throw Error(model.name)
    let muzzle=Infinity, stock=-Infinity
    for (let i=0; i<data.byteLength; i+=10) {
        const x=data.getInt16(i+1,true)/8000
        muzzle=Math.min(muzzle,x)
        stock=Math.max(stock,x)
        if (!model.offsets[data.getUint8(i)]) throw Error(model.name)
    }
    const {offsets,url}=model
    const delay=new Float32Array(count)
    const [P,C,D,E,N]=Array.from({length:5},()=>new Float32Array(count*3))
    const hk=url===stage.dataset.hk
    let seed=192
    const random=()=> (seed=seed*16807%2147483647)/2147483647
    for (let i=0; i<count; i++) {
        const pos=i*10, id=data.getUint8(pos), j=i*3
        for (let axis=0; axis<3; axis++) {
            P[j+axis]=data.getInt16(pos+1+axis*2,true)/8000
            N[j+axis]=data.getInt8(pos+7+axis)/126
        }
        const norm=Math.hypot(N[j],N[j+1],N[j+2]) || 1
        for (let axis=0; axis<3; axis++) N[j+axis]/=norm
        E.set(offsets[id],j)
        let gain=hk ? 1 : url===stage.dataset.m4 ? .92 : .62
        if (hk) {
            if (id===6) gain=.41
            if (id===4) gain=.87
            if (id===3) gain=P[j+1]>-.63 ? .46 : 1.12
            if (id===0 && P[j]>-.23 && P[j]<1.25 && P[j+1]>-.48) gain=.65
        }
        const k=gain*(hk && i>=74000 ? .44+.34*random() : .18+.53*random()**2)
        const lens=hk && id===6
        C[j]=k*.93*(lens ? .52 : 1)
        C[j+1]=k*.97*(lens ? 1.17 : 1)
        C[j+2]=k*(lens ? 1.55 : 1)
        // Keep the loose particles near their own section of the model.
        D[j]=P[j]+(random()-.5)*1.45
        D[j+1]=P[j+1]+(random()-.5)*2.9
        D[j+2]=P[j+2]+(random()-.5)*2.2
        const distance=(stock-P[j])/(stock-muzzle)
        delay[i]=sweep*(.93*distance+.07*random())
    }
    return {...model,P,C,D,E,N,delay}
}

function display(index) {
    current=index
    const {name,offsets}=available[index]
    $('model').textContent=name
    $('count').textContent=[index+1,available.length].map(n=>String(n).padStart(2,'0')).join(' / ')
    $('explode').hidden=offsets.length<2
}

function resize() {
    previousFrame=null
    width=flat.width=stage.clientWidth
    height=flat.height=stage.clientHeight
    renderer?.setSize(width,height,false)
}

function geometry(T,{P,C,D,E,N,delay}) {
    const geo=new T.BufferGeometry()
    for (const [key,array] of Object.entries({position:P,color:C,delta:D,offsetPart:E,facing:N})) {
        geo.setAttribute(key,new T.BufferAttribute(array,3))
    }
    geo.setAttribute('delay',new T.BufferAttribute(delay,1))
    return geo
}

async function webgl() {
    const T=await import('./three.module.min.mjs')
    const gl=new T.WebGLRenderer({alpha:true,antialias:true})
    scene=new T.Scene()
    camera=new T.OrthographicCamera(-1,1,1,-1,.1,50)
    camera.position.z=10
    for (const model of available) model.geometry=geometry(T,model)
    gl.autoClear=false
    uniforms={opening:{value:0},gain:{value:1},s:{value:0},incoming:{value:false},px:{value:1}}
    const mat=new T.ShaderMaterial({
        transparent:true, depthWrite:false, blending:T.AdditiveBlending, uniforms,
        vertexShader:`
            attribute vec3 delta,color,facing,offsetPart;
            attribute float delay;
            uniform float s,px,opening,gain;
            uniform bool incoming;
            varying vec3 k;
            varying float opacity;
            void main(){
                float phase=smoothstep(delay,delay+${travel},s);
                float scatter=incoming ? 1.-phase : phase;
                float light=.28+.72*smoothstep(-.55,.08,(normalMatrix*facing).z);
                opacity=(1.-scatter*scatter)*(1.-.35*scatter);
                k=gain*mix(color*light,vec3(.27,.34,.38),scatter);
                vec3 point=mix(position+opening*offsetPart,delta,scatter);
                gl_Position=projectionMatrix*modelViewMatrix*vec4(point,1.);
                gl_PointSize=px*(1.+mix(color.r,.35,scatter));
            }`,
        fragmentShader:`
            varying vec3 k;
            varying float opacity;
            void main(){
                float a=1.-smoothstep(.08,.5,length(gl_PointCoord-.5));
                gl_FragColor=vec4(k,a*.58*opacity);
            }`
    })
    cloud=new T.Points(available[current].geometry,mat)
    scene.add(cloud)
    gl.setPixelRatio(Math.min(devicePixelRatio,2))
    gl.domElement.setAttribute('aria-hidden','true')
    gl.domElement.addEventListener('webglcontextlost',()=>{
        renderer=null
        flat.hidden=false
        gl.domElement.remove()
    })
    renderer=gl
    stage.append(gl.domElement)
    flat.hidden=true
    resize()
}

function draw(progress,gain) {
    if (renderer) renderer.clear()
    else ctx.clearRect(0,0,width,height)
    if (!transition) {
        drawLayer(available[current],0,false,gain)
        return
    }
    if (progress<sweep+travel) drawLayer(available[transition.from],progress,false,gain)
    if (progress>gatherStart) drawLayer(available[transition.next],progress-gatherStart,true,gain)
}

function drawLayer(model,progress,incoming,gain) {
    const {P,C,D,E,N,delay}=model
    const scale=Math.min(width/(7.35+2.45*opening),height/(4.1+1.68*opening))*zoom
    const pitch=.17
    if (renderer) {
        camera.right=width/2/scale
        camera.left=-camera.right
        camera.top=height/2/scale
        camera.bottom=-camera.top
        camera.updateProjectionMatrix()
        cloud.rotation.set(pitch,yaw,-.075)
        uniforms.opening.value=opening
        uniforms.gain.value=gain*Math.min(1,scale/85)
        cloud.geometry=model.geometry
        uniforms.s.value=progress
        uniforms.incoming.value=incoming
        uniforms.px.value=renderer.getPixelRatio()*Math.min(1.9,.65+scale*.005)
        renderer.render(scene,camera)
        return
    }
    gain*=Math.min(1,(scale/120)**1.65)
    ctx.globalCompositeOperation='lighter'
    const ca=Math.cos(yaw),sa=Math.sin(yaw),cb=Math.cos(pitch),sb=Math.sin(pitch)
    for (let i=0; i<P.length; i+=3) {
        const local=(progress-delay[i/3])/travel
        if (incoming ? local<=0 : local>=1) continue
        const phase=Math.max(0,incoming ? 1-local : local)
        const scatter=phase*phase*(3-2*phase)
        const solid=1-scatter
        const x=(P[i]+E[i]*opening)*solid+D[i]*scatter
        const y=(P[i+1]+E[i+1]*opening)*solid+D[i+1]*scatter
        const z=(P[i+2]+E[i+2]*opening)*solid+D[i+2]*scatter
        const X=.997*x+.075*y,Y=.997*y-.075*x
        const nz=sb*(.997*N[i+1]-.075*N[i])+cb*(ca*N[i+2]-sa*(.997*N[i]+.075*N[i+1]))
        const t=Math.max(0,Math.min(1,(nz+.55)/.63))
        ctx.fillStyle=solid>.1 && C[i+2]>C[i]*1.5 ? '#74dfff' : '#eaf5ff'
        ctx.globalAlpha=gain*.52*(1-scatter*scatter)*(solid*C[i+1]*(.28+.72*t*t*(3-2*t))+.09*scatter)
        const f=.56+scale*.003+C[i]*solid+.35*scatter
        ctx.fillRect(width/2+scale*(X*ca+z*sa), height/2-scale*(Y*cb+(X*sa-z*ca)*sb),f,f)
    }
}

function labels() {
    $('play').textContent=playing ? 'Ⅱ' : '▶'
    $('play').ariaLabel=$('play').title=playing ? 'Pause' : 'Play'
    $('explode').ariaLabel=$('explode').title=apart ? 'Assemble' : 'Disassemble'
    $('explode').setAttribute('aria-pressed',apart)
}

function change(step) {
    const next=((transition?.next ?? current)+step+available.length)%available.length
    apart=false
    elapsed=0
    labels()
    if (reduced.matches || !playing || next===current) {
        opening=0
        transition=null
        display(next)
    } else transition={from:current,next,time:0}
}

let last=0, previousFrame
function frame(now) {
    requestAnimationFrame(frame)
    if (now-last<(renderer ? 8 : 40)) return
    const dt=last ? Math.min(now-last,250) : 0
    last=now
    if (playing && !drag && !hover) {
        yaw-=dt*Math.PI*2/30000
        elapsed+=dt
        if (elapsed>=20000 && available.length>1) change(1)
    }
    opening+=(Number(apart)-opening)*(reduced.matches ? 1 : 1-Math.exp(-dt/120))
    let progress=0
    if (transition) {
        if (playing && !hover && !drag) transition.time+=dt
        progress=transition.time/transitionMs
        if (progress>=.5 && current!==transition.next) display(transition.next)
        if (progress>=1) transition=null
    }
    if (Math.abs(Number(apart)-opening)<.001) opening=Number(apart)
    const state=[yaw,zoom,opening,progress,hover,current,width,height,renderer]
    if (previousFrame && state.every((value,i)=>value===previousFrame[i])) return
    previousFrame=state
    draw(progress,hover ? 1.13 : 1)
}

function start() {
    $('status').textContent=''
    document.querySelector('.tools').hidden=false
    document.querySelector('.switch').hidden=available.length<2
    $('next').onclick=()=>change(1)
    $('prev').onclick=()=>change(-1)
    $('play').onclick=()=>{playing=!playing; labels()}
    $('explode').onclick=()=>{
        if (transition) display(transition.next)
        transition=null
        apart=!apart
        labels()
    }
    $('reset').onclick=()=>{
        yaw=.29
        zoom=1
        apart=false
        elapsed=0
        transition=null
        labels()
    }
    stage.onpointerenter=e=>{hover=e.pointerType==='mouse'}
    stage.onpointerleave=()=>{hover=false}
    stage.onpointerdown=e=>{
        drag=e
        stage.setPointerCapture(e.pointerId)
    }
    stage.onpointermove=e=>{
        if (drag && drag.pointerId===e.pointerId) {
            yaw+=(e.clientX-drag.clientX)*.009
            drag=e
        }
    }
    stage.onlostpointercapture=()=>{drag=null}
    stage.onwheel=e=>{
        e.preventDefault()
        zoom=Math.max(.55,Math.min(2,zoom*Math.exp(-e.deltaY*.001)))
    }
    display(0)
    labels()
    resize()
    new ResizeObserver(resize).observe(stage)
    webgl().catch(()=>console.warn('Using Canvas for the model viewer.'))
    requestAnimationFrame(frame)
}

for (const result of await Promise.allSettled(models.map(load))) {
    if (result.status==='fulfilled') available.push(result.value)
}
if (available.length) start()
else $('status').textContent='Models unavailable'
