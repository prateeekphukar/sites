"""Name-derived emblems and handcrafted print treatments."""
import re
from math import sin,cos,pi

def emblem(r,rand,icon,petals):
    name=r['name'].lower()
    if re.search('king|royal|queen|crown|prince|vip|lux',name):
        icon='<path d="M-93 -55L-50 -9 0 -88 50 -9 93 -55 72 56H-72Z M-67 82H67"/>'
    elif re.search('star|magic|dream|fantasy|shine|radiant',name):
        icon='<path d="M0 -102L27 -29 106 -26 44 19 65 99 0 51 -65 99 -44 19 -106 -26 -27 -29Z"/>'
    elif re.search('city|urban|house|town',name):
        icon='<path d="M-100 76V-19H-46V76H34V-93H-46V-19 M34 -35H90V76H-100 M-7 -70V-47 M-7 -28V-5"/>'
    elif re.search('fade|flow|wave|ocean',name):
        icon=''.join(f'<path d="M-96 {y} q48 -62 96 0t96 0"/>' for y in range(-48,80,32))
    elif re.search('classic|legacy|vintage|traditional|old ',name):
        icon='<rect x="-46" y="-93" width="92" height="186" rx="22"/><path d="M-46 6L46 -66M-46 62L46 -10M-64 110H64M-64 -110H64"/>'
    else:
        icon=rand.choice([icon,icon,'<path d="M0 -96Q125 5 0 94Q-125 5 0 -96 M0 94V-40 M0 70L-46 22 M0 45L42 -3"/>' if 'Barber' not in r['category'] else '<path d="M-90 -45H90V-14H-90Z"/>'+''.join(f'<path d="M{x} -14V52"/>' for x in range(-85,91,14))])
    lines=''.join(f'<path d="M0 {i} L480 {i+140}"/>' for i in range(-140,490,rand.randint(13,36)))
    rays=''.join(f'<path d="M240 240L{240+360*cos(i*pi/24)} {240+360*sin(i*pi/24)}"/>' for i in range(48))
    rings=''.join(f'<circle cx="240" cy="240" r="{i}"/>' for i in range(154,344,rand.randrange(10,31)))
    tiles=''.join(f'<rect x="{x}" y="{y}" width="60" height="60"/>' for x in range(0,480,60) for y in range(0,480,60) if (x+y)%120==0)
    backdrop=rand.choice([petals,tiles,*[f'<g stroke="var(--accent)" stroke-width="{rand.randint(2,8)}" fill="none">{pattern}</g>' for pattern in (lines,rays,rings)]])
    return icon,backdrop
