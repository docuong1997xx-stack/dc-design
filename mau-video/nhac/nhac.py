"""Nhac nen DC DESIGN, tu soan: 104 nhip/phut, 26 o nhip 4/4 = dung 60 giay."""
import mido, random
random.seed(7); TB=480; BPM=104
CH={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'Am':(45,[60,64,69]),'F':(41,[60,65,69]),'Em':(40,[59,64,67]),'Dm':(50,[62,65,69]),'C2':(48,[64,67,72])}
bai=['C','F']+['C','G','Am','F','C','G','F','G']+['F','G','Em','Am','Dm','G','C','G']+['C','G','Am','F','Dm','G']+['F','C2']
assert len(bai)==26
ev=[]  # (tick,kenh,not,luc,dai)
def n(o,b,k,p,v,d,rung=6): t=int((o*4+b)*TB)+random.randint(0,rung); ev.append((t,k,p,max(1,min(127,v+random.randint(-5,5))),int(d*TB)))
# giai dieu: moi o la danh sach (phach, not, dai)
A=[[(0,76,.5),(.5,79,.5),(1.5,76,.5),(2,74,1),(3.5,72,.5)],[(0,74,1),(1.5,71,.5),(2,74,.5),(2.5,79,1.5)],[(0,76,.5),(.5,72,.5),(1.5,69,.5),(2,72,1),(3,74,.5),(3.5,76,.5)],[(0,77,1),(1.5,76,.5),(2,72,1.5)],
   [(0,76,.5),(.5,79,.5),(1.5,84,.5),(2,79,1),(3.5,76,.5)],[(0,74,.5),(.5,76,.5),(1.5,79,.5),(2,74,1.5)],[(0,72,.5),(.5,77,.5),(1.5,81,.5),(2,79,.5),(2.5,77,.5),(3,76,.5),(3.5,72,.5)],[(0,74,1.5),(2,71,.5),(2.5,74,.5),(3,79,1)]]
B=[[(0,81,1.5),(1.5,79,.5),(2,77,1),(3,81,1)],[(0,83,1.5),(1.5,81,.5),(2,79,2)],[(0,79,1),(1,76,.5),(1.5,71,.5),(2,76,1),(3,79,1)],[(0,84,1.5),(1.5,83,.5),(2,81,2)],
   [(0,81,.5),(.5,77,.5),(1,74,.5),(1.5,77,.5),(2,81,1),(3,84,1)],[(0,83,1),(1,79,.5),(1.5,74,.5),(2,79,1),(3,83,1)],[(0,84,1.5),(2,79,.5),(2.5,76,.5),(3,72,1)],[(0,74,.5),(.5,79,.5),(1,83,.5),(1.5,86,1.5)]]
C=A[:4]+[[(0,77,.5),(.5,81,.5),(1.5,86,.5),(2,81,1),(3,77,1)],[(0,79,.5),(.5,83,.5),(1,86,.5),(1.5,83,.5),(2,79,2)]]
D=[[(0,84,.5),(.5,81,.5),(1,77,.5),(1.5,81,.5),(2,84,1),(3,86,1)],[(0,88,2)]]
G=[[],[(2,67,.5),(2.5,72,.5),(3,74,.5),(3.5,79,.5)]]+A+B+C+D
for o,h in enumerate(bai):
    r,t3=CH[h]; cuoi=o==25; b_=10<=o<18
    # 0 dan ukulele/guitar quat
    if cuoi:
        for i,p in enumerate(t3): n(o,i*.04,0,p,86,3.2,0)
    else:
        for b,v in((0,82),(1,60),(1.5,74),(2.5,70),(3,62),(3.5,72)):
            for i,p in enumerate(t3): n(o,b+i*.022,0,p,v-i*2,.42,3)
    # 1 bass
    if cuoi: n(o,0,1,36,96,3)
    elif o>=1:
        for b,p,d in((0,r,.9),(1.5,r,.45),(2,r+7 if r<46 else r-5,.9),(3.5,r,.4)): n(o,b,1,p-12 if p>50 else p,92,d)
    # 2 giai dieu marimba, 3 sao/bo sung o doan B
    for b,p,d in G[o]: n(o,b,2,p,98 if not b_ else 88,d*.95,4)
    if b_ or o>=22:
        for b,p,d in G[o]: n(o,b,3,p,72,d*.92,4)
    # 4 nen dem mem
    if o>=2:
        for p in t3: n(o,0,4,p,46 if not b_ else 56,3.8 if not cuoi else 3,0)
    # 9 trong
    if o>=1 and not cuoi:
        for i in range(8): n(o,i/2,9,70,56 if i%2 else 40,.1,4)          # lac
    if 2<=o<25:
        for b in((0,2.5) if not b_ else (0,1.5,2.5)): n(o,b,9,36,98,.1,0)
        for b in(1,3): n(o,b,9,39 if b_ else 37,72,.1,0)
        for b in(.5,1.5,2.5,3.5): n(o,b,9,42,48,.1,3)
        n(o,1.75,9,63,56,.1); n(o,3.5,9,64,60,.1)                       # trong bongo/conga
    if o in(9,17,23):
        for i,p in enumerate((62,63,63,64)): n(o,3+i/4,9,p,80+i*6,.1,0)
    if o in(2,10,18,25): n(o,0,9,49,66,.5,0)
m=mido.MidiFile(ticks_per_beat=TB); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM)))
for k,(pr,vol,pan,vang) in {0:(24,88,44,40),1:(33,96,64,10),2:(12,112,72,50),3:(73,74,54,60),4:(89,58,64,60),9:(0,92,64,25)}.items():
    if k!=9: tr.append(mido.Message('program_change',channel=k,program=pr))
    for c,v in((7,vol),(10,pan),(91,vang)): tr.append(mido.Message('control_change',channel=k,control=c,value=v))
ds=[]
for t,k,p,v,d in ev: ds+= [(t,1,k,p,v),(t+d,0,k,p,0)]
ds.sort(); t0=0
for t,on,k,p,v in ds: tr.append(mido.Message('note_on' if on else 'note_off',channel=k,note=p,velocity=v,time=t-t0)); t0=t
m.save('n.mid'); print(m.length,len(ev))
