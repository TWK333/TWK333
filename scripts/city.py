"""Render the 30 most recent days from GitHub's contribution calendar."""
import datetime as dt
import json
import math
import os
from pathlib import Path
import random
import sys
import urllib.request

from PIL import Image, ImageDraw, ImageFont

W, H = 480, 154
INK, GOLD, PEACH, MINT = '#151737', '#fff4cf', '#ff916d', '#80e5dc'


def calendar():
    query = """{user(login:"TWK333"){contributionsCollection{
        contributionCalendar{weeks{contributionDays{date contributionCount}}}
    }}}"""
    request = urllib.request.Request(
        'https://api.github.com/graphql', json.dumps({'query': query}).encode(),
        {'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get('errors'):
        raise RuntimeError(result['errors'])
    weeks = result['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    days = {dt.date.fromisoformat(d['date']): d['contributionCount']
            for week in weeks for d in week['contributionDays']}
    today = dt.datetime.now(dt.timezone.utc).date()
    end = min(today, max(days))
    if (today - end).days > 1:
        raise ValueError('Stale GitHub calendar')
    return [(date, days[date]) for date in
            (end - dt.timedelta(days=i) for i in reversed(range(30)))]


def box(draw, x, y, w, h, color):
    draw.rectangle((x, y, x+w-1, y+h-1), fill=color)


def skyline(days):
    rng = random.Random(333)
    city = Image.new('RGB', (W, H), INK)
    d = ImageDraw.Draw(city)
    for y in range(113):
        t = (y//3*3 / 112)**1.6
        d.line((0,y,W,y), tuple(round(a+(b-a)*t) for a,b in
                                 zip((21,20,61), (253,132,135))))
    for _ in range(155):
        d.point((rng.randrange(W),rng.randrange(84)), rng.choice([GOLD,'#8478b9','#b4a1dc']))
    for x,y in [(185,14),(241,45),(416,22),(42,59),(327,9)]:
        box(d,x-1,y,3,1,GOLD)
        box(d,x,y-2,1,5,GOLD)
    d.ellipse((351,13,382,44), GOLD)
    d.ellipse((360,9,386,37), '#261f50')
    for _ in range(24):
        x,y = rng.randrange(W),rng.randrange(43,86)
        for i in range(3):
            box(d,x+rng.randrange(20),y+i,rng.randrange(8,35),1,'#825999')
    for layer,color in enumerate(['#784f91','#493571']):
        for x in range(0,W,9):
            y = rng.randrange(64+layer*12,94)
            box(d,x,y,10,110-y,color)
            box(d,x+3,y-3,5,3,color)
    font = ImageFont.load_default(size=10)
    box(d,10,10,30,15,PEACH)
    d.text((16,12),'333',INK,font=font)
    d.text((46,12),'CONTRIBUTION CITY',GOLD,font=font)
    total = sum(n for _,n in days)
    d.text((11,30),f"{total} contribution{'s' if total != 1 else ''}   /   30 days",MINT,font=font)
    peak = max(1,max(n for _,n in days))
    for i,(day,n) in enumerate(days):
        x = 16*i+1
        height = 15 + round(36*math.sqrt(n/peak)) if n else 15
        y = 110-height
        box(d,x,y,14,height,INK)
        box(d,x+1,y+1,11,height-1,'#29244f')
        box(d,x+3,y-3,8,3,INK)
        box(d,x,y,14,1,PEACH if n else '#675891')
        if n:
            box(d,x+6,y-8,1,6,INK)
            box(d,x+6,y-9,1,2,PEACH)
            d.text((x+7,y-11),str(n),GOLD,font=font,anchor='mb')
        for row,wy in enumerate(range(y+4,109,5)):
            for col in range(3):
                lit = n and (row+col+day.day)%5 != 0
                box(d,x+2+col*4,wy,2,3,(GOLD if col==1 else PEACH) if lit else '#494174')
    box(d,0,110,W,2,'#a88cce')
    box(d,0,112,W,19,'#302651')
    for x in range(0,W,40):
        box(d,x,113,34,18,INK)
        for k in range(7):
            box(d,x+k,114+k,34-k*2,1,'#453669')
    box(d,0,131,W,1,'#8268aa')
    for i in [0,7,14,21,29]:
        x = min(460,max(20,i*16+8))
        box(d,i*16+7,131,2,4,MINT)
        d.text((x,138),days[i][0].strftime('%d %b'),GOLD,font=font,anchor='mt')
    return city


def train(frame, head):
    d = ImageDraw.Draw(frame)
    for car in range(4):
        x = head-55-car*56
        box(d,x+4,108,47,2,INK)
        box(d,x+8,96,30,2,'#66568f')
        box(d,x,99,55,9,PEACH)
        box(d,x+1,97,53,10,GOLD)
        box(d,x,99,55,6,INK)
        for j in range(7):
            a = x+2+j*7
            box(d,a,100,5,4,'#ffb673')
            box(d,a,100,5,1,GOLD)
            if j in (1,5):
                box(d,a,98,6,10,'#e55457')
                box(d,a+1,100,4,4,'#544377')
        box(d,x,106,55,2,'#ef554c')
        if car == 0:
            box(d,x+52,104,3,2,GOLD)


def render(days, folder):
    folder.mkdir(exist_ok=True, parents=True)
    base = skyline(days)
    frames = []
    for i in range(144):
        frame = base.copy()
        train(frame, i*5)
        frames.append(frame.resize((960,308),Image.Resampling.NEAREST))
    frames[80].save(folder/'city.png')
    frames[0].save(folder/'city.gif',save_all=True,append_images=frames[1:],
                   duration=60,loop=0,optimize=True)


if __name__ == '__main__':
    render(calendar(),Path(sys.argv[1]))
