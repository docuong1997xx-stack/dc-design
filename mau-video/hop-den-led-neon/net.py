import sys,json; sys.argv=['x']; sys.path.insert(0,'../lounge'); import ve125 as v
v.F['D']=(.74,[[(0,1),(0,0)]+[(x,y) for x,y in v.arc(.30,.5,.44,.5,-90,90)]+[(0,1)]])
N=[(c,L) for n,c,d,L in v.N if n not in('1992','LOUNGE','gach')]   # bo ten quan cua khach
N.append((v.KEM,v.chu('DC DESIGN',96,.32,640,180,98)))
json.dump([(c,[[(round(float(a),1),round(float(b),1)) for a,b in t] for t in L]) for c,L in N],open('net.json','w')); print(len(N))
