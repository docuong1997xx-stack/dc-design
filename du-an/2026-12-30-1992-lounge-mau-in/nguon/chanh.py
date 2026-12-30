import math,random
random.seed(2); n=10; o='<defs><radialGradient id="g" gradientUnits="userSpaceOnUse" cx="500" cy="500" r="430"><stop offset="0" stop-color="#EEF0B4"/><stop offset=".45" stop-color="#C3D45A"/><stop offset="1" stop-color="#9DB832"/></radialGradient></defs><circle cx="500" cy="500" r="500" fill="#5E9E1E"/><circle cx="500" cy="500" r="472" fill="#A9CC4A"/><circle cx="500" cy="500" r="456" fill="#F1F5CF"/>'
P=lambda r,a:(500+r*math.cos(a),500+r*math.sin(a))
for i in range(n):
    a,b=2*math.pi*i/n+.028,2*math.pi*(i+1)/n-.028; p=[P(38,(a+b)/2),P(400,a),P(428,a+.05),P(428,b-.05),P(400,b)]
    o+=f'<path d="M{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Q{P(428,a)[0]} {P(428,a)[1]} {p[2][0]} {p[2][1]}A428 428 0 0 1 {p[3][0]} {p[3][1]}Q{P(428,b)[0]} {P(428,b)[1]} {p[4][0]} {p[4][1]}Z" fill="url(#g)" stroke="url(#g)" stroke-width="9" stroke-linejoin="round"/>'
    for _ in range(46):
        r=random.uniform(90,395); w=(b-a)/2-.05; t=(a+b)/2+random.uniform(-w,w)*.92; q=P(r,t); e=P(min(r+random.uniform(28,62),418),t+random.uniform(-.02,.02)); o+=f'<path d="M{q[0]:.0f} {q[1]:.0f}L{e[0]:.0f} {e[1]:.0f}" stroke="{random.choice(("#F4F8C4","#8FB81A","#E3EE8E","#B5D334"))}" stroke-width="{random.uniform(5,11):.0f}" stroke-linecap="round" opacity=".55"/>'
o+='<circle cx="500" cy="500" r="30" fill="#F5F7D8"/>'
open('chanh.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000">{o}</svg>')
