import json,glob,subprocess,os,time,sys
URL='https://hub.devixpert.com/api/public/leads/5t-hYkLNwuFCP79izbOM647_AeuPSz1q'
A=os.environ['WP_USER']+':'+os.environ['WP_APP_PASSWORD'];W=os.environ['WP_URL']+'wp-json/wp/v2/'
GO='--go' in sys.argv
def post(path,d):
    for t in range(10):
        r=subprocess.run(['curl','-sS','-u',A,'-X','POST','-H','Content-Type: application/json','--data-binary','@-',W+path],input=json.dumps(d).encode(),capture_output=True).stdout
        try: return json.loads(r)
        except: time.sleep(40)
    raise SystemExit('fail '+path)
TB={'page':'pages','post':'posts','elementor_library':'elementor_library'}
for f in sorted(glob.glob('*-[12].json')):
    try: arr=json.load(open(f))
    except: continue
    if not isinstance(arr,list): continue
    for x in arr:
        s=x.get('meta',{}).get('_elementor_data')
        if not s or '"form"' not in s: continue
        ed=json.loads(s);n=0
        def walk(nodes):
            global n
            for e in nodes:
                if e.get('widgetType')=='form':
                    st=e['settings'];acts=st.get('submit_actions') or ['email']
                    if 'webhook' not in acts: acts=acts+['webhook']
                    st['submit_actions']=acts;st['webhooks']=URL;n+=1
                walk(e.get('elements',[]))
        walk(ed)
        if not n: continue
        json.dump(x,open(f'/home/user/wpsites_sessions/bp-towing/backup/webhooks/{x["type"]}-{x["id"]}.json','w'))
        print(x['id'],x['title']['raw'],n,'forms')
        if GO:
            r=post(f"{TB[x['type']]}/{x['id']}",{'meta':{'_elementor_data':json.dumps(ed)}});print('  saved',r.get('id'));time.sleep(4)
