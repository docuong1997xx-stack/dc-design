import json
n=json.load(open('net.json')); 
def d(t):
    P=n[t]; s=f"M{P[0][0][0]:.2f} {P[0][0][1]:.2f}"
    for q in P: s+=('L' if len(q)==2 else 'C')+' '.join(f'{a:.2f} {b:.2f}' for a,b in q[1:])
    return s+'Z'
LOGO=f'<path fill-rule="evenodd" fill="#4FD8F6" d="{d("tren")}{d("tren_lo")}"/><path fill-rule="evenodd" fill="#00ADEE" d="{d("duoi")}{d("duoi_lo")}"/>'
DIA='<circle cx="1000" cy="1000" r="944" fill="#FCFCFD" stroke="#D3D5D8" stroke-width="6"/>'
if __name__=='__main__': open('x.html','w').write(f'<body style="margin:0;display:flex"><img src="goc.png" width=900><svg width=900 height=900 viewBox="0 0 2000 2000">{DIA}{LOGO}</svg>')
