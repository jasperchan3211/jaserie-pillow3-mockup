import json
r=json.load(open('/Users/jasper/.hermes/cache/scratch/shopee_reviews.json'))['24429115984']['comments']
def mask(u): u=u.rstrip('2'); return u[0]+'***'+u[-1]
def get(u):
    if u=='profsirvelan2': return [y for y in r if y['buyer_username']=='profsirvelan'][1]
    return [y for y in r if y['buyer_username']==u][0]
quotes=[
 ('terencekit',"Tested for 2 nights and so far so good. The neck support design helps with sleeping posture. So far the neck pain and back pain is reduced and it does help with promoting a good sleep.",1),
 ('khongjingzhou',"really really really comfortable to rest on this pillow. good",0),
 ('profsirvelan2',"Deep sleep function. Easy to relax. Now whole family is using it. High recommend it.",1),
 ('jeffrey_lee',"Tested few day can easily get in sleep and next day wake up neck feel relax",None),
 ('janetan303',"Good support for my neck, and shoulder pain. A pillow texture is comfortable.",None),
 ('vivianang1117',"Now when I wake up on midnight no need to find medicine for my headche... so happy that I was not regret for choose it.",None),
 ('teddyluvmilktea',"I sleep so well when i use it for the first day. Finally get a pillow that fit my head.",None),
]
IMG=''
def card(u,t,i):
    x=get(u); imgs=x['media']['image_url_list']
    ph=f'<img src="{imgs[i]}" alt="Photo from a verified buyer" loading="lazy" referrerpolicy="no-referrer">' if i is not None else ''
    return f'<figure class="rv{" nop" if i is None else ""}">{ph}<blockquote>"{t}"</blockquote><figcaption><span class="stars" aria-label="5 stars">★★★★★</span> {mask(u)} <em>Verified buyer</em></figcaption></figure>'
cards=''.join(card(u,t,i) for u,t,i in quotes[:3])
cards2=''.join(card(u,t,i) for u,t,i in quotes[3:])
mini_q=[('terencekit',"The neck support design helps with sleeping posture. So far the neck pain and back pain is reduced."),('jeffrey_lee',"Tested few day can easily get in sleep and next day wake up neck feel relax"),('janetan303',"Good support for my neck, and shoulder pain.")]
mini=''.join(f'<div class="mini"><span class="stars">★★★★★</span><p>"{t}"</p><small>{mask(u)}, verified buyer</small></div>' for u,t in mini_q)
wall_urls=[('terencekit',1),('harper9899',0),('drwong59',0),('kaffir',1),('stephanielow199',0),('matttex9410',0),('kangmf',0),('profsirvelan2',1)]
wall=[f'<img src="{get(u)["media"]["image_url_list"][i]}" alt="Customer photo of Pillow 3.0 from {mask(u)}" loading="lazy" referrerpolicy="no-referrer">' for u,i in wall_urls]
vid=get('khongjingzhou')
video_url=vid['media']['video_url_list'][0]
poster=vid['media']['image_url_list'][0]
bars=''.join(f'<div class="bar"><span>{s}★</span><i><b style="width:{p}%"></b></i><span>{c}</span></div>' for s,p,c in [(5,91,297),(4,5,17),(3,3,10),(2,0,0),(1,1,2)])
HERO_QUOTE="I sleep so well when i use it for the first day. Finally get a pillow that fit my head."
html=open('template.html').read()
for k,v in {'{{CARDS}}':cards,'{{CARDS2}}':cards2,'{{MINI}}':mini,'{{WALL}}':''.join(wall),'{{VIDEO}}':video_url,'{{POSTER}}':poster,'{{BARS}}':bars,'{{HERO_QUOTE}}':HERO_QUOTE,'{{HERO_WHO}}':mask('teddyluvmilktea')}.items(): html=html.replace(k,v)
open('index.html','w').write(html)
print(mini[:300])
