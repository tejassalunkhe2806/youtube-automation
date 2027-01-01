from PIL import Image, ImageDraw
def plate(i,p):
    navy='#102238';mint='#66ffb7';paper='#ffeccd';orange='#f88a55';coffee='#754128'
    im=Image.new('RGB',(1440,2560),navy)
    d=ImageDraw.Draw(im)
    def box(x,y,w,h,c,r=0): d.rounded_rectangle((2*x,2*y,2*(x+w),2*(y+h)),2*r,c)
    def dot(x,y,r,c):d.ellipse(((x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2),fill=c)
    def poly(pts,c):d.polygon([(2*x,2*y) for x,y in pts],c)
    for x in range(24,720,44):
        for y in range(20,1280,44): dot(x,y,1,'#28415a')
    dot(344,492,212,'#1c394c')
    box(48,282,96,6,mint)
    def cup(x,y,c):
        box(x+36,y-37,58,66,c,30);box(x+40,y-24,40,40,'#1c394c',20)
        box(x-62,y-43,124,100,c,32);box(x-62,y-43,124,40,c)
        box(x-55,y-38,110,11,coffee,5);box(x-86,y+57,172,10,paper,5)
        for k in (-20,7,34):box(x+k,y-91,6,28,paper,3)
    if i==0:cup(237,466,paper);cup(440,466,orange)
    if i==1:
        poly([(268,394),(418,394),(398,550),(289,550)],paper)
        box(259,378,168,27,mint,7);box(268,365,150,21,mint,8)
        poly([(273,431),(412,431),(403,505),(282,505)],orange)
        dot(343,469,24,coffee);box(341,446,5,47,paper,2)
    if i==2:
        box(238,330,210,180,paper,12);box(249,341,188,158,'#69bdd2')
        dot(390,388,29,'#ffe388');poly([(249,465),(309,388),(394,499),(249,499)],mint)
        box(338,341,9,158,paper);box(249,417,188,9,paper);cup(320,489,orange)
    if i==3:
        box(225,346,238,180,mint,42);box(241,371,206,91,navy,14)
        box(338,371,12,91,mint);box(298,355,92,8,navy,3)
        for x in [266,422]:dot(x,492,15,orange)
        for x in [255,405]:box(x,517,26,31,paper,5)
        box(202,550,283,7,paper,3)
    if i==4:
        box(229,367,234,159,paper,11);box(239,377,214,138,navy,7)
        dot(346,425,27,orange);box(293,459,106,42,mint,20);box(205,526,282,15,orange,7)
    if i==5:
        for k in range(4):
            x=214+k*65
            box(x,505-38*k,49,44+38*k,[paper,orange,mint,paper][k],7)
        box(197,552,298,6,mint,3)
    im.resize((720,1280),Image.Resampling.LANCZOS).save(p)
