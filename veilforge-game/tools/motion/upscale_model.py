import zipfile,pickle,numpy as np,collections,onnx
from onnx import helper as H,numpy_helper as N,TensorProto as T
z=zipfile.ZipFile('anime6b.pth');root=[n for n in z.namelist() if n.endswith('data.pkl')][0][:-8]
class U(pickle.Unpickler):
  def find_class(s,m,n):
    if n=='OrderedDict':return collections.OrderedDict
    if n=='_rebuild_tensor_v2':return lambda st,off,size,stride,*a:np.frombuffer(z.read(root+'data/'+st),np.float32)[off:off+int(np.prod(size))].reshape(size)
    if n=='FloatStorage':return 'f'
    raise Exception('refused '+m+n)
  def persistent_load(s,p):return p[2]
w=U(z.open(root+'data.pkl')).load();w=w.get('params_ema',w.get('params'));nodes=[];init=[N.from_array(np.float32(.2),'k'),N.from_array(np.array([1,1,2,2],np.float32),'sc')];c=[0]
def op(t,i,**a):c[0]+=1;o=f't{c[0]}';nodes.append(H.make_node(t,i,[o],**a));return o
for k,v in w.items():init.append(N.from_array(np.array(v),k))
conv=lambda x,n:op('Conv',[x,n+'.weight',n+'.bias'],pads=[1]*4);lr=lambda x:op('LeakyRelu',[x],alpha=.2)
def rdb(x,n):
  l=[x]
  for i in range(1,5):l.append(lr(conv(op('Concat',l,axis=1) if i>1 else x,f'{n}.conv{i}')))
  return op('Add',[x,op('Mul',[conv(op('Concat',l,axis=1),n+'.conv5'),'k'])])
f=conv('x','conv_first');b=f
for i in range(6):
  y=b
  for j in(1,2,3):y=rdb(y,f'body.{i}.rdb{j}')
  b=op('Add',[b,op('Mul',[y,'k'])])
f=op('Add',[f,conv(b,'conv_body')])
for n in('conv_up1','conv_up2'):f=lr(conv(op('Resize',[f,'','sc'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),n))
o=conv(lr(conv(f,'conv_hr')),'conv_last');nodes[-1].output[0]='y'
g=H.make_graph(nodes,'g',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],init);m=H.make_model(g,opset_imports=[H.make_opsetid('',17)]);m.ir_version=8;onnx.save(m,'a.onnx')
