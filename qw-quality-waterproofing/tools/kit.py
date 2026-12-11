"""Global Colors / Fonts / theme style for the Elementor Default Kit (post 5). Run: python3 kit.py  (writes through MCP so kit CSS regenerates)."""
import json, subprocess, os
def px(v,u='px'): return {'unit':u,'size':v,'sizes':[]}
def dims(t,r=None,b=None,l=None,u='px'):
    r=t if r is None else r; b=t if b is None else b; l=r if l is None else l
    return {'unit':u,'top':str(t),'right':str(r),'bottom':str(b),'left':str(l),'isLinked':len({t,r,b,l})==1}
def typo(_id,title,fam,w,size,lh=None,ls=None,tr=None,tsize=None,msize=None,lhu='em'):
    t={'_id':_id,'title':title,'typography_typography':'custom','typography_font_family':fam,'typography_font_weight':str(w)}
    if size: t['typography_font_size']=px(size)
    if lh is not None: t['typography_line_height']=px(lh,lhu)
    if ls is not None: t['typography_letter_spacing']=px(ls)
    if tr: t['typography_text_transform']=tr
    if tsize: t['typography_font_size_tablet']=px(tsize)
    if msize: t['typography_font_size_mobile']=px(msize)
    return t
C=lambda i,t,c:{'_id':i,'title':t,'color':c}
HF,BF,SF='Sora','DM Sans','Cinzel'
INK,GOLD,TEXT,BLUE='#0E1420','#C9A24B','#4B5565','#2B5EA7'
S={
 'system_colors':[C('primary','Ink (Primary)',INK),C('secondary','Gold (Secondary)',GOLD),C('text','Body Text',TEXT),C('accent','Steel Blue (Accent)',BLUE)],
 'custom_colors':[C('qwink2','Ink Card','#161E2D'),C('qwgoldlt','Gold Light','#E8CC84'),C('qwgolddk','Gold Dark (text on light, AA)','#86651C'),C('qwbluedk','Blue Dark','#1C3F74'),
                  C('qwcream','Cream BG','#F7F4EC'),C('qwlight','Light BG','#EEF2F7'),C('qwwhite','White','#FFFFFF'),C('qwborder','Border','#E3E6EC'),C('qwmuted','Muted (on dark)','#A9B3C4'),C('qwline','Line (on dark)','#2A3448')],
 'system_typography':[typo('primary','Headings',HF,700,None),typo('secondary','Subheadings',HF,600,20,1.3),typo('text','Body',BF,400,17,1.7),typo('accent','Buttons',HF,600,15,1.2)],
 'custom_typography':[
  typo('qwh1','Hero H1',HF,700,58,1.08,-1.5,None,44,33),
  typo('qwh2','Section Title (H2)',HF,700,42,1.15,-1,None,34,27),
  typo('qwh3','Card Title (H3)',HF,600,21,1.3,-0.3,None,20,19),
  typo('qweye','Eyebrow (serif)',SF,700,14,1.5,3,'uppercase',None,12),
  typo('qwtag','Tagline (serif)',SF,600,22,1.45,1,'uppercase',19,16),
  typo('qwbody','Body',BF,400,17,1.7,None,None,None,16),
  typo('qwlead','Lead',BF,400,19,1.65,None,None,18,17),
  typo('qwsmall','Small',BF,400,14,1.6),
  typo('qwbtn','Button',HF,600,15,1.2,0.3),
  typo('qwstat','Stat Number',HF,700,46,1,None,None,40,34),
  typo('qwnav','Nav',HF,500,15,1.2),
 ],
 'default_generic_fonts':'Sans-serif',
 'body_color':TEXT,'body_typography_typography':'custom','body_typography_font_family':BF,'body_typography_font_size':px(17),'body_typography_font_weight':'400','body_typography_line_height':px(1.7,'em'),
 'link_normal_color':BLUE,'link_hover_color':'#86651C',
 **{f'h{i}_color':INK for i in range(1,7)},
 **{k:v for i in range(1,7) for k,v in ((f'h{i}_typography_typography','custom'),(f'h{i}_typography_font_family',HF),(f'h{i}_typography_font_weight','700' if i<3 else '600'))},
 'button_typography_typography':'custom','button_typography_font_family':HF,'button_typography_font_weight':'600','button_typography_font_size':px(15),
 'button_text_color':INK,'button_background_color':GOLD,'button_hover_text_color':INK,'button_hover_background_color':'#E8CC84',
 'button_border_radius':dims(4),'button_padding':dims(16,28),
 'form_label_typography_typography':'custom','form_label_typography_font_family':HF,'form_label_typography_font_weight':'600','form_label_typography_font_size':px(13),'form_label_color':INK,
 'form_field_typography_typography':'custom','form_field_typography_font_family':BF,'form_field_typography_font_size':px(15),
 'form_field_text_color':INK,'form_field_background_color':'#FFFFFF','form_field_border_border':'solid','form_field_border_width':dims(1),'form_field_border_color':'#D7DCE4','form_field_border_radius':dims(4),
 'form_field_focus_border_color':GOLD,
 'container_width':px(1440),'container_padding':dims(0,20),'space_between_widgets':{'column':'16','row':'16','isLinked':True,'unit':'px'},
 'page_title_selector':'h1.entry-title','viewport_tablet':1024,'viewport_mobile':767,
 'custom_css':'''/* Quality Waterproofing – global helpers (Site Settings > Custom CSS) */
/* Highlighted words inside headings: <span class="qw-hl">…</span> */
.qw-hl{color:#A9822F}
.qw-dark .qw-hl{color:#D9B661}
.qw-dark .qw-light .qw-hl{color:#A9822F}
.qw-light .qw-hl{color:#86651C}  /* small headings inside light cards need the darker gold for AA contrast */
/* Home review carousel – Site Reviews list turned into a scroll-snap slider (stays dynamic: newly approved reviews appear automatically) */
.qw-rv-carousel .glsr-reviews{display:flex;gap:24px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none;padding:6px 2px 18px}
.qw-rv-carousel .glsr-reviews::-webkit-scrollbar{display:none}
.qw-rv-carousel .glsr-review{flex:0 0 calc((100% - 48px)/3);scroll-snap-align:start;background:#fff;border:1px solid #E3E6EC;border-top:4px solid #C9A24B;border-radius:6px;padding:26px 26px 22px;box-shadow:0 14px 34px rgba(14,20,32,.07);margin:0!important;
  display:grid!important;grid-template-columns:40px 1fr;grid-template-rows:auto auto auto 1fr auto;grid-template-areas:none!important;column-gap:12px;row-gap:10px;align-items:start}
.qw-rv-carousel .glsr-review>*{margin:0!important}
.qw-rv-carousel .glsr-review-title{grid-area:1/1/2/3!important}
.qw-rv-carousel .glsr-review-rating{grid-area:2/1/3/3!important}
.qw-rv-carousel .glsr-review-date{grid-area:3/1/4/3!important}
.qw-rv-carousel .glsr-review-content{grid-area:4/1/5/3!important}
.qw-rv-carousel .glsr-review-avatar{grid-area:5/1/6/2!important}
.qw-rv-carousel .glsr-review-author{grid-area:5/2/6/3!important;align-self:center;font-weight:600;color:#0E1420}
.qw-rv-carousel .glsr-review-rating,.qw-rv-carousel .glsr-star-rating{justify-content:flex-start!important;text-align:left}
.qw-rv-carousel .glsr-review-title h4{font-family:Sora,sans-serif;font-size:19px;line-height:1.3;margin:0;color:#0E1420}
.qw-rv-carousel .glsr-review-date{font-size:14px;color:#4B5565}
.qw-rv-carousel .glsr-review-content p{margin:0}
@media(max-width:1024px){.qw-rv-carousel .glsr-review{flex-basis:calc((100% - 24px)/2)}}
@media(max-width:767px){.qw-rv-carousel .glsr-reviews{gap:16px}.qw-rv-carousel .glsr-review{flex-basis:88%;padding:22px}}
.qw-rv-nav{display:flex;align-items:center;justify-content:center;gap:16px;margin-top:6px}
.qw-rv-nav button{width:44px;height:44px;border-radius:50%;border:1.5px solid #0E1420;background:#fff;color:#0E1420;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0;transition:background .2s,color .2s}
.qw-rv-nav button:hover,.qw-rv-nav button:focus-visible{background:#0E1420;color:#fff}
.qw-rv-dots{display:flex;gap:8px}
.qw-rv-dots button{width:10px;height:10px;min-width:10px;border:0;padding:0;border-radius:5px;background:#D7DCE4;transition:width .25s,background .25s}
.qw-rv-dots button[aria-current="true"]{width:26px;background:#C9A24B}
/* 404 page (Theme Builder) – remove Astra's boxed wrapper */
.error404 .site-content .ast-container{max-width:100%;padding-left:0!important;padding-right:0!important;display:block}
.error404 #primary{margin:0;padding:0;width:100%}
.qw-hl-ink{color:#1C3F74}
/* Hero form card sits above the video */
.qw-hero .elementor-background-video-container{opacity:.9}
/* Smooth lift on light cards */
.qw-light{transition:transform .35s ease,box-shadow .35s ease}
.qw-light:hover{transform:translateY(-4px)}
@media (prefers-reduced-motion:reduce){.qw-light,.qw-light:hover{transition:none;transform:none}}
/* Site Reviews form button – match the gold site buttons */
.glsr-review-form .glsr-button{background:#C9A24B;color:#0E1420;border:0;border-radius:4px;padding:14px 26px;font-family:Sora,sans-serif;font-weight:600}
.glsr-review-form .glsr-button:hover{background:#E8CC84;color:#0E1420}
''',
 'site_name':'Quality Waterproofing','site_description':'Basement Waterproofing & Foundation Repair in Toronto & the GTA',
}
if __name__=='__main__':
    r=subprocess.run([os.path.dirname(os.path.abspath(__file__))+'/mcp.sh','elementor/update-page-settings',json.dumps({'post_id':5,'settings':S})],capture_output=True,text=True)
    print(r.stdout[:500],r.stderr[:300])
