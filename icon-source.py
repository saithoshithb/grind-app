import math,sys
def svg(full):
    R,cx=128,256
    a=math.radians(-40);sx,sy=cx+R*math.cos(a),cx+R*math.sin(a)
    bg=('<rect width="512" height="512" fill="url(#bg)"/><rect width="512" height="512" fill="url(#warm)"/>' if full else
        '<rect x="8" y="8" width="496" height="496" rx="118" fill="url(#bg)"/><rect x="8" y="8" width="496" height="496" rx="118" fill="url(#warm)"/>'
        '<rect x="9" y="9" width="494" height="494" rx="117" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width="2"/>')
    ring=f'M{sx:.2f} {sy:.2f} A{R} {R} 0 1 0 {cx+R} {cx}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1d21"/><stop offset="1" stop-color="#060607"/></linearGradient>
 <radialGradient id="warm" cx=".2" cy="0" r=".9"><stop offset="0" stop-color="#ff7a3d" stop-opacity=".30"/><stop offset=".6" stop-color="#ff7a3d" stop-opacity="0"/></radialGradient>
 <linearGradient id="g" x1="120" y1="110" x2="400" y2="400" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffc46b"/><stop offset=".45" stop-color="#ff5a1f"/><stop offset="1" stop-color="#b04cff"/></linearGradient>
 <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".82"/><stop offset="1" stop-color="#e2c6ff" stop-opacity=".42"/></linearGradient>
 <filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
{bg}
<path d="{ring}" fill="none" stroke="url(#g)" stroke-width="62" stroke-linecap="round" filter="url(#glow)" opacity=".55"/>
<path d="{ring}" fill="none" stroke="url(#g)" stroke-width="62" stroke-linecap="round"/>
<rect x="246" y="225" width="174" height="62" rx="16" fill="url(#glass)" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>
<rect x="252" y="229" width="162" height="10" rx="5" fill="#fff" opacity=".35"/>
</svg>'''
for name,full in (('icon-any',0),('icon-maskable',1)):
    open(name+'.svg','w').write(svg(full))
    open(name+'.html','w').write(f'<html><body style="margin:0;background:transparent">{svg(full)}</body></html>')
