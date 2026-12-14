import json,os,base64,urllib.request,sys
H={'Authorization':'Basic '+base64.b64encode((os.environ['WP_USER']+':'+os.environ['WP_APP_PASSWORD']).encode()).decode(),'Content-Type':'application/json'}
W=os.environ['WP_URL']+'wp-json/wp/v2/'
M={x['id']:x for x in json.load(open('media.json'))}
GO='--go' in sys.argv
def img(i,alt=None):
    return {'id':i,'url':M[i]['source_url'],'alt':alt if alt is not None else M[i].get('alt_text',''),'source':'library','size':''}
def req(path,data=None):
    r=urllib.request.Request(W+path,data=json.dumps(data).encode() if data else None,method='POST' if data else 'GET',headers=H)
    return json.load(urllib.request.urlopen(r))
# element edits: (type,id) -> {elid: (key, fn)}
def swap(lst,mp):  # replace ids in gallery list
    out=[]
    for x in lst:
        n=mp.get(x['id'],x['id'])
        if n is None: continue
        out.append({'id':n,'url':M[n]['source_url']} if n!=x['id'] else x)
    return out
def swapc(lst,mp):
    out=[]
    for x in lst:
        n=mp.get(x['id'],x['id'])
        out.append({'id':n,'url':M[n]['source_url']} if n!=x['id'] else x)
    return out
E={('pages',4478):{'827e761':('background_slideshow_gallery',lambda v:swap(v,{4333:4603})),
                   '681e2bb':('image',lambda v:img(4542)),
                   '16753a7':('carousel',lambda v:swapc(v,{4097:4567,4096:4599}))},
   ('elementor_library',4486):{'430b227':('background_image',lambda v:img(4598))},
   ('pages',1075):{'ecb6f60':('image',lambda v:img(4604))},
   ('pages',1069):{'db9aa8d':('background_slideshow_gallery',lambda v:[{'id':i,'url':M[i]['source_url']} for i in (3153,3152,3151)])},
   ('pages',4580):{'76fdd28':('background_slideshow_gallery',lambda v:[{'id':i,'url':M[i]['source_url']} for i in (2434,2867,2866)]),
                   '8686a82':('image',lambda v:img(2281,'Junk car picked up by BP Towing for cash in Calgary'))}}
for (t,i),ch in E.items():
    d=json.load(open(f'el/{i}.json'));ed=json.loads(d['meta']['_elementor_data'])
    def walk(n):
        for e in n:
            if e['id'] in ch:
                k,f=ch[e['id']];e['settings'][k]=f(e['settings'][k]);print(t,i,e['id'],k,'->',json.dumps(e['settings'][k])[:160])
            walk(e.get('elements',[]))
    walk(ed)
    if GO: r=req(f'{t}/{i}',{'meta':{'_elementor_data':json.dumps(ed)}});print('  saved',r['id'])
FE={4332:4334,4425:2281,4088:4439,4390:4392,4280:4284,4417:4366,4402:4373,4622:4370,4617:4619,4590:4593,4430:4433,4437:4439,4447:4452,4465:4365}
for p,m in FE.items():
    print('post',p,'featured ->',m,M[m]['source_url'].split('uploads/')[1])
    if GO: req(f'posts/{p}',{'featured_media':m})
