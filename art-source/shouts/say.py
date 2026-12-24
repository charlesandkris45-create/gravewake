import json,numpy as np,onnxruntime as ort,pyworld as pw,soundfile as sf,pickle
D='voice-en-us-libritts-high/en-us-libritts-high.onnx';C=json.load(open(D+'.json'));M=C['phoneme_id_map'];o=ort.SessionOptions();o.intra_op_num_threads=2;S=ort.InferenceSession(D,o);FS=22050
def say(ph,spk,ls=1.0,ns=.8,nw=.8):
    ids=[M['^'][0],0]
    for c in ph: ids+=[M[c][0],0]
    ids+=[M['$'][0]];x=np.array([ids],np.int64)
    return S.run(None,{'input':x,'input_lengths':np.array([len(ids)],np.int64),'scales':np.array([ns,ls,nw],np.float32),'sid':np.array([spk],np.int64)})[0].squeeze().astype(np.float64)
if __name__=='__main__':
    R=[]
    for s in range(0,904,4):
        y=say('hˈɑː! ɹˈɑː!',s,1.3);f0,t=pw.harvest(y,FS,f0_floor=60,f0_ceil=400);v=f0[f0>0]
        if len(v)<30:continue
        sp=np.abs(np.fft.rfft(y*np.hanning(len(y))))**2;fr=np.fft.rfftfreq(len(y),1/FS);lo=sp[(fr>80)&(fr<700)].sum();hi=sp[(fr>900)&(fr<4000)].sum()
        R.append((float(np.median(v)),float(hi/lo),s,len(v)/len(f0)))
    R.sort();pickle.dump(R,open('spk.pkl','wb'));print([(round(a),round(b,2),s) for a,b,s,_ in R[:40]])
