"""Lam net anh x4 bang mo hinh realesr-general-x4v3 (Real-ESRGAN, BSD-3), chay CPU."""
import zipfile,pickle,numpy as np,collections,onnx,onnxruntime as ort,os,cv2
from onnx import helper as h,numpy_helper as nh,TensorProto as TP
D=os.path.dirname(os.path.abspath(__file__))
def doc(f):
    z=zipfile.ZipFile(f); goc=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if (m,n)==('collections','OrderedDict'): return collections.OrderedDict
            if n=='_rebuild_tensor_v2': return lambda st,o,sz,sr,*a:np.lib.stride_tricks.as_strided(st[o:],sz,[x*st.itemsize for x in sr]).copy()
            if n=='FloatStorage': return np.float32
            if n=='HalfStorage': return np.float16
            raise ValueError((m,n))
        def persistent_load(s,p): return np.frombuffer(z.read(goc+'data/'+p[2]),p[1])
    return U(z.open(goc+'data.pkl')).load()
def lap():
    w=doc(D+'/tai/m.pth'); w=w.get('params',w); K=sorted({int(k.split('.')[1]) for k in w}); N=[];I=[];x='in'
    for i in K:
        W=np.float32(w[f'body.{i}.weight'])
        if W.ndim==4: I+=[nh.from_array(W,f'w{i}'),nh.from_array(np.float32(w[f'body.{i}.bias']),f'b{i}')]; N.append(h.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'x{i}'],pads=[1]*4))
        else: I.append(nh.from_array(W.reshape(-1,1,1),f'w{i}')); N.append(h.make_node('PRelu',[x,f'w{i}'],[f'x{i}']))
        x=f'x{i}'
    I.append(nh.from_array(np.float32([1,1,4,4]),'s')); N+=[h.make_node('DepthToSpace',[x],['d'],blocksize=4,mode='CRD'),h.make_node('Resize',['in','','s'],['u'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),h.make_node('Add',['d','u'],['out'])]
    g=h.make_graph(N,'g',[h.make_tensor_value_info('in',TP.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('out',TP.FLOAT,[1,3,None,None])],I); m=h.make_model(g,opset_imports=[h.make_opsetid('',13)]); m.ir_version=8; return ort.InferenceSession(m.SerializeToString(),providers=['CPUExecutionProvider'])
S=None
def net(a,o=40,t=320):   # a: BGR 0..255
    global S; S=S or lap(); a=np.clip(a,0,255).astype(np.float32)[...,::-1]/255; H,W=a.shape[:2]; r=np.zeros((H*4,W*4,3),np.float32)
    for y in range(0,H,t):
        for x in range(0,W,t):
            y0,x0=max(0,y-o),max(0,x-o); y1,x1=min(H,y+t+o),min(W,x+t+o); q=S.run(None,{'in':a[y0:y1,x0:x1].transpose(2,0,1)[None]})[0][0].transpose(1,2,0); ye,xe=min(H,y+t),min(W,x+t)
            r[y*4:ye*4,x*4:xe*4]=q[(y-y0)*4:(ye-y0)*4,(x-x0)*4:(xe-x0)*4]
    return np.clip(r[...,::-1]*255,0,255)
