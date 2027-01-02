#!/usr/bin/env python3
"""Universal Infinitle network redesign transformer (GitHub Actions Pages build step).
Applies the approved white square-tile design + shared Ghost logo to any of the
19 Infinitle network sites while preserving all URLs, SEO, GA4, Web3Forms, AR RTL,
interactive directory scripts, and real content.
"""
import html, os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mea_i18n import EXTRA_COUNTRY_LANGS, LANG_META, UI_EXTRA, NL_EXTRA, TOPICS_I18N, STRINGS, COUNTRY_NAMES_EXTRA, HUB_COPY

E = html.escape
ROOT = os.getcwd()
CSS_PATH = os.path.join(ROOT, ".github", "scripts", "infinitle_design.css")
CSS = open(CSS_PATH, encoding="utf-8").read()

WEB3_KEY = "cd554eef-a021-4449-85c1-b8b4f5ebd660"

EXTRA_CSS = """
/* Ghost logo (Perez) — black/silver/white, light float animation */
@keyframes ghostFloat{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-3px) rotate(2deg)}}
.brand-logo,.iaw-logo-svg,.ghost-logo,.brand img[src*="logo.svg"],.brand img[src*="ghost"],img[src*="mark.svg"]{animation:ghostFloat 3.2s ease-in-out infinite;will-change:transform}
.brand-logo{display:none!important}
.ghost-logo{width:44px!important;height:36px!important;object-fit:cover;border-radius:10px;background:#000;flex:none}
@media (prefers-reduced-motion:reduce){.brand-logo,.iaw-logo-svg,.ghost-logo,.brand img{animation:none!important}}

.nl-sec{padding:40px 0;background:var(--accent-soft,#F4F7FA);border-top:1px solid var(--line,#E6E8EC);border-bottom:1px solid var(--line,#E6E8EC)}
.nl-box{background:#fff;border:1px solid var(--line,#E6E8EC);border-top:3px solid var(--accent);border-radius:14px;padding:24px 26px;display:grid;grid-template-columns:1.1fr 1fr;gap:22px;align-items:center}
.nl-box h2{margin:4px 0 8px;font-size:clamp(20px,2.6vw,26px);line-height:1.25}
.nl-box p{margin:0;color:var(--muted,#525A66);font-size:14.5px;line-height:1.55}
.nl-form{display:flex;flex-direction:column;gap:9px}
.nl-row{display:flex;gap:8px}
.nl-row input[type=email]{flex:1;min-width:0;padding:10px 14px;border:1px solid #CBD2DC;border-radius:999px;font:inherit;font-size:14.5px;background:#fff;color:#111827}
.nl-row button{padding:10px 20px;border:0;border-radius:999px;background:var(--accent);color:#fff;font:inherit;font-weight:700;font-size:14px;cursor:pointer;white-space:nowrap}
.nl-row button:hover{filter:brightness(1.07)}
.nl-consent{display:flex;align-items:flex-start;gap:8px;font-size:12.5px;color:var(--muted,#525A66);line-height:1.45}
.nl-consent input{margin-top:3px;flex:none}
.nl-status{font-size:13px;min-height:18px;color:var(--accent-ink,var(--accent));font-weight:600}
.nl-honey{position:absolute;left:-9999px;opacity:0;pointer-events:none;height:0;overflow:hidden}
.f-nl{margin:18px 0;padding:16px 18px;border:1px solid var(--line,#E6E8EC);border-radius:12px;background:#FAFBFC;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px}
.f-nl-copy{font-size:13.5px;color:var(--muted,#525A66);max-width:420px}
.f-nl-copy strong{color:var(--ink,#111827);display:block;font-size:14.5px;margin-bottom:2px}
.f-nl form{display:flex;flex-wrap:wrap;align-items:center;gap:8px;flex:1;justify-content:flex-end}
.f-nl input[type=email]{padding:8px 13px;border:1px solid #CBD2DC;border-radius:999px;font:inherit;font-size:13.5px;min-width:210px;background:#fff;color:#111827}
.f-nl button{padding:8px 16px;border:0;border-radius:999px;background:var(--accent);color:#fff;font:inherit;font-weight:700;font-size:13px;cursor:pointer}
.f-nl .nl-consent{flex-basis:100%;font-size:11.5px;justify-content:flex-end}
.f-nl .nl-status{flex-basis:100%;text-align:end;font-size:12px}
.data-callout{margin:18px 0 0;padding:16px 20px;background:#fff;border:1px solid var(--line,#E6E8EC);border-inline-start:4px solid var(--accent);border-radius:12px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px}
.data-callout strong{display:block;font-size:15.5px;color:var(--ink,#111827);margin-bottom:2px}
.data-callout span{font-size:13.5px;color:var(--muted,#525A66)}
.data-callout a{display:inline-flex;align-items:center;padding:9px 18px;border-radius:999px;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;font-size:13.5px;white-space:nowrap}
.data-callout a:hover{filter:brightness(1.07)}
.data-hero{padding:34px 0 24px;background:var(--accent-soft,#F4F7FA);border-bottom:1px solid var(--line,#E6E8EC)}
.data-hero h1{margin:8px 0 10px;font-size:clamp(26px,3.8vw,40px);line-height:1.18}
.data-hero .lead{max-width:760px;color:var(--muted,#4B5563);margin:0 0 14px;font-size:16px;line-height:1.55}
.data-meta{display:flex;flex-wrap:wrap;gap:10px;font-size:13px;color:var(--muted,#4B5563)}
.data-meta span{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:999px;padding:4px 12px}
.data-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:22px 0}
.data-kpi{background:#fff;border:1px solid var(--line,#E6E8EC);border-top:3px solid var(--accent);border-radius:12px;padding:14px 16px}
.data-kpi b{display:block;font-size:clamp(20px,2.4vw,28px);color:var(--ink,#111827)}
.data-kpi span{font-size:12.5px;color:var(--muted,#525A66)}
.data-tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:16px 0 12px}
.data-tools input[type=search]{padding:9px 14px;border:1px solid #CBD2DC;border-radius:999px;font:inherit;font-size:14px;min-width:240px;max-width:100%}
.data-count{font-size:13px;color:var(--muted,#525A66)}
.data-table-wrap{overflow-x:auto;border:1px solid var(--line,#E6E8EC);border-radius:12px;background:#fff}
.data-table{width:100%;border-collapse:collapse;font-size:14px;text-align:start}
.data-table th,.data-table td{padding:11px 13px;border-bottom:1px solid var(--line,#E6E8EC);vertical-align:top}
.data-table thead th{background:#F8FAFC;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--ink,#111827);white-space:nowrap;user-select:none}
.data-table thead th[data-sort]{cursor:pointer}
.data-table thead th[data-sort]:hover{color:var(--accent)}
.data-table thead th[aria-sort="ascending"]::after{content:" ▲";color:var(--accent)}
.data-table thead th[aria-sort="descending"]::after{content:" ▼";color:var(--accent)}
.data-table tbody tr:hover{background:#FAFBFC}
.data-table tbody tr:last-child td{border-bottom:0}
.data-table a{color:var(--accent-ink,var(--accent));font-weight:600;text-decoration:none}
.data-table a:hover{text-decoration:underline}
.data-grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:28px 0}
.data-card{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:12px;padding:20px 22px}
.data-card h2{margin:0 0 10px;font-size:18px}
.data-card p,.data-card li{font-size:14px;color:var(--muted,#4B5563);line-height:1.6}
.data-card ul{margin:0;padding-inline-start:18px}
.data-card a{color:var(--accent-ink,var(--accent))}
@media(max-width:820px){.nl-box,.data-grid2{grid-template-columns:1fr}.data-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.nl-row{flex-direction:column}.f-nl form{justify-content:flex-start}.f-nl .nl-consent,.f-nl .nl-status{justify-content:flex-start;text-align:start}}

.f-founder{margin:18px 0 0;padding:16px 18px;border:1px solid var(--line,#E6E8EC);border-radius:12px;background:#FAFBFC;display:flex;align-items:center;gap:16px}
.f-founder picture{flex:none}
.f-founder img{width:76px;height:76px;border-radius:14px;object-fit:cover;border:1px solid var(--line,#E6E8EC);display:block}
.f-founder-body{min-width:0}
.f-founder-eyebrow{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent-ink,var(--accent));margin:0 0 3px}
.f-founder-name{font-size:15.5px;font-weight:700;color:var(--ink,#111827);margin:0 0 2px;line-height:1.3}
.f-founder-role{font-size:13px;font-weight:600;color:var(--muted,#525A66);margin:0 0 5px}
.f-founder-bio{font-size:13px;color:var(--muted,#525A66);margin:0 0 4px;line-height:1.5}
.f-founder-team{font-size:12.5px;color:var(--muted,#525A66);margin:0;font-style:italic}
.founder-about{margin:28px 0 0;padding:24px;border:1px solid var(--line,#E6E8EC);border-top:3px solid var(--accent);border-radius:14px;background:#fff;display:flex;align-items:center;gap:22px}
.founder-about picture{flex:none}
.founder-about img{width:120px;height:120px;border-radius:18px;object-fit:cover;border:1px solid var(--line,#E6E8EC);display:block}
@media(max-width:600px){.f-founder,.founder-about{flex-direction:column;align-items:flex-start}.founder-about img{width:96px;height:96px}}

.f-stats{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 10px;margin:14px 0 0;padding:10px 14px;border:1px solid var(--line,#E6E8EC);border-radius:10px;background:#FAFBFC;color:var(--muted,#525A66);font-size:12.5px;line-height:1.5;text-align:center}
.f-stats[hidden]{display:none}
.f-stats strong{color:var(--ink,#111827);font-weight:600;font-variant-numeric:tabular-nums}
.f-stats .f-stats-dot{width:7px;height:7px;border-radius:50%;background:var(--accent,#0D9488);flex:none;display:inline-block}

.langs{display:inline-flex;align-items:center;gap:4px;flex-wrap:wrap;flex:none}
.langs a{display:inline-flex;align-items:center;height:30px;padding:0 9px;border:1px solid var(--line-strong,#D5D9DF);border-radius:999px;font-size:12.5px;font-weight:600;white-space:nowrap;color:#2B3138;background:#fff;text-decoration:none}
.langs a:hover{border-color:var(--accent);color:var(--accent)}
.langs a[aria-current="page"]{background:var(--accent);border-color:var(--accent);color:#fff}
@media(max-width:720px){.hd{flex-wrap:wrap;padding-block:8px;row-gap:6px}.langs{order:3;width:100%;justify-content:flex-start}}
"""

NET_STATS_JS = r"""<script>
(function(){
  if(window.__infStatsBound)return;window.__infStatsBound=true;
  var els=document.querySelectorAll('[data-inf-stats]');
  if(!els.length||!window.fetch)return;
  var d=new Date().toISOString().slice(0,10);
  var lang=(document.documentElement.lang||'en').toLowerCase().split('-')[0];
  var M={
    en:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
    ar:['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'],
    fr:['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.'],
    tr:['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'],
    ckb:['کانوونی دووەم','شوبات','ئازار','نیسان','ئایار','حوزەیران','تەممووز','ئاب','ئەیلوول','تشرینی یەکەم','تشرینی دووەم','کانوونی یەکەم']
  };
  function fmtNum(n,l){
    var loc=(l==='fr')?'fr-FR':(l==='tr')?'tr-TR':'en-US';
    try{return new Intl.NumberFormat(loc).format(n);}catch(e){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,',');}
  }
  function fmtDate(iso,l){
    var p=(iso||'').split('-');
    if(p.length!==3)return iso||'';
    var y=p[0],m=parseInt(p[1],10)-1,day=parseInt(p[2],10);
    var ms=M[l]||M.en;
    if(m<0||m>11||isNaN(day))return iso;
    return day+' '+ms[m]+' '+y;
  }
  function buildText(pv,vs,upd,l){
    var p=fmtNum(pv,l),v=fmtNum(vs,l),dt=fmtDate(upd,l);
    if(l==='ar')return 'شبكة Infinitle · <strong>'+p+'</strong> مشاهدة صفحة · <strong>'+v+'</strong> زيارة · تحديث '+dt;
    if(l==='fr')return 'Réseau Infinitle · <strong>'+p+'</strong> pages vues · <strong>'+v+'</strong> visites · mis à jour le '+dt;
    if(l==='tr')return 'Infinitle ağı · <strong>'+p+'</strong> sayfa görüntüleme · <strong>'+v+'</strong> ziyaret · güncelleme '+dt;
    if(l==='ckb')return 'تۆڕی Infinitle · <strong>'+p+'</strong> بینینی پەڕە · <strong>'+v+'</strong> سەردان · نوێکراوە '+dt;
    return 'Infinitle network · <strong>'+p+'</strong> page views · <strong>'+v+'</strong> visits · updated '+dt;
  }
  fetch('https://infinitle.com/assets/network-stats.json?d='+encodeURIComponent(d))
    .then(function(r){if(!r.ok)throw 0;return r.json();})
    .then(function(data){
      if(!data||!data.total||typeof data.total.pageviews!=='number'||typeof data.total.visits!=='number')return;
      var h='<span class="f-stats-dot" aria-hidden="true"></span><span>'+buildText(data.total.pageviews,data.total.visits,data.updated,lang)+'</span>';
      var rtl=(lang==='ar'||lang==='ckb');
      els.forEach(function(el){
        el.setAttribute('dir',rtl?'rtl':'ltr');
        el.innerHTML=h;
        el.hidden=false;
      });
    })
    .catch(function(){});
})();
</script>
"""

NL_SUBMIT_JS = """<script>
(function(){
  if(window.__infNlBound)return;window.__infNlBound=true;
  document.querySelectorAll('form[data-inf-nl]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var st=f.querySelector('.nl-status');
      var ar=/^ar\b/i.test(document.documentElement.lang||'');
      if(!f.checkValidity()){f.reportValidity();return;}
      var btn=f.querySelector('button[type=submit]');if(btn)btn.disabled=true;
      if(st)st.textContent=ar?'جارٍ التسجيل…':'Subscribing…';
      fetch('https://api.web3forms.com/submit',{method:'POST',body:new FormData(f)})
        .then(function(r){return r.json();})
        .then(function(d){
          if(d&&d.success){
            f.reset();
            if(st)st.textContent=ar?'تم تسجيلك في النشرة البريدية لشبكة Infinitle.':'Subscribed to the Infinitle network newsletter.';
          }else{
            if(st)st.textContent=ar?'تعذّر الإرسال، يرجى المحاولة لاحقاً.':'Could not subscribe right now. Please try again.';
          }
        })
        .catch(function(){if(st)st.textContent=ar?'تعذّر الاتصال، يرجى المحاولة لاحقاً.':'Connection error. Please try again.';})
        .finally(function(){if(btn)btn.disabled=false;});
    });
  });
})();
</script>
"""

def build_newsletter_section(domain, lang):
    if lang in NL_EXTRA:
        nx = NL_EXTRA[lang]
        return (
            f'<section class="nl-sec" id="newsletter">\n<div class="wrap">\n<div class="nl-box">\n'
            f'<div><p class="eyebrow">{E(nx["ey"])}</p><h2>{E(nx["h2"])}</h2><p>{E(nx["p"].format(domain=domain))}</p></div>\n'
            f'<form class="nl-form" method="POST" action="https://api.web3forms.com/submit" data-inf-nl="1">\n'
            f'<input type="hidden" name="access_key" value="{WEB3_KEY}">\n'
            f'<input type="hidden" name="subject" value="Newsletter signup – {E(domain)}">\n'
            f'<input type="hidden" name="from_name" value="Infinitle Newsletter">\n'
            f'<input type="hidden" name="source_site" value="{E(domain)}">\n'
            f'<input type="hidden" name="language" value="{lang}">\n'
            f'<div class="nl-honey" aria-hidden="true"><label>Website <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>\n'
            f'<label class="inf-not-robot" style="display:flex;gap:8px;align-items:center;font-size:14px;margin:10px 0;cursor:pointer"><input type="checkbox" name="not_robot" value="yes" required> <span>I\'m not a robot</span></label><div class="h-captcha" data-captcha="true"></div>\n'
            f'<div class="nl-row"><input type="email" name="email" required autocomplete="email" placeholder="{E(nx["ph"])}" aria-label="{E(nx["ph"])}"><button type="submit">{E(nx["btn"])}</button></div>\n'
            f'<label class="nl-consent"><input type="checkbox" name="consent" value="yes" required><span>{E(nx["consent"])}</span></label>\n'
            f'<div class="nl-status" role="status" aria-live="polite"></div>\n'
            f'</form>\n</div>\n</div>\n</section>\n'
        )
    ar = (lang == "ar")
    ey = "النشرة البريدية الموحّدة" if ar else "Infinitle Network Newsletter"
    h2 = "اشترك في ملخص شبكة Infinitle" if ar else "Get the shared Infinitle briefing"
    p = (
        f"تحديثات أسبوعية موثّقة من {domain} وبقية مواقع شبكة Infinitle الـ 19: بيانات جديدة، أدلة محدّثة، وأبرز التحولات في الإمارات."
        if ar else
        f"Verified updates from {domain} and all 19 Infinitle network publications: new datasets, updated guides, and key regional shifts."
    )
    ph = "أدخل بريدك الإلكتروني" if ar else "Your email address"
    btn = "اشترك" if ar else "Subscribe"
    consent = (
        "أوافق على استلام النشرة البريدية لشبكة Infinitle ويمكنني إلغاء الاشتراك في أي وقت."
        if ar else
        "I agree to receive the Infinitle network newsletter and can unsubscribe anytime."
    )
    return (
        f'<section class="nl-sec" id="newsletter">\n<div class="wrap">\n<div class="nl-box">\n'
        f'<div><p class="eyebrow">{ey}</p><h2>{h2}</h2><p>{E(p)}</p></div>\n'
        f'<form class="nl-form" method="POST" action="https://api.web3forms.com/submit" data-inf-nl="1">\n'
        f'<input type="hidden" name="access_key" value="{WEB3_KEY}">\n'
        f'<input type="hidden" name="subject" value="Newsletter signup – {E(domain)}">\n'
        f'<input type="hidden" name="from_name" value="Infinitle Newsletter">\n'
        f'<input type="hidden" name="source_site" value="{E(domain)}">\n'
        f'<input type="hidden" name="language" value="{lang}">\n'
        f'<div class="nl-honey" aria-hidden="true"><label>Website <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>\n'
        f'<label class="inf-not-robot" style="display:flex;gap:8px;align-items:center;font-size:14px;margin:10px 0;cursor:pointer"><input type="checkbox" name="not_robot" value="yes" required> <span>I\'m not a robot</span></label><div class="h-captcha" data-captcha="true"></div>\n'
        f'<div class="nl-row"><input type="email" name="email" required autocomplete="email" placeholder="{ph}" aria-label="{ph}"><button type="submit">{btn}</button></div>\n'
        f'<label class="nl-consent"><input type="checkbox" name="consent" value="yes" required><span>{consent}</span></label>\n'
        f'<div class="nl-status" role="status" aria-live="polite"></div>\n'
        f'</form>\n</div>\n</div>\n</section>\n'
    )

FOUNDER_COPY = {
    "en": {
        "eyebrow": "Founder & Team",
        "name": "Charles Damien",
        "role": "CEO & Founder · Infinitle",
        "bio": "Serial entrepreneur · Philosophy & finance background · 48 years old.",
        "team": "Team: to be announced after the pre-seed round.",
        "alt": "Charles Damien — CEO & Founder, Infinitle",
        "dir": "ltr",
    },
    "ar": {
        "eyebrow": "المؤسس والفريق",
        "name": "Charles Damien",
        "role": "الرئيس التنفيذي والمؤسس · Infinitle",
        "bio": "رائد أعمال متسلسل · خلفية في الفلسفة والمالية · 48 عاماً.",
        "team": "الفريق: سيتم الإعلان عنه بعد جولة التمويل التمهيدي (Pre-seed).",
        "alt": "Charles Damien — الرئيس التنفيذي والمؤسس، Infinitle",
        "dir": "rtl",
    },
    "fr": {
        "eyebrow": "Fondateur et équipe",
        "name": "Charles Damien",
        "role": "PDG et Fondateur · Infinitle",
        "bio": "Entrepreneur en série · Parcours en philosophie et finance · 48 ans.",
        "team": "Équipe : à annoncer après la levée de fonds pré-amorçage (pre-seed).",
        "alt": "Charles Damien — PDG et Fondateur, Infinitle",
        "dir": "ltr",
    },
    "tr": {
        "eyebrow": "Kurucu ve Ekip",
        "name": "Charles Damien",
        "role": "CEO ve Kurucu · Infinitle",
        "bio": "Seri girişimci · Felsefe ve finans geçmişi · 48 yaşında.",
        "team": "Ekip: ön tohum (pre-seed) yatırım turunun ardından duyurulacaktır.",
        "alt": "Charles Damien — CEO ve Kurucu, Infinitle",
        "dir": "ltr",
    },
    "ckb": {
        "eyebrow": "دامەزرێنەر و تیم",
        "name": "Charles Damien",
        "role": "بەڕێوەبەری جێبەجێکار و دامەزرێنەر · Infinitle",
        "bio": "خاوەنکارێکی زنجیرەیی · پاشخانی فەلسەفە و دارایی · 48 ساڵان.",
        "team": "تیم: دوای قۆناغی وەبەرهێنانی پێش-تۆو (pre-seed) ڕادەگەیەنرێت.",
        "alt": "Charles Damien — بەڕێوەبەری جێبەجێکار و دامەزرێنەر، Infinitle",
        "dir": "rtl",
    },
}

def build_founder_block(lang, variant="footer"):
    c = FOUNDER_COPY.get(lang, FOUNDER_COPY["en"])
    cls = "founder-about" if variant == "about" else "f-founder"
    sz = 120 if variant == "about" else 76
    pic = (
        "<picture>"
        f'<source type="image/webp" srcset="https://infinitle.com/assets/team/charles-damien-320.webp 320w, https://infinitle.com/assets/team/charles-damien-640.webp 640w" sizes="{sz}px">'
        f'<img src="https://infinitle.com/assets/team/charles-damien-320.jpg" srcset="https://infinitle.com/assets/team/charles-damien-320.jpg 320w, https://infinitle.com/assets/team/charles-damien-640.jpg 640w" sizes="{sz}px" alt="{E(c['alt'])}" width="{sz}" height="{sz}" loading="lazy" decoding="async">'
        "</picture>"
    )
    inner = (
        f'<div class="{cls}" dir="{c['dir']}">\n'
        f'{pic}\n'
        '<div class="f-founder-body">\n'
        f'<div class="f-founder-eyebrow">{E(c["eyebrow"])}</div>\n'
        f'<div class="f-founder-name">{E(c["name"])}</div>\n'
        f'<div class="f-founder-role">{E(c["role"])}</div>\n'
        f'<p class="f-founder-bio">{E(c["bio"])}</p>\n'
        f'<p class="f-founder-team">{E(c["team"])}</p>\n'
        '</div>\n</div>\n'
    )
    if variant == "about":
        return f'<section class="section" id="founder"><div class="wrap">{inner}</div></section>\n'
    return inner

def build_footer_newsletter(domain, lang):
    if lang in NL_EXTRA:
        nx = NL_EXTRA[lang]
        return (
            f'<div class="f-nl">\n'
            f'<div class="f-nl-copy"><strong>{E(nx["f_t1"])}</strong><span>{E(nx["f_t2"])}</span></div>\n'
            f'<form method="POST" action="https://api.web3forms.com/submit" data-inf-nl="1">\n'
            f'<input type="hidden" name="access_key" value="{WEB3_KEY}">\n'
            f'<input type="hidden" name="subject" value="Newsletter signup – {E(domain)}">\n'
            f'<input type="hidden" name="from_name" value="Infinitle Newsletter">\n'
            f'<input type="hidden" name="source_site" value="{E(domain)}">\n'
            f'<input type="hidden" name="language" value="{lang}">\n'
            f'<div class="nl-honey" aria-hidden="true"><label>Website <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>\n'
            f'<label class="inf-not-robot" style="display:flex;gap:8px;align-items:center;font-size:14px;margin:10px 0;cursor:pointer"><input type="checkbox" name="not_robot" value="yes" required> <span>I\'m not a robot</span></label><div class="h-captcha" data-captcha="true"></div>\n'
            f'<input type="email" name="email" required autocomplete="email" placeholder="{E(nx["f_ph"])}" aria-label="{E(nx["f_ph"])}">\n'
            f'<button type="submit">{E(nx["f_btn"])}</button>\n'
            f'<label class="nl-consent"><input type="checkbox" name="consent" value="yes" required><span>{E(nx["f_consent"])}</span></label>\n'
            f'<div class="nl-status" role="status" aria-live="polite"></div>\n'
            f'</form>\n</div>\n'
        )
    ar = (lang == "ar")
    t1 = "النشرة البريدية لشبكة Infinitle" if ar else "Infinitle Network Newsletter"
    t2 = "نشرة موحّدة عبر جميع مواقع شبكة Infinitle الـ 19 (17 دليلاً متخصصاً + middleeastagent.com + westasia.ai): بيانات جديدة وأدلة محدثة وأبرز التحولات — بلا رسائل مزعجة." if ar else "One shared briefing across all 19 Infinitle network publications (17 specialist guides + middleeastagent.com + westasia.ai): new datasets, updated guides, and key shifts — zero spam."
    ph = "بريدك الإلكتروني" if ar else "Email address"
    btn = "اشترك" if ar else "Subscribe"
    consent = "أوافق على استلام النشرة ويمكنني إلغاء الاشتراك دائماً." if ar else "I consent to receive the newsletter and can unsubscribe anytime."
    return (
        f'<div class="f-nl">\n'
        f'<div class="f-nl-copy"><strong>{t1}</strong><span>{t2}</span></div>\n'
        f'<form method="POST" action="https://api.web3forms.com/submit" data-inf-nl="1">\n'
        f'<input type="hidden" name="access_key" value="{WEB3_KEY}">\n'
        f'<input type="hidden" name="subject" value="Newsletter signup – {E(domain)}">\n'
        f'<input type="hidden" name="from_name" value="Infinitle Newsletter">\n'
        f'<input type="hidden" name="source_site" value="{E(domain)}">\n'
        f'<input type="hidden" name="language" value="{lang}">\n'
        f'<div class="nl-honey" aria-hidden="true"><label>Website <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>\n'
        f'<label class="inf-not-robot" style="display:flex;gap:8px;align-items:center;font-size:14px;margin:10px 0;cursor:pointer"><input type="checkbox" name="not_robot" value="yes" required> <span>I\'m not a robot</span></label><div class="h-captcha" data-captcha="true"></div>\n'
        f'<input type="email" name="email" required autocomplete="email" placeholder="{ph}" aria-label="{ph}">\n'
        f'<button type="submit">{btn}</button>\n'
        f'<label class="nl-consent"><input type="checkbox" name="consent" value="yes" required><span>{consent}</span></label>\n'
        f'<div class="nl-status" role="status" aria-live="polite"></div>\n'
        f'</form>\n</div>\n'
    )

def build_data_callout(domain, lang):
    ar = (lang == "ar")
    dp = os.path.join(ROOT, "ar/data.html" if ar else "data.html")
    if not os.path.exists(dp):
        return ""
    title = "مؤشر البيانات الأصلية والمصادر الموثّقة" if ar else "Original Dataset & Verified Index"
    sub = (
        f"استكشف جدول البيانات التفاعلي القابل للفرز والمنهجية والمصادر الرسمية على {domain}."
        if ar else
        f"Explore the sortable, source-verified dataset, methodology, and official references on {domain}."
    )
    btn = "تصفح البيانات" if ar else "Explore the dataset"
    return (
        f'<div class="data-callout">\n'
        f'<div><strong>{title}</strong><span>{E(sub)}</span></div>\n'
        f'<a href="data.html">{btn}</a>\n'
        f'</div>\n'
    )

CSS = CSS + "\n" + EXTRA_CSS




def apply_ghost_icons_sweep(root):
    """Perez 2026-12-31: Google icons = Ghost everywhere — favicon,
    apple-touch-icon, og:image/twitter:image and schema logo point to the
    local Ghost rasters on middleeastagent.com (favicon.png 512 square PNG first —
    Google Search does not accept SVG favicons — og.jpg, apple-touch-icon.png). Generator-surviving, runs at deploy."""
    import os as _os, re as _re, base64 as _b64
    for _bn in ('favicon.png.b64','apple-touch-icon.png.b64','og.jpg.b64'):
        _bp=_os.path.join(root,_bn)
        if _os.path.isfile(_bp):
            open(_bp[:-4],'wb').write(_b64.b64decode(open(_bp).read())); _os.remove(_bp)
    _fav = "https://middleeastagent.com/favicon.png"
    _og = "https://middleeastagent.com/og.jpg"
    _apple = "https://middleeastagent.com/apple-touch-icon.png"
    for _base, _dirs, _files in _os.walk(root):
        _dirs[:] = [d for d in _dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for _name in _files:
            if not _name.endswith(".html"):
                continue
            _fp = _os.path.join(_base, _name)
            _h = open(_fp, encoding="utf-8", errors="replace").read()
            _nh = _h
            # Google favicon = square PNG first (SVG not accepted by Google Search), SVG second, apple-touch 180.
            _nh = _re.sub(r'<link[^>]+rel="(?:shortcut icon|icon|apple-touch-icon)"[^>]*>\n?', '', _nh, flags=_re.I)
            if "</head>" in _nh:
                _nh = _nh.replace("</head>", '<link rel="icon" type="image/png" sizes="512x512" href="/favicon.png">\n'
                                  '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
                                  '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">\n</head>', 1)
            _nh = _re.sub(r'(<meta[^>]+(?:property="og:image"|name="twitter:image")[^>]+content=")[^"]*(")',
                          lambda m: m.group(1) + _og + m.group(2), _nh, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+content=")[^"]*("[^>]+(?:property="og:image"|name="twitter:image"))',
                          lambda m: m.group(1) + _og + m.group(2), _nh, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+property="og:image:width"[^>]+content=")\d+(")', r'\g<1>1200\g<2>', _nh, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+property="og:image:height"[^>]+content=")\d+(")', r'\g<1>630\g<2>', _nh, flags=_re.I)
            if 'property="og:image"' not in _nh and "</head>" in _nh:
                _nh = _nh.replace("</head>", '<meta property="og:image" content="' + _og + '">\n'
                                  '<meta property="og:image:width" content="1200">\n'
                                  '<meta property="og:image:height" content="630">\n</head>', 1)
            if 'name="twitter:image"' not in _nh and "</head>" in _nh:
                _card = '' if 'name="twitter:card"' in _nh else '<meta name="twitter:card" content="summary_large_image">\n'
                _nh = _nh.replace("</head>", _card + '<meta name="twitter:image" content="' + _og + '">\n</head>', 1)
            _nh = _re.sub(r'("logo"\s*:\s*")[^"]+(")', lambda m: m.group(1) + _fav + m.group(2), _nh)
            if '"logo"' not in _nh and "</head>" in _nh:
                _nh = _nh.replace("</head>", '<script type="application/ld+json">{"@context":"https://schema.org",'
                                  '"@type":"Organization","name":"Infinitle","url":"https://infinitle.com/",'
                                  '"logo":"' + _fav + '"}</script>\n</head>', 1)
            if _nh != _h:
                open(_fp, "w", encoding="utf-8").write(_nh)


def apply_logo_removal_sweep(root):
    """Perez 2026-12-31: simply remove the old top-left header logo everywhere
    (text brand remains), strip badger srcset/source residuals from static
    pages the generator does not rebuild, Ghost in footer network heading,
    and bump the agent widget version so phones drop the cached infinity
    floating button. Runs last at deploy; Analytics untouched."""
    import os as _os, re as _re
    _ghost = ('<img class="ghost-logo" src="https://infinitle.com/assets/img/ghost-logo.svg?v=20261231" '
              'alt="" width="44" height="36" style="width:44px;height:36px;object-fit:cover;'
              'border-radius:10px;background:#000;vertical-align:middle">')
    for _base, _dirs, _files in _os.walk(root):
        _dirs[:] = [d for d in _dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for _name in _files:
            if not _name.endswith(".html"):
                continue
            _fp = _os.path.join(_base, _name)
            _h = open(_fp, encoding="utf-8", errors="replace").read()
            _nh = _re.sub(r'<picture>(?:(?!</picture>).)*?(?:brand-logo|infinitle-badger)(?:(?!</picture>).)*?</picture>', '', _h, flags=_re.S | _re.I)
            _nh = _re.sub(r'<img[^>]*class="[^"]*brand-logo[^"]*"[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'<img[^>]*infinitle-badger[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'<source[^>]*infinitle-badger[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'(<div class="f-net-h">)<svg.*?</svg>', lambda m: m.group(1) + _ghost, _nh, flags=_re.S | _re.I)
            _nh = _nh.replace('infinitle-agent-widget.css?v=20261227-mobile1', 'infinitle-agent-widget.css?v=20261231-ghost2')
            _nh = _nh.replace('infinitle-agent-widget.css?v=20261231-ghost&', 'infinitle-agent-widget.css?v=20261231-ghost2&')
            _nh = _nh.replace('infinitle-agent-widget.js?v=20261227-r6', 'infinitle-agent-widget.js?v=20261231-ghost2')
            _nh = _nh.replace('infinitle-agent-widget.js?v=20261231-ghost"', 'infinitle-agent-widget.js?v=20261231-ghost2"')
            if _nh != _h:
                open(_fp, "w", encoding="utf-8").write(_nh)

LOGO_PICTURE = ""  # Perez 2026-12-31: old top-left logo simply removed; text brand remains

INF_LOGO = ('<img class="ghost-logo" src="https://infinitle.com/assets/img/ghost-logo.svg?v=20261231" alt="" width="44" height="36" style="width:44px;height:36px;object-fit:cover;border-radius:10px;background:#000;vertical-align:middle">')  # Ghost replaces old infinity mark

NETWORK = [
    ("infinitle.com", "The network hub", "مركز الشبكة"),
    ("dubaiite.com", "UAE heritage, identity & future (flagship)", "تراث الإمارات وهويتها ومستقبلها (الموقع الرائد)"),
    ("internationalschools.ae", "International schools", "المدارس الدولية"),
    ("gulfproperty.ae", "Property & communities", "العقارات والمجمعات"),
    ("finedining.ae", "Fine dining & lounges", "المطاعم الفاخرة"),
    ("uaefz.ae", "UAE free zones", "المناطق الحرة"),
    ("antiaging.ae", "Aesthetic & longevity clinics", "عيادات التجميل وطول العمر"),
    ("surgeons.ae", "Hospitals & health insurance", "المستشفيات والتأمين الصحي"),
    ("oldmoney.ae", "Old money & quiet luxury style", "أناقة الفخامة الهادئة"),
    ("elites.ae", "Private & luxury services", "الخدمات الخاصة والفاخرة"),
    ("dubaimesh.com", "Dubai neighbourhoods", "أحياء دبي"),
    ("dubaiboutiques.com", "Dubai boutiques", "بوتيكات دبي"),
    ("dubaiguidelines.com", "Dubai rules & etiquette", "قواعد دبي وآدابها"),
    ("robos.ae", "Robotics in the UAE", "الروبوتات في الإمارات"),
    ("embodied.ae", "Embodied AI & humanoids", "الذكاء الاصطناعي المجسّد"),
    ("synth.ae", "Lab-grown diamonds", "الألماس المزروع مخبرياً"),
    ("ai1.ae", "UAE AI index", "مؤشر الذكاء الاصطناعي"),
    ("arabcamelracing.com", "Camel racing", "سباقات الهجن"),
    ("middleeastagent.com", "Middle East country guides", "أدلة دول الشرق الأوسط"),
    ("westasia.ai", "West Asia country guides", "أدلة دول غرب آسيا"),
]

SITES = {
    "dubaiite.com": dict(id="dubaiite", brand="Dubaiite<span>.com</span>", accent="#7C1D1D", ink="#591414", soft="#F9EBEB", en="Flagship independent publication of the Infinitle network on UAE heritage, multicultural Dubaiite identity, and Dubai's future vision.", ar="الموقع الرائد المستقل في شبكة Infinitle حول تراث الإمارات والهوية متعددة الثقافات ورؤية دبي المستقبلية."),
    "internationalschools.ae": dict(id="internationalschools", brand="InternationalSchools<span>.ae</span>", accent="#1F4E8C", ink="#163A6B", soft="#E8EFF8", en="Independent directory of international schools across the UAE, with official inspection ratings, curricula and fee ranges.", ar="دليل مستقل للمدارس الدولية في الإمارات مع التقييمات الرسمية والمناهج ونطاقات الرسوم."),
    "gulfproperty.ae": dict(id="gulfproperty", brand="GulfProperty<span>.ae</span>", accent="#2E6E73", ink="#215357", soft="#E6F1F1", en="Independent directory of new property developments and master communities across the GCC.", ar="دليل مستقل للمشاريع العقارية الجديدة والمجمعات السكنية في دول الخليج."),
    "finedining.ae": dict(id="finedining", brand="FineDining<span>.ae</span>", accent="#8A5A2B", ink="#6B441F", soft="#F6EEE4", en="Independent, sourced guide to fine dining restaurants, lounges and culinary destinations across the UAE.", ar="دليل مستقل وموثّق لأرقى المطاعم الفاخرة والصالات في دولة الإمارات."),
    "uaefz.ae": dict(id="uaefz", brand="UAEFZ<span>.ae</span>", accent="#0F6F78", ink="#0B565D", soft="#E4F2F3", en="Independent guide comparing UAE free zones, setup costs, visas and licensing authorities.", ar="دليل مستقل لمقارنة المناطق الحرة في الإمارات وتكاليف التأسيس والتأشيرات والجهات المرخّصة."),
    "antiaging.ae": dict(id="antiaging", brand="AntiAging<span>.ae</span>", accent="#A85A62", ink="#834249", soft="#F8EBEC", en="Independent directory of licensed aesthetic, dermatology and longevity clinics across the UAE.", ar="دليل مستقل لعيادات التجميل والأمراض الجلدية وطول العمر المرخّصة في الإمارات."),
    "surgeons.ae": dict(id="surgeons", brand="Surgeons<span>.ae</span>", accent="#0B7285", ink="#085665", soft="#E3F2F5", en="Independent directory of licensed hospitals, surgical centres and health insurance guides in the UAE.", ar="دليل مستقل للمستشفيات والمراكز الجراحية المرخّصة ودليل التأمين الصحي في الإمارات."),
    "oldmoney.ae": dict(id="oldmoney", brand="OldMoney<span>.ae</span>", accent="#4F5D3A", ink="#3B462B", soft="#EEF1E8", en="Independent guide to quiet luxury, refined tailoring, fabrics and timeless style in the UAE.", ar="دليل مستقل لأناقة الفخامة الهادئة والأقمشة والتنسيق الكلاسيكي في دولة الإمارات."),
    "elites.ae": dict(id="elites", brand="Elites<span>.ae</span>", accent="#8A6A2F", ink="#6A5021", soft="#F5EFE2", en="Independent guide to private aviation, superyachts, wealth management, prime property and luxury services in the UAE.", ar="دليل مستقل للطيران الخاص واليخوت الفاخرة وإدارة الثروات والعقارات الفاخرة في الإمارات."),
    "dubaimesh.com": dict(id="dubaimesh", brand="DubaiMesh<span>.com</span>", accent="#B8501F", ink="#8F3C16", soft="#F9ECE5", en="Independent Dubai neighbourhood guide covering districts, Metro connectivity, livability and the 20-minute city. Not official or government-affiliated.", ar="دليل مستقل لأحياء دبي يغطي المناطق والربط بالمترو وجودة الحياة ومفهوم مدينة الـ20 دقيقة. غير رسمي وغير تابع لأي جهة حكومية."),
    "dubaiboutiques.com": dict(id="dubaiboutiques", brand="DubaiBoutiques<span>.com</span>", accent="#96344B", ink="#752639", soft="#F7E9ED", en="Independent curated guide to Dubai's independent fashion, fragrance, homeware and concept boutiques.", ar="دليل مستقل ومنتقى للبوتيكات المستقلة والمصممين في دبي."),
    "dubaiguidelines.com": dict(id="dubaiguidelines", brand="DubaiGuidelines<span>.com</span>", accent="#0F6E8C", ink="#0B5870", soft="#E6F2F6", en="Independent, source-cited guide to everyday rules, laws and etiquette in Dubai.", ar="دليل مستقل وموثّق المصادر للقواعد اليومية والقوانين والآداب في دبي."),
    "robos.ae": dict(id="robos", brand="Robos<span>.ae</span>", accent="#B35C0A", ink="#8A4506", soft="#FBEFDF", en="Independent UAE robotics and autonomous systems intelligence hub covering companies, research, policy and events.", ar="منصة مستقلة لمتابعة قطاع الروبوتات والأنظمة ذاتية القيادة في الإمارات."),
    "embodied.ae": dict(id="embodied", brand="Embodied<span>.ae</span>", accent="#A61E55", ink="#801641", soft="#F8E8EF", en="Independent UAE embodied AI and humanoid robotics hub tracking companies, deployments and research.", ar="منصة مستقلة للذكاء الاصطناعي المجسّد والروبوتات البشرية في دولة الإمارات."),
    "synth.ae": dict(id="synth", brand="Synth<span>.ae</span>", accent="#0E7490", ink="#0A5970", soft="#E4F2F6", en="Independent UAE guide to lab-grown diamonds, certification standards and vetted jewellers.", ar="دليل مستقل للألماس المزروع مخبرياً ومعايير الشهادات والمتاجر الموثّقة في الإمارات."),
    "ai1.ae": dict(id="ai1", brand="AI1<span>.ae</span>", accent="#4338CA", ink="#332A9E", soft="#ECEBFA", en="Independent UAE Artificial Intelligence index covering companies, models, national strategy, regulation and events.", ar="مؤشر مستقل للذكاء الاصطناعي في الإمارات يغطي الشركات والنماذج والاستراتيجية والتنظيم والفعاليات."),
    "arabcamelracing.com": dict(id="arabcamelracing", brand="ArabCamelRacing<span>.com</span>", accent="#8C6239", ink="#6B4A2A", soft="#F5EEE6", en="Independent guide to Middle East camel racing festivals, tracks, rules, countries and heritage.", ar="دليل مستقل لمهرجانات ومضامير وقواعد وتراث سباقات الهجن في الشرق الأوسط."),
}

TILE_ICONS = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
]
PILLAR_ICONS = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
]

UI = {
    "en": dict(
        lang="en", dir="ltr", other="ar", other_label="العربية", other_hreflang="ar",
        skip="Skip to content", menu="Menu",
        eyebrow="Independent guide · Infinitle network",
        search_ph="Filter sections & guides on this site…", search_btn="Search",
        cat_eyebrow="Explore", cat_h="Main sections & categories", cat_p="Browse verified sections and structured directories.",
        feat_eyebrow="Highlights", feat_h="Featured guides & pages", feat_p="Direct access to key pages and verified entries.",
        about_eyebrow="About this site", about_h="Independent, source-cited & part of Infinitle",
        pillars=[("Verified sources", "Built from official portals, registries and direct primary sources."),
                 ("Independent editorial", "Not official, not government-affiliated, and no paid rankings."),
                 ("Connected network", "Part of the 19-site Infinitle network, searchable with Infinitle Agent.")],
        about_link="About & sources",
        net_eyebrow="Infinitle network", net_h="Explore the Infinitle network", net_p="Independent guides across the UAE and the Gulf, all searchable with Infinitle Agent.",
        foot_net="Part of the Infinitle network",
        foot_links=[("About", "about.html"), ("Privacy", "privacy.html"), ("Sitemap", "sitemap.html"), ("Contact", "contact.html")],
    ),
    "ar": dict(
        lang="ar", dir="rtl", other="en", other_label="English", other_hreflang="en",
        skip="تخطَّ إلى المحتوى", menu="القائمة",
        eyebrow="دليل مستقل · شبكة Infinitle",
        search_ph="ابحث في أقسام وأدلة هذا الموقع…", search_btn="بحث",
        cat_eyebrow="استكشف", cat_h="الأقسام والتصنيفات الرئيسية", cat_p="تصفّح الأقسام الموثّقة والأدلة المنظّمة.",
        feat_eyebrow="مختارات", feat_h="أبرز الأدلة والصفحات", feat_p="وصول مباشر إلى أهم الصفحات والموضوعات الموثّقة.",
        about_eyebrow="عن هذا الموقع", about_h="مستقل وموثّق المصادر ضمن شبكة Infinitle",
        pillars=[("مصادر موثّقة", "مبني على البوابات الرسمية والسجلات والمصادر الأولية المباشرة."),
                 ("استقلالية تحريرية", "غير رسمي وغير تابع لأي جهة حكومية ودون تصنيفات مدفوعة."),
                 ("شبكة متكاملة", "جزء من شبكة Infinitle المكوّنة من 19 موقعاً، قابلة للبحث عبر Infinitle Agent.")],
        about_link="عن الموقع والمصادر",
        net_eyebrow="شبكة Infinitle", net_h="استكشف شبكة Infinitle", net_p="أدلة مستقلة في الإمارات والخليج، يمكن البحث فيها جميعاً عبر Infinitle Agent.",
        foot_net="جزء من شبكة Infinitle",
        foot_links=[("عن الموقع", "about.html"), ("الخصوصية", "privacy.html"), ("خريطة الموقع", "sitemap.html"), ("اتصل بنا", "contact.html")],
    ),
}

UI.update(UI_EXTRA)

def detect_domain():
    cname = os.path.join(ROOT, "CNAME")
    if os.path.exists(cname):
        d = open(cname, encoding="utf-8").read().strip().lower().replace("www.", "")
        if d in SITES:
            return d
    env = os.environ.get("SITE_DOMAIN", "").strip().lower()
    if env in SITES:
        return env
    raise SystemExit("Could not detect site domain from CNAME or SITE_DOMAIN")

def dom_html(dom):
    i = dom.rfind(".")
    return E(dom[:i]) + "<wbr>" + E(dom[i:])


TILE_BASE = "https://infinitle.com/assets/tiles/"

SITE_POOLS = {
    "dubaiite.com": [
        "dubaiite-windtower", "dubaiite-abra", "dubaiite-motf", "dubaiite-etihad", "dubaiite-fort",
        "dubaiite-skyline", "dubaiite-creek", "dubaiite-dhow", "dubaiite-bastakiya", "dubaiite-motf2",
        "dxb-expo", "dxb-jumeirah-mosque", "dxb-al-fahidi", "dxb-burj-khalifa", "dxb-metro", "dxb-frame",
    ],
    "elites.ae": [
        "lux-u01", "lux-u13", "lux-u12", "lux-u16", "lux-u03", "lux-u14", "lux-u04", "lux-u18",
        "lux-u07", "lux-u09", "lux-u10", "lux-hotel-lobby", "lux-resort", "lux-u11", "lux-u08",
        "lux-u02", "lux-u17", "lux-private-jet", "lux-yacht-dubai", "dxb-u03", "lux-u05", "lux-u06",
        "lux-u15", "lux-u20",
    ],
    "oldmoney.ae": [
        "lux-u18", "lux-u16", "lux-u17", "lux-tailoring", "lux-u15", "lux-u04", "lux-u09", "lux-u10",
        "lux-u11", "lux-hotel-lobby", "lux-u07", "lux-u08", "lux-u03", "lux-u01", "lux-u13", "lux-u12",
        "lux-resort", "lux-u05", "lux-u06", "lux-u20", "btq-u02", "btq-u09", "btq-u10", "btq-u12",
    ],
    "finedining.ae": [
        "dine-u08", "dine-u09", "dine-u11", "dine-u15", "dine-u16", "dine-u01", "dine-u07", "dine-u06",
        "dine-u02", "dine-u14", "dine-u12", "dine-u13", "dine-steak", "dine-arabic-feast", "dine-dessert",
        "dine-u04", "dine-u03", "dine-coffee",
    ],
    "gulfproperty.ae": [
        "prop-u01", "prop-u03", "prop-u05", "prop-u02", "prop-u04", "prop-doha", "prop-riyadh",
        "dxb-u02", "dxb-u03", "dxb-u04", "lux-u01", "lux-u02", "lux-u04", "fz-difc", "fz-adgm", "fz-u01",
    ],
    "internationalschools.ae": [
        "edu-campus", "edu-u08", "edu-u02", "edu-classroom", "edu-u01", "edu-u03", "edu-u04", "edu-u06",
        "edu-u07", "edu-sports", "edu-u05", "edu-u09", "edu-u10", "edu-u11", "edu-u12", "edu-u13", "edu-u14",
    ],
    "antiaging.ae": [
        "med-u04", "med-u07", "med-lab", "med-u06", "med-u05", "med-u08", "med-u09", "med-u10",
        "lux-u03", "lux-u04", "lux-u05", "lux-u07", "lux-u08", "lux-u10", "lux-u11", "lux-hotel-lobby",
        "fz-office", "fz-u02", "fz-u05", "btq-u01", "btq-u03", "btq-u10", "lux-resort", "dxb-u01",
    ],
    "surgeons.ae": [
        "med-u06", "med-u09", "med-u07", "med-lab", "med-u04", "med-u05", "med-u10", "med-u08",
        "fz-office", "fz-u01", "fz-u02", "fz-u03", "fz-u05", "lux-u03", "lux-u04", "lux-u08",
        "lux-u10", "lux-u11", "dxb-u01", "dxb-u02", "prop-u02", "fz-adgm", "fz-difc", "lux-hotel-lobby",
    ],
    "robos.ae": [
        "tech-robot-arm", "tech-u01", "tech-drone", "tech-autonomous", "tech-u03", "tech-circuit",
        "tech-datacenter", "fz-u01", "fz-u03", "fz-u05", "dxb-u03", "dxb-u08", "edu-u06",
    ],
    "embodied.ae": [
        "tech-u01", "tech-u03", "tech-robot-arm", "tech-autonomous", "tech-drone", "tech-datacenter",
        "tech-circuit", "fz-u01", "fz-u03", "fz-u05", "dxb-u03", "dxb-u08", "edu-u06",
    ],
    "synth.ae": [
        "dia-u02", "dia-ring", "dia-u01", "dia-u04", "dia-u05", "dia-u08", "dia-u03", "dia-u07", "dia-gold-souk",
    ],
    "ai1.ae": [
        "tech-datacenter", "tech-circuit", "tech-u01", "tech-autonomous", "tech-robot-arm", "tech-drone",
        "tech-u03", "fz-u01", "fz-u03", "fz-u05", "dxb-u03", "edu-u06",
    ],
    "arabcamelracing.com": [
        "cam-racing", "cam-portrait", "cam-dunes", "cam-u02", "lux-resort", "dxb-al-fahidi",
        "dxb-u05", "dxb-u06", "dxb-creek", "dxb-burj-khalifa",
    ],
    "uaefz.ae": [
        "fz-difc", "fz-u01", "fz-skyscrapers", "fz-adgm", "fz-port", "fz-office", "fz-airport",
        "fz-u02", "fz-u03", "fz-u04", "fz-u05", "prop-u02", "prop-u03", "dxb-u02", "dxb-u04",
    ],
    "dubaiboutiques.com": [
        "btq-u07", "btq-u02", "btq-u03", "btq-mall-dubai", "btq-u10", "btq-u09", "btq-u12",
        "btq-u01", "btq-u04", "btq-u05", "btq-u06", "btq-u11", "btq-u13", "btq-abaya-fabric",
    ],
    "dubaimesh.com": [
        "dxb-u02", "dxb-u03", "dxb-jbr", "dxb-creek", "dxb-al-fahidi", "dxb-canal", "dxb-kite-beach",
        "dxb-u01", "dxb-u04", "dxb-frame", "dxb-expo", "dxb-metro", "dxb-jumeirah-mosque",
        "dxb-burj-khalifa", "dxb-u05", "dxb-u06", "dxb-u07", "dxb-u08", "dxb-u09",
        "prop-u01", "prop-u03", "prop-u05", "fz-difc", "btq-mall-dubai",
    ],
    "dubaiguidelines.com": [
        "dxb-u01", "dxb-metro", "dxb-u02", "dxb-kite-beach", "dxb-jumeirah-mosque", "dxb-al-fahidi",
        "dxb-creek", "dxb-jbr", "dxb-frame", "dxb-canal", "dxb-expo", "dxb-burj-khalifa",
        "dxb-u03", "dxb-u04", "dxb-u05", "dxb-u06", "dxb-u07", "dxb-u08", "dxb-u09",
        "prop-u01", "prop-u03", "fz-difc", "fz-airport", "btq-mall-dubai",
    ],
}

NET_SITE_PHOTO = {
    "infinitle.com": "dxb-u03",
    "dubaiite.com": "dubaiite-motf",
    "internationalschools.ae": "edu-campus",
    "gulfproperty.ae": "prop-u01",
    "finedining.ae": "dine-u08",
    "uaefz.ae": "fz-difc",
    "antiaging.ae": "med-u04",
    "surgeons.ae": "med-u06",
    "oldmoney.ae": "lux-u18",
    "elites.ae": "lux-u01",
    "dubaimesh.com": "dxb-u02",
    "dubaiboutiques.com": "btq-u07",
    "dubaiguidelines.com": "dxb-u01",
    "robos.ae": "tech-robot-arm",
    "embodied.ae": "tech-u01",
    "synth.ae": "dia-u02",
    "ai1.ae": "tech-datacenter",
    "arabcamelracing.com": "cam-racing",
    "middleeastagent.com": "dxb-u03",
}

KW_PHOTOS = [
    (("yacht", "marina", "يخت", "مارينا"), ("lux-u01", "lux-yacht-dubai", "prop-u03")),
    (("aviation", "jet", "flight", "airport", "طيران", "مطار"), ("lux-u13", "lux-private-jet", "fz-airport")),
    (("supercar", "car", "auto", "vehicle", "سيار"), ("lux-u12", "lux-u14", "tech-autonomous")),
    (("watch", "horolog", "timepiece", "ساع"), ("lux-u16", "lux-u15", "lux-u20")),
    (("tailor", "suit", "menswear", "fabric", "outfit", "style", "بدل", "أقمش"), ("lux-u18", "lux-u17", "lux-tailoring", "btq-u09")),
    (("penthouse", "villa", "estate", "property", "عقار", "فلل"), ("prop-u01", "lux-u04", "prop-u05")),
    (("hotel", "concierge", "resort", "hospitality", "فندق", "منتجع"), ("lux-u07", "lux-u09", "lux-hotel-lobby", "lux-resort")),
    (("steak", "grill", "meat", "wagyu", "ستيك"), ("dine-u11", "dine-u15", "dine-steak", "dine-u12")),
    (("coffee", "cafe", "tea", "قهو", "شاي"), ("dine-u01", "dine-u03", "dine-coffee")),
    (("dessert", "pastry", "sweet", "حلو"), ("dine-dessert", "dine-u04", "dine-u09")),
    (("arabic", "mezze", "emirate", "middle east", "عرب"), ("dine-arabic-feast", "dine-u01", "dine-u06")),
    (("seafood", "oyster", "sushi", "fish", "بحر"), ("dine-u07", "dine-u14", "dine-u16")),
    (("metro", "transit", "road", "drive", "مترو", "مرور"), ("dxb-metro", "fz-skyscrapers")),
    (("creek", "abra", "old dubai", "خور"), ("dxb-creek", "dxb-al-fahidi")),
    (("beach", "jbr", "palm", "coast", "شاطئ", "نخلة"), ("dxb-jbr", "dxb-kite-beach", "prop-u01")),
    (("mosque", "ramadan", "culture", "etiquette", "heritage", "رمضان", "تراث", "ثقاف"), ("dxb-jumeirah-mosque", "dxb-al-fahidi")),
    (("difc", "finance", "wealth", "family office", "common-law", "مالي"), ("fz-difc", "fz-u01", "fz-adgm")),
    (("port", "warehouse", "logistic", "jebel ali", "ميناء", "مستودع"), ("fz-port", "fz-airport")),
    (("doha", "qatar", "قطر", "الدوح"), ("prop-doha",)),
    (("riyadh", "saudi", "السعود", "الرياض"), ("prop-riyadh",)),
    (("abu dhabi", "أبوظبي"), ("fz-adgm", "prop-u02")),
    (("library", "book", "مكتب"), ("edu-u02", "edu-u01", "edu-u04")),
    (("classroom", "curriculum", "course", "فصل", "منهج"), ("edu-classroom", "edu-u03", "edu-u06")),
    (("sport", "track", "رياض"), ("edu-sports",)),
    (("hospital", "emergency", "surgery", "surgeon", "مستشف", "جراح"), ("med-u06", "med-u09", "med-u05")),
    (("clinic", "dental", "procedure", "عياد", "إجراء"), ("med-u07", "med-u04", "med-lab")),
    (("lab", "research", "مختبر", "أبحاث"), ("med-lab", "tech-datacenter")),
    (("humanoid", "embodied", "بشر", "مجسد"), ("tech-u01", "tech-u03")),
    (("drone", "delivery", "طائرة مسيرة", "توصيل"), ("tech-drone",)),
    (("robot", "روبوت"), ("tech-robot-arm", "tech-u01", "tech-u03")),
    (("model", "index", "data", "compute", "بيانات", "مؤشر"), ("tech-datacenter", "tech-circuit")),
    (("diamond", "jewel", "ring", "gem", "ألماس", "مجوهرات"), ("dia-u02", "dia-ring", "dia-u01", "dia-u05", "dia-gold-souk")),
    (("perfume", "oud", "fragrance", "عطر", "عود"), ("btq-u03", "btq-u01", "btq-u04", "btq-u06")),
    (("handbag", "leather", "bag", "حقيب", "جلد"), ("btq-u02", "btq-u05")),
    (("mall", "shopping", "مول", "تسوق"), ("btq-mall-dubai", "btq-u13")),
    (("abaya", "modest", "fashion", "designer", "عباي", "أزياء"), ("btq-u07", "btq-u10", "btq-abaya-fabric", "btq-u12")),
    (("camel", "race", "festival", "track", "هجن", "سباق"), ("cam-racing", "cam-portrait", "cam-u02", "cam-dunes")),
    (("desert", "dune", "صحراء"), ("cam-dunes", "lux-resort")),
]

def pick_photo(domain, text, used):
    pool = SITE_POOLS.get(domain) or SITE_POOLS["dubaiguidelines.com"]
    pool_set = set(pool)
    low = (text or "").lower()
    # 1. Try keyword match strictly within this site's curated pool
    for kws, slugs in KW_PHOTOS:
        if any(k in low for k in kws):
            for sl in slugs:
                if sl in pool_set and sl not in used:
                    used.add(sl)
                    return sl
    # 2. Next unused slug in the site's own curated pool
    for sl in pool:
        if sl not in used:
            used.add(sl)
            return sl
    # 3. Wrap around deterministically if page has more tiles than pool
    idx = len(used) % len(pool)
    return pool[idx]

def build_directory_photo_js(domain, lang):
    pool = SITE_POOLS.get(domain) or SITE_POOLS["dubaiguidelines.com"]
    import json
    pool_js = json.dumps(pool)
    alt_prefix = "صورة توضيحية — " if lang == "ar" else "Editorial photo — "
    return (
        "<script>(function(){"
        f"var P={pool_js},B={json.dumps(TILE_BASE)},AP={json.dumps(alt_prefix)};"
        "function dec(){"
        "var root=document.getElementById('directory')||document.querySelector('main');"
        "if(!root)return;"
        "var cards=root.querySelectorAll('.card,.pcard,.gcard,.card-item,.dir-card,.venue-card,.school-card,.project-card,.clinic-card,.zone-card');"
        "for(var i=0;i<cards.length;i++){"
        "var el=cards[i];"
        "if(el.querySelector('img')||el.dataset.infPhoto)continue;"
        "el.dataset.infPhoto='1';"
        "var h=el.querySelector('h2,h3,h4,.name,.title');"
        "var alt=AP+(h?h.textContent.trim().slice(0,80):document.title.slice(0,60));"
        "var sp=document.createElement('span');sp.className='card-media';"
        "var im=document.createElement('img');im.src=B+P[i%P.length]+'.webp';im.alt=alt;im.width=600;im.height=400;im.loading='lazy';im.decoding='async';"
        "sp.appendChild(im);el.insertBefore(sp,el.firstChild);"
        "}}"
        "if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',dec);}else{dec();}"
        "setTimeout(dec,400);setTimeout(dec,1500);"
        "var d=document.getElementById('directory');if(d&&window.MutationObserver){new MutationObserver(dec).observe(d,{childList:true,subtree:true});}"
        "})();</script>\n"
    )

def strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()

def extract_head_seo(orig_html):
    m = re.search(r"<head[^>]*>(.*?)</head>", orig_html, re.S | re.I)
    if not m:
        return ""
    hd = m.group(1)
    hd = re.sub(r"<meta[^>]+charset=[^>]+>", "", hd, flags=re.I)
    hd = re.sub(r'<meta[^>]+name=["\']viewport["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<meta[^>]+name=["\']theme-color["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r"<title>.*?</title>", "", hd, flags=re.S | re.I)
    hd = re.sub(r'<link[^>]+fonts\.google[^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+fonts\.gstatic[^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+rel=["\']stylesheet["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+rel=["\'](?:icon|apple-touch-icon|shortcut icon)["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r"<style[^>]*>.*?</style>", "", hd, flags=re.S | re.I)
    # Remove any stray polybeing.com entry from JSON-LD
    hd = re.sub(r',?\s*\{\s*"@type"\s*:\s*"Organization"[^}]*polybeing\.com[^}]*\}', "", hd, flags=re.I)
    hd = re.sub(r'\[\s*,', '[', hd)
    return hd.strip()

def extract_nav(orig_html, lang):
    hm = re.search(r"<header[^>]*>(.*?)</header>", orig_html, re.S | re.I)
    if not hm:
        return []
    links = []
    seen = set()
    for m in re.finditer(r'<a\s+([^>]+)>(.*?)</a>', hm.group(1), re.S | re.I):
        attrs, inner = m.groups()
        hm2 = re.search(r'href=["\']([^"\']+)["\']', attrs, re.I)
        if not hm2:
            continue
        href = hm2.group(1).strip()
        if "brand" in attrs.lower() or "lang" in attrs.lower() or "skip" in attrs.lower():
            continue
        if href in ("/", "index.html", "./", "/ar/", "ar/", "ar/index.html", "../", "../index.html", "#main"):
            continue
        if href.startswith("http") or href.startswith("mailto:"):
            continue
        label = strip_tags(inner)
        label = re.sub(r"\s*0$", "", label).strip()  # clean Compare0 badge
        if not label or label in ("EN", "AR", "العربية", "English") or len(label) > 32:
            continue
        if href not in seen:
            seen.add(href)
            links.append((label, href))
        if len(links) >= 6:
            break
    return links

def extract_home_tiles(orig_html, lang):
    """Extract real category/section tiles and featured item tiles from the existing home page."""
    main_m = re.search(r"<main[^>]*>(.*?)</main>", orig_html, re.S | re.I)
    body = main_m.group(1) if main_m else orig_html
    # Remove any embedded network section / footer
    body = re.sub(r'<nav[^>]+class="[^"]*inf-net[^"]*"[^>]*>.*?</nav>', "", body, flags=re.S | re.I)

    h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    h1 = strip_tags(h1_m.group(1)) if h1_m else ""
    lead_m = re.search(r'<p[^>]+class="[^"]*(?:lead|subtitle|hero-sub|intro)[^"]*"[^>]*>(.*?)</p>', body, re.S | re.I)
    if not lead_m:
        # First <p> inside hero or after h1
        hero_m = re.search(r"<h1[^>]*>.*?</h1>(.*?)</section>", body, re.S | re.I)
        if hero_m:
            lead_m = re.search(r"<p[^>]*>(.*?)</p>", hero_m.group(1), re.S | re.I)
    lead = strip_tags(lead_m.group(1)) if lead_m else ""
    if len(lead) > 260:
        lead = lead[:257].rsplit(" ", 1)[0] + "…"

    # Collect structured links/cards: <a class="tile|card|..." href="..."> or <article class="card">...<a href="...">
    items = []
    seen = set()

    def add_item(href, title, blurb="", tag="", count=""):
        href = href.strip()
        if not href or href.startswith(("#", "http", "mailto:", "javascript:")):
            return
        if any(x in href.lower() for x in ("privacy", "disclaimer", "sitemap", "advertise", "notrack", "contact", "about")):
            return
        title = strip_tags(title)
        if not title or len(title) < 2 or len(title) > 95:
            return
        if href in seen:
            return
        seen.add(href)
        blurb = strip_tags(blurb)
        if len(blurb) > 160:
            blurb = blurb[:157].rsplit(" ", 1)[0] + "…"
        items.append(dict(href=href, title=title, blurb=blurb, tag=strip_tags(tag)[:36], count=strip_tags(count)[:12]))

    # Pattern 1: <a ... href="..."> containing <h3> or <h2>
    for m in re.finditer(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', body, re.S | re.I):
        href, inner = m.groups()
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        if hm:
            pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
            sm = re.search(r"<small[^>]*>(.*?)</small>", inner, re.S | re.I)
            cm = re.search(r'class="[^"]*count[^"]*"[^>]*>(.*?)<', inner, re.S | re.I)
            add_item(href, hm.group(1), (pm.group(1) if pm else (sm.group(1) if sm else "")), "", cm.group(1) if cm else "")

    # Pattern 2a: <article ...>...</article> (safe against nested divs)
    for m in re.finditer(r'<article\b[^>]*>(.*?)</article>', body, re.S | re.I):
        inner = m.group(1)
        am = re.search(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', inner, re.S | re.I)
        if not am:
            continue
        href = am.group(1)
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        title = hm.group(1) if hm else am.group(2)
        pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
        tm = re.search(r'class="[^"]*(?:tag|badge|pill|eyebrow|cat)[^"]*"[^>]*>(.*?)<', inner, re.S | re.I)
        add_item(href, title, pm.group(1) if pm else "", tm.group(1) if tm else "")

    # Pattern 2b: directory filter links like index.html?emirate=...#directory or index.html?country=...
    for m in re.finditer(r'<a\s+[^>]*href=["\'](index\.html\?[^"\']+)["\'][^>]*>(.*?)</a>', body, re.S | re.I):
        href, inner = m.groups()
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        sm = re.search(r"<strong[^>]*>(.*?)</strong>", inner, re.S | re.I)
        title = hm.group(1) if hm else (sm.group(1) if sm else inner)
        pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
        add_item(href, title, pm.group(1) if pm else "")

    # Pattern 2c: <div|li class="...card|tile...">
    for m in re.finditer(r'<(?:div|li)[^>]+class="[^"]*(?:card|tile|item|box|cat|sector|cluster|feature|guide|entry)[^"]*"[^>]*>(.*?)</(?:div|li)>', body, re.S | re.I):
        inner = m.group(1)
        am = re.search(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', inner, re.S | re.I)
        if not am:
            continue
        href = am.group(1)
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        title = hm.group(1) if hm else am.group(2)
        pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
        tm = re.search(r'class="[^"]*(?:tag|badge|pill|eyebrow|cat)[^"]*"[^>]*>(.*?)<', inner, re.S | re.I)
        add_item(href, title, pm.group(1) if pm else "", tm.group(1) if tm else "")

    # Fallback: any internal .html links in main if fewer than 4 items
    if len(items) < 6:
        for m in re.finditer(r'<a\s+[^>]*href=["\']([^"\']+\.html[^"\']*)["\'][^>]*>(.*?)</a>', orig_html, re.S | re.I):
            if m.group(1) not in ("index.html", "ar/index.html"):
                add_item(m.group(1), m.group(2))

    # Split into categories (first 4–8) and featured/items (rest up to 16)
    if len(items) >= 10:
        # Prefer index/category/section links for categories
        cats = [x for x in items if x["href"].endswith("/index.html") or "/" not in x["href"]][:8]
        if len(cats) < 4:
            cats = items[:4]
        cat_hrefs = {x["href"] for x in cats}
        feats = [x for x in items if x["href"] not in cat_hrefs][:16]
    elif len(items) >= 4:
        cats = items[:4]
        feats = items[4:16]
    else:
        cats = items
        feats = []

    return h1, lead, cats, feats

def build_head(domain, cfg, lang, depth_root, title, seo_extra):
    t = UI[lang]
    r = "../" * depth_root
    tokens = f":root{{--accent:{cfg['accent']};--accent-ink:{cfg['ink']};--accent-soft:{cfg['soft']}}}"
    return (
        f'<!doctype html>\n<html lang="{t["lang"]}" dir="{t["dir"]}">\n<head>\n'
        f'<!-- Google tag (gtag.js) -->\n'
        f'<script async src="https://www.googletagmanager.com/gtag/js?id=G-PNY8SHN97G"></script>\n'
        f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag(\'js\',new Date());gtag(\'config\',\'G-PNY8SHN97G\');</script>\n'
        f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{E(title)}</title>\n'
        f'<meta name="theme-color" content="#FFFFFF">\n'
        f'<link rel="icon" type="image/png" sizes="512x512" href="/favicon.png">\n'
        f'<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">\n'
        f'<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">\n'
        + ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">\n' if lang in ("ar", "ckb") else "") + f'<link rel="stylesheet" href="https://infinitle.com/assets/css/infinitle-agent-widget.css?v=20261231-ghost2">\n'
        f'{re.sub(r"<script[^>]*infinitle-agent-widget[^>]*>.*?</script>\s*", "", re.sub(r"<link[^>]*infinitle-agent-widget[^>]*>\s*", "", seo_extra, flags=re.I), flags=re.I | re.S)}\n'
        f'<style>{CSS}\n{tokens}</style>\n'
        f'</head>\n<body>\n'
    )

def build_header(domain, cfg, lang, depth_lang, nav_items, alt_href):
    t = UI[lang]
    r = "../" * depth_lang
    home = r + "index.html"
    links = []
    for label, href in nav_items:
        h = href if href.startswith(("/", "http", "#")) else (r + href)
        links.append(f'<a href="{h}">{E(label)}</a>')
    nav_html = "".join(links)
    return (
        f'<a class="skip" href="#main">{t["skip"]}</a>\n'
        f'<header class="site-header">\n<div class="wrap hd">\n'
        f'<a class="brand" href="{home}" aria-label="{E(domain)}">'
        f'{INF_LOGO}<span class="brand-name">{cfg["brand"]}</span></a>\n'
        f'<nav class="nav" aria-label="Main">{nav_html}</nav>\n'
        f'<nav class="langs" aria-label="Languages">{alt_href}</nav>\n'
        f'<details class="menu"><summary aria-label="{t["menu"]}"><span></span></summary>'
        f'<nav class="menu-panel" aria-label="{t["menu"]}">{nav_html}</nav></details>\n'
        f'</div>\n</header>\n'
    )

FOOTER_COVERAGE = {
    "en": "Published sitemap pages: 250 EN \u00b7 214 AR (1,106 across 5 languages) \u00b7 Network: 10,971 sitemap pages \u00b7 11,091 pages in agent search \u00b7 Measured 2026-12-31",
    "ar": "\u0635\u0641\u062d\u0627\u062a \u062e\u0631\u064a\u0637\u0629 \u0627\u0644\u0645\u0648\u0642\u0639 \u0627\u0644\u0645\u0646\u0634\u0648\u0631\u0629: 250 \u0628\u0627\u0644\u0625\u0646\u062c\u0644\u064a\u0632\u064a\u0629 \u00b7 214 \u0628\u0627\u0644\u0639\u0631\u0628\u064a\u0629 (1,106 \u0639\u0628\u0631 5 \u0644\u063a\u0627\u062a) \u00b7 \u0627\u0644\u0634\u0628\u0643\u0629: 10,971 \u0635\u0641\u062d\u0629 \u0641\u064a \u062e\u0631\u0627\u0626\u0637 \u0627\u0644\u0645\u0648\u0627\u0642\u0639 \u00b7 11,091 \u0635\u0641\u062d\u0629 \u0641\u064a \u0628\u062d\u062b \u0627\u0644\u0648\u0643\u064a\u0644 \u00b7 \u0642\u064a\u0627\u0633 2026-12-31",
    "fr": "Pages de sitemap publi\u00e9es : 250 EN \u00b7 214 AR (1,106 en 5 langues) \u00b7 R\u00e9seau : 10,971 pages de sitemap \u00b7 11,091 pages dans la recherche agent \u00b7 Mesur\u00e9 le 2026-12-31",
    "tr": "Yay\u0131nlanan site haritas\u0131 sayfalar\u0131: 250 EN \u00b7 214 AR (5 dilde 1,106) \u00b7 A\u011f: 10,971 site haritas\u0131 sayfas\u0131 \u00b7 arac\u0131 aramas\u0131nda 11,091 sayfa \u00b7 \u00d6l\u00e7\u00fcm 2026-12-31",
    "ckb": "\u067e\u06d5\u0695\u06d5 \u0628\u06b5\u0627\u0648\u06a9\u0631\u0627\u0648\u06d5\u06a9\u0627\u0646\u06cc \u0646\u06d5\u062e\u0634\u06d5\u06cc \u0633\u0627\u06cc\u062a: 250 EN \u00b7 214 AR (1,106 \u0628\u06d5 5 \u0632\u0645\u0627\u0646) \u00b7 \u062a\u06c6\u0695: 10,971 \u067e\u06d5\u0695\u06d5\u06cc \u0646\u06d5\u062e\u0634\u06d5\u06cc \u0633\u0627\u06cc\u062a \u00b7 11,091 \u067e\u06d5\u0695\u06d5 \u0644\u06d5 \u06af\u06d5\u0695\u0627\u0646\u06cc \u0628\u0631\u06cc\u06a9\u0627\u0631\u062f\u0627 \u00b7 \u067e\u06ce\u0648\u0627\u0646\u06d5 2026-12-31",
}

def build_footer_coverage(lang):
    text = FOOTER_COVERAGE.get(lang, FOOTER_COVERAGE["en"])
    return ('<div class="f-coverage" style="font-size:12px;color:var(--muted,#64748b);margin-top:8px">'
            + text + '</div>\n')

def apply_footer_coverage(root):
    """Patch every published HTML footer (incl. static news/touristic/worship
    pages the generator does not rebuild): 19 publications + coverage line."""
    stale = [
        ("all 18 Infinitle network publications (17 specialist guides + middleeastagent.com)",
         "all 19 Infinitle network publications (17 specialist guides + middleeastagent.com + westasia.ai)"),
        ("\u062c\u0645\u064a\u0639 \u0645\u0648\u0627\u0642\u0639 \u0634\u0628\u0643\u0629 Infinitle \u0627\u0644\u0640 18 (17 \u062f\u0644\u064a\u0644\u0627\u064b \u0645\u062a\u062e\u0635\u0635\u0627\u064b + middleeastagent.com)",
         "\u062c\u0645\u064a\u0639 \u0645\u0648\u0627\u0642\u0639 \u0634\u0628\u0643\u0629 Infinitle \u0627\u0644\u0640 19 (17 \u062f\u0644\u064a\u0644\u0627\u064b \u0645\u062a\u062e\u0635\u0635\u0627\u064b + middleeastagent.com + westasia.ai)"),
        ("18-site Infinitle network", "19-site Infinitle network"),
    ]
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for name in files:
            if not name.endswith(".html"):
                continue
            fp = os.path.join(base, name)
            rel = os.path.relpath(fp, root).replace("\\", "/")
            lang = rel.split("/", 1)[0] if rel.split("/", 1)[0] in FOOTER_COVERAGE else "en"
            h = open(fp, encoding="utf-8", errors="replace").read()
            nh = h
            for old, new in stale:
                nh = nh.replace(old, new)
            cov = build_footer_coverage(lang).strip()
            if "f-coverage" in nh:
                nh = re.sub(r'<div class="f-coverage"[^>]*>.*?</div>', cov, nh, count=1, flags=re.S)
            elif "</footer>" in nh:
                nh = nh.replace("</footer>", cov + "</footer>", 1)
            if nh != h:
                open(fp, "w", encoding="utf-8").write(nh)


def build_footer(domain, cfg, lang, depth_lang, extra_scripts=""):
    t = UI[lang]
    r = "../" * depth_lang
    foot_links = []
    for label, href in t["foot_links"]:
        check_p = os.path.join(ROOT, ("ar/" if lang == "ar" else "") + href)
        if os.path.exists(check_p):
            foot_links.append(f'<a href="{r}{href}">{E(label)}</a>')
    net_items = []
    for dom, en_l, ar_l in NETWORK:
        if dom == domain:
            net_items.append(f'<li><span aria-current="page" dir="ltr">{dom_html(dom)}</span></li>')
        else:
            url = f"https://{dom}/" + ("ar/" if lang == "ar" and dom not in ("infinitle.com", "westasia.ai") else "")
            net_items.append(f'<li><a href="{url}" dir="ltr">{dom_html(dom)}</a></li>')
    desc = t.get("about_desc") or (cfg["ar"] if lang == "ar" else cfg["en"])
    pc_label = t.get("pc_label") or ("مصادر الصور" if lang == "ar" else "Photo credits")
    adv_url = "https://infinitle.com/ar/advertise.html" if lang == "ar" else "https://infinitle.com/advertise.html"
    adv_label = t.get("adv_label") or ("أعلن معنا" if lang == "ar" else "Advertise with us")
    foot_links.append(f'<a href="{adv_url}">{adv_label}</a>')
    foot_links.append(f'<a href="https://infinitle.com/photo-credits.html">{pc_label}</a>')
    return (
        f'<footer class="site-footer">\n<div class="wrap">\n'
        f'<div class="f-top">\n'
        f'<div class="f-about"><div class="f-brand">{LOGO_PICTURE}<span class="brand-name">{cfg["brand"]}</span></div><p>{E(desc)}</p></div>\n'
        f'<nav class="f-links" aria-label="Footer">{"".join(foot_links)}</nav>\n'
        f'</div>\n'
        f'{build_founder_block(lang, "footer")}'
        f'{build_footer_newsletter(domain, lang)}'
        f'<nav class="f-net" aria-label="Infinitle network">\n'
        f'<div class="f-net-h">{INF_LOGO}<span>{t["foot_net"]}</span></div>\n'
        f'<ul>{"".join(net_items)}</ul>\n</nav>\n'
        f'<div class="f-stats" data-inf-stats="1" hidden></div>\n'
        f'{build_footer_coverage(lang)}'
        f'<div class="f-bottom"><span>© 2026 {E(domain)} · Infinitle</span><span>{t["foot_net"]}</span></div>\n'
        f'</div>\n</footer>\n'
        f'<script defer src="https://infinitle.com/assets/js/infinitle-agent-widget.js?v=20261231-ghost2" data-site="{cfg["id"]}" data-lang="{t["lang"]}"></script>\n'
        f'{NL_SUBMIT_JS}{NET_STATS_JS}{extra_scripts}</body>\n</html>\n'
    )

def build_network_section(domain, lang):
    t = UI[lang]
    lis = []
    k = 0
    for dom, en_l, ar_l in NETWORK:
        if dom == domain:
            continue
        label = ar_l if lang == "ar" else en_l
        hub = " hub" if dom == "infinitle.com" else ""
        c = f"c{k % 4 + 1}"
        k += 1
        url = f"https://{dom}/" + ("ar/" if lang == "ar" and dom not in ("infinitle.com", "westasia.ai") else "")
        nslug = NET_SITE_PHOTO.get(dom, "dxb-u03")
        lis.append(f'<li><a class="net-tile has-img {c}{hub}" href="{url}"><span class="net-media"><img src="{TILE_BASE}{nslug}.webp" alt="{E(dom + " — " + label)}" width="600" height="400" loading="lazy" decoding="async"></span><span class="net-body"><b dir="ltr">{dom_html(dom)}</b><small>{E(label)}</small></span></a></li>')
    return (
        f'<section class="section soft" id="network">\n<div class="wrap">\n'
        f'<div class="sec-head"><div><p class="eyebrow">{t["net_eyebrow"]}</p><h2>{t["net_h"]}</h2></div><p>{t["net_p"]}</p></div>\n'
        f'<ul class="net-tiles">{"".join(lis)}</ul>\n</div>\n</section>\n'
    )

HOME_SEARCH_JS = """<script>
(function(){
  var f=document.getElementById('site-search');if(!f)return;
  var q=f.querySelector('input'),items=[].slice.call(document.querySelectorAll('[data-search]'));
  function run(){var v=q.value.trim().toLowerCase();items.forEach(function(el){var li=el.parentNode;li.hidden=!!v&&(el.getAttribute('data-search')||'').indexOf(v)===-1;});}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var dir=document.getElementById('directory');
    if(dir && !items.length){dir.scrollIntoView({behavior:'smooth'});return;}
    run();
    var g=document.getElementById('featured')||document.getElementById('categories');
    if(g)g.scrollIntoView({behavior:'smooth'});
  });
  q.addEventListener('input',run);
})();
</script>
"""

def extract_body_scripts(orig_html):
    """Preserve all local/inline scripts (directory.js, compare.js, web3forms submit, etc.),
    excluding gtag, infinitle-agent-widget, and legacy infinitle.js mask badge."""
    body_m = re.search(r"<body[^>]*>(.*?)</body>", orig_html, re.S | re.I)
    if not body_m:
        return ""
    out = []
    for m in re.finditer(r"<script\b[^>]*>.*?</script>", body_m.group(1), re.S | re.I):
        sc = m.group(0)
        low = sc.lower()
        if "googletagmanager" in low or "infinitle-agent-widget" in low or "application/ld+json" in low:
            continue
        if 'src="assets/js/infinitle.js"' in low or "src='../assets/js/infinitle.js'" in low or 'src="../assets/js/infinitle.js"' in low:
            continue
        out.append(sc)
    return "\n".join(out) + ("\n" if out else "")

def extract_directory_section(orig_html):
    """If a Family B home page has a live interactive #directory section, preserve it cleanly."""
    if 'id="directory"' not in orig_html and "directory.js" not in orig_html:
        return ""
    m = re.search(r'(<section[^>]+id="directory"[^>]*>.*?</section>)', orig_html, re.S | re.I)
    if m:
        return m.group(1) + "\n"
    return ""

def alt_for(rel_path, lang):
    if lang == "en":
        cand = "ar/" + rel_path
        if os.path.exists(os.path.join(ROOT, cand)):
            return "/ar/" + ("" if rel_path == "index.html" else rel_path)
        return "/ar/"
    else:
        sub = rel_path[3:] if rel_path.startswith("ar/") else rel_path
        if os.path.exists(os.path.join(ROOT, sub)):
            return "/" + ("" if sub == "index.html" else sub)
        return "/"

def transform_home(domain, cfg, rel_path, lang, nav_items):
    orig = open(os.path.join(ROOT, rel_path), encoding="utf-8", errors="replace").read()
    t = UI[lang]
    depth_root = 0 if lang == "en" else 1
    tm = re.search(r"<title>(.*?)</title>", orig, re.S | re.I)
    title = strip_tags(tm.group(1)) if tm else domain
    h1, lead, cats, feats = extract_home_tiles(orig, lang)
    if not h1:
        h1 = domain
    if not lead:
        lead = cfg["ar"] if lang == "ar" else cfg["en"]

    used_photos = set()
    cat_tiles = []
    for i, c in enumerate(cats):
        cls = f"c{i % 4 + 1}"
        slug = pick_photo(domain, c["title"] + " " + c["tag"], used_photos)
        tag_html = f'<span class="tag">{E(c["count"])}</span>' if c["count"] else (f'<span class="tag">{E(c["tag"])}</span>' if c["tag"] else "")
        blurb_html = f"<p>{E(c['blurb'])}</p>" if c["blurb"] else ""
        alt_txt = f"{c['title']} — {domain}"
        cat_tiles.append(
            f'<li><a class="tile cat has-img {cls}" href="{E(c["href"])}" data-search="{E((c["title"] + " " + c["blurb"]).lower())}">'
            f'<span class="tile-media"><img src="{TILE_BASE}{slug}.webp" alt="{E(alt_txt)}" width="600" height="400" loading="lazy" decoding="async"><span class="tile-badge">{i+1:02d}</span></span>'
            f'<span class="tile-body">{tag_html}<h3>{E(c["title"])}</h3>{blurb_html}</span></a></li>'
        )

    feat_tiles = []
    for i, c in enumerate(feats):
        cls = f"c{i % 4 + 1}"
        slug = pick_photo(domain, c["title"] + " " + c["tag"], used_photos)
        tag_html = f'<span class="tag">{E(c["tag"])}</span>' if c["tag"] else ""
        blurb_html = f"<p>{E(c['blurb'])}</p>" if c["blurb"] else ""
        alt_txt = f"{c['title']} — {domain}"
        feat_tiles.append(
            f'<li><a class="tile has-img {cls}" href="{E(c["href"])}" data-search="{E((c["title"] + " " + c["blurb"] + " " + c["tag"]).lower())}">'
            f'<span class="tile-media"><img src="{TILE_BASE}{slug}.webp" alt="{E(alt_txt)}" width="600" height="400" loading="lazy" decoding="async"><span class="tile-badge">{i+1:02d}</span></span>'
            f'<span class="tile-body">{tag_html}<h3>{E(c["title"])}</h3>{blurb_html}</span></a></li>'
        )

    chips = "".join(f'<a class="chip c{i % 4 + 1}" href="{E(c["href"])}"><i></i>{E(c["title"][:34])}</a>' for i, c in enumerate(cats[:6]))
    pillars = "".join(f'<li><span class="ico c{i+1}">{PILLAR_ICONS[i]}</span><div><b>{E(a)}</b><span>{E(b)}</span></div></li>' for i, (a, b) in enumerate(t["pillars"]))
    about_href = "about.html" if os.path.exists(os.path.join(ROOT, ("ar/" if lang == "ar" else "") + "about.html")) else "#network"
    desc = cfg["ar"] if lang == "ar" else cfg["en"]
    dir_sec = extract_directory_section(orig)
    body_scripts = extract_body_scripts(orig)

    h = build_head(domain, cfg, lang, depth_root, title, extract_head_seo(orig))
    h += build_header(domain, cfg, lang, 0, nav_items, alt_for(rel_path, lang))
    h += (
        f'<main id="main">\n<section class="hero">\n<div class="wrap">\n'
        f'<p class="eyebrow">{("الموقع الرائد · شبكة Infinitle" if lang == "ar" else "Flagship publication · Infinitle network") if domain == "dubaiite.com" else t["eyebrow"]}</p>\n<h1>{E(h1)}</h1>\n<p class="lead">{E(lead)}</p>\n'
        f'<form class="search" id="site-search" role="search"><input type="search" placeholder="{E(t["search_ph"])}" aria-label="{E(t["search_ph"])}"><button type="submit">{t["search_btn"]}</button></form>\n'
        f'{f"<div class='chips'>{chips}</div>" if chips else ""}\n'
        f'{build_data_callout(domain, lang)}'
        f'</div>\n</section>\n'
    )
    if cat_tiles:
        h += (
            f'<section class="section" id="categories">\n<div class="wrap">\n'
            f'<div class="sec-head"><div><p class="eyebrow">{t["cat_eyebrow"]}</p><h2>{t["cat_h"]}</h2></div><p>{t["cat_p"]}</p></div>\n'
            f'<ul class="tiles">{"".join(cat_tiles)}</ul>\n</div>\n</section>\n'
        )
    if feat_tiles:
        h += (
            f'<section class="section soft" id="featured">\n<div class="wrap">\n'
            f'<div class="sec-head"><div><p class="eyebrow">{t["feat_eyebrow"]}</p><h2>{t["feat_h"]}</h2></div><p>{t["feat_p"]}</p></div>\n'
            f'<ul class="tiles guides">{"".join(feat_tiles)}</ul>\n</div>\n</section>\n'
        )
    if dir_sec:
        compat_map = [
            ("hero-search", '<form id="hero-search"><input type="search"></form>'),
            ("hero-q", '<input id="hero-q" type="search">'), ("q", '<input id="q" type="search">'),
            ("hero-emirate", '<select id="hero-emirate"></select>'),
            ("stat-schools", '<span id="stat-schools"></span>'),
            ("stat-curr", '<span id="stat-curr"></span>'),
            ("stat-fees", '<span id="stat-fees"></span>'),
            ("emirate-cards", '<div id="emirate-cards"></div>'),
            ("curr-chips", '<div id="curr-chips"></div>'),
            ("cmp-n", '<div class="compare-bar"><span id="cmp-n"></span><a id="cmp-go"></a><button id="cmp-clear"></button></div>'),
            ("stat-projects", '<span id="stat-projects"></span>'),
            ("stat-dev", '<span id="stat-dev"></span>'),
            ("stat-price", '<span id="stat-price"></span>'),
            ("country-cards", '<div id="country-cards"></div>'),
            ("em-cards", '<div id="em-cards"></div>'),
            ("tray", '<div id="tray"><div class="slots"></div><a class="go"></a></div>'),
        ]
        compat_els = [frag for cid, frag in compat_map if f'id="{cid}"' not in dir_sec and f"id='{cid}'" not in dir_sec]
        if 'filters-toggle' not in dir_sec:
            compat_els.append('<button class="filters-toggle" type="button"></button>')
        h += dir_sec + f'<div hidden aria-hidden="true" style="display:none">{"".join(compat_els)}</div>\n'
    h += (
        f'<section class="section">\n<div class="wrap">\n<div class="about">\n'
        f'<div><p class="eyebrow">{t["about_eyebrow"]}</p><h2>{t["about_h"]}</h2><p>{E(desc)}</p>'
        f'<p style="margin-top:14px"><a class="more" href="{about_href}">{t["about_link"]}</a></p></div>\n'
        f'<ul class="pillars">{pillars}</ul>\n</div>\n</div>\n</section>\n'
        f'{build_newsletter_section(domain, lang)}'
        '<div id="wa-neighbourhood-map"></div><script src="https://infinitle.com/assets/js/wa-map-widget.js" defer></script>'
        f'{build_network_section(domain, lang)}</main>\n'
    )
    dir_photo_js = build_directory_photo_js(domain, lang) if dir_sec else ""
    h += build_footer(domain, cfg, lang, 0, HOME_SEARCH_JS + dir_photo_js + body_scripts)
    open(os.path.join(ROOT, rel_path), "w", encoding="utf-8").write(h)

def transform_inner(domain, cfg, rel_path, lang, nav_items):
    orig = open(os.path.join(ROOT, rel_path), encoding="utf-8", errors="replace").read()
    parts = rel_path.split("/")
    depth_root = len(parts) - 1
    depth_lang = (depth_root - 1) if lang == "ar" else depth_root
    tm = re.search(r"<title>(.*?)</title>", orig, re.S | re.I)
    title = strip_tags(tm.group(1)) if tm else domain

    # Extract <main>...</main> (or body minus header/footer/scripts)
    mm = re.search(r"<main[^>]*>(.*?)</main>", orig, re.S | re.I)
    if mm:
        main_inner = mm.group(1)
    else:
        bm = re.search(r"<body[^>]*>(.*?)</body>", orig, re.S | re.I)
        main_inner = bm.group(1) if bm else orig
        main_inner = re.sub(r"<header[^>]*>.*?</header>", "", main_inner, flags=re.S | re.I)
        main_inner = re.sub(r"<footer[^>]*>.*?</footer>", "", main_inner, flags=re.S | re.I)
        main_inner = re.sub(r"<script\b[^>]*>.*?</script>", "", main_inner, flags=re.S | re.I)

    # Strip any duplicate network bar inside main
    main_inner = re.sub(r'<nav[^>]+class="[^"]*inf-net[^"]*"[^>]*>.*?</nav>', "", main_inner, flags=re.S | re.I)
    # Strip scripts that were inside <main> so we don't duplicate them (extract_body_scripts preserves all body scripts)
    main_inner = re.sub(r"<script\b[^>]*>.*?</script>", "", main_inner, flags=re.S | re.I)
    body_scripts = extract_body_scripts(orig)

    # Inject real photos into static card/tile elements on inner pages that do not already have an <img>
    inner_used = set()
    CARD_RE = re.compile(
        r'(<(?:a|div|article|li)\b[^>]*\bclass="[^"]*\b(?:tile|card-item|gcard|pcard|guide-card|district-card|cat-card|zone-card|venue-card|school-card|clinic-card|project-card)\b[^"]*"[^>]*>)(.*?)(</(?:a|div|article|li)>)',
        re.S | re.I,
    )
    def _add_inner_photo(m):
        open_tag, body, close_tag = m.group(1), m.group(2), m.group(3)
        if "<img" in body.lower() or "tile-media" in body or "card-media" in body:
            return m.group(0)
        txt = strip_tags(body)[:120]
        sl = pick_photo(domain, txt, inner_used)
        alt = (txt[:70] + " — " + domain) if txt else domain
        media = f'<span class="card-media"><img src="{TILE_BASE}{sl}.webp" alt="{E(alt)}" width="600" height="400" loading="lazy" decoding="async"></span>'
        return open_tag + media + body + close_tag
    main_inner = CARD_RE.sub(_add_inner_photo, main_inner)

    h = build_head(domain, cfg, lang, depth_root, title, extract_head_seo(orig))
    h += build_header(domain, cfg, lang, depth_lang, nav_items, alt_for(rel_path, lang))
    orig_main_id = re.search(r'<main\b[^>]*\bid="([^"]+)"', orig, re.I)
    main_id = orig_main_id.group(1) if orig_main_id else "main"
    founder_about = build_founder_block(lang, "about") if os.path.basename(rel_path) == "about.html" else ""
    h += f'<main id="{main_id}">\n{main_inner.strip()}\n{founder_about}</main>\n'
    h += build_footer(domain, cfg, lang, depth_lang, build_directory_photo_js(domain, lang) + body_scripts)
    open(os.path.join(ROOT, rel_path), "w", encoding="utf-8").write(h)


# ---- Infinitle network site 19: update legacy lists and counts at build time ----
def sync_site18(h, lang):
    import json as _json
    ar = lang == "ar"
    replacements = [
        ("and all 17 Infinitle UAE publications", "and all 19 Infinitle network publications"),
        ("and all 18 Infinitle network publications", "and all 19 Infinitle network publications"),
        ("from 17 UAE sites in one briefing", "from 19 Infinitle network sites in one briefing"),
        ("from 18 Infinitle network sites in one briefing", "from 19 Infinitle network sites in one briefing"),
        ("من 17 موقعاً إماراتياً في رسالة واحدة", "من 19 موقعاً في شبكة Infinitle في رسالة واحدة"),
        ("17-site Infinitle network", "19-site Infinitle network"),
        ("17-site <strong>Infinitle</strong> network", "19-site <strong>Infinitle</strong> network"),
        ("17 Independent UAE &amp; Gulf Guides", "19 Independent UAE, Gulf &amp; Middle East Guides"),
        ("17 Independent UAE & Gulf Guides", "19 Independent UAE, Gulf & Middle East Guides"),
        ("17 independent UAE &amp; Gulf publications", "19 independent UAE, Gulf &amp; Middle East publications"),
        ("17 independent uae &amp; gulf publications", "19 independent uae, gulf &amp; middle east publications"),
        ("17 independent UAE & Gulf publications", "19 independent UAE, Gulf & Middle East publications"),
        ("17 independent uae & gulf publications", "19 independent uae, gulf & middle east publications"),
        ("مواقع شبكة Infinitle الـ 17", "مواقع شبكة Infinitle الـ 19"),
        ("المكوّنة من 17 موقعاً", "المكوّنة من 19 موقعاً"),
        ("المواقع الـ 17 المستقلة في شبكة", "المواقع الـ 19 المستقلة في شبكة"),
        ("المواقع الـ 17 المستقلة في شبكة", "المواقع الـ 19 المستقلة في شبكة"),
        ("شبكة Infinitle — 17 موقعاً مستقلاً في الإمارات والخليج", "شبكة Infinitle — 19 موقعاً مستقلاً في الإمارات والخليج والشرق الأوسط"),
        ("شبكة Infinitle: 17 دليلاً مستقلاً في الإمارات والخليج", "شبكة Infinitle: 19 دليلاً مستقلاً في الإمارات والخليج والشرق الأوسط"),
        ("18-site Infinitle network", "19-site Infinitle network"),
        ("18-site network", "19-site network"),
        ("18 sites", "19 sites"),
        ("18 Independent UAE, Gulf &amp; Middle East Guides", "19 Independent UAE, Gulf &amp; Middle East Guides"),
        ("18 independent UAE, Gulf &amp; Middle East publications", "19 independent UAE, Gulf &amp; Middle East publications"),
        ("مواقع شبكة Infinitle الـ 18", "مواقع شبكة Infinitle الـ 19"),
        ("المكوّنة من 18 موقعاً", "المكوّنة من 19 موقعاً"),
    ]
    for old, new in replacements:
        h = h.replace(old, new)

    def add_list(m):
        block = m.group(0)
        sisters = [("middleeastagent.com", "أدلة دول الشرق الأوسط" if ar else "Middle East country guides"),
                   ("westasia.ai", "أدلة دول غرب آسيا" if ar else "West Asia country guides")]
        missing = [(d, lbl) for d, lbl in sisters if d not in block]
        if not missing:
            return block
        # Only complete network lists; leave partial lists such as data sources alone.
        domains = [d for d, _, _ in NETWORK if d != "infinitle.com"]
        low = block.lower()
        if sum(1 for d in domains if d in low) < 15:
            return block
        item = re.search(r'<li\b[^>]*>(?:(?!</li>).)*?href="https://arabcamelracing\.com/(?:ar/)?"(?:(?!</li>).)*?</li>', block, re.S)
        if not item:
            return block
        old = item.group(0)
        if " — " not in old:
            return block
        insert = ""
        for dom, lbl in missing:
            # Copy the existing item structure, replacing its domain and topic.
            # westasia.ai is English-only, so never link its /ar/ path.
            href = "https://" + dom + ("/ar/" if ar and dom != "westasia.ai" else "/")
            new = re.sub(r'href="https://arabcamelracing\.com/(?:ar/)?"', 'href="' + href + '"', old, count=1)
            stem, _, tld = dom.partition(".")
            new = new.replace("arabcamelracing<wbr>.com", stem + "<wbr>." + tld).replace("arabcamelracing.com", dom)
            insert += new.split(" — ", 1)[0] + " — " + lbl + "</li>"
        return block[:item.end()] + insert + block[item.end():]

    h = re.sub(r"<ul\b[^>]*>.*?</ul>", add_list, h, flags=re.S)

    def schema(m):
        try:
            data = _json.loads(m.group(2))
        except Exception:
            return m.group(0)
        changed = [False]
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("subOrganization", "sameAs", "hasPart") and isinstance(v, list):
                        txt = _json.dumps(v, ensure_ascii=False)
                        domains = [d for d, _, _ in NETWORK if d != "infinitle.com"]
                        if sum(1 for d in domains if d in txt.lower()) >= 10:
                            last = next((x for x in v if "arabcamelracing.com" in _json.dumps(x).lower()), None)
                            for _dom in ("middleeastagent.com", "westasia.ai"):
                                if _dom in txt:
                                    continue
                                if isinstance(last, str):
                                    v.append("https://" + _dom + "/")
                                    changed[0] = True
                                elif isinstance(last, dict):
                                    v.append({"@type": "Organization", "@id": "https://" + _dom + "/#organization",
                                              "name": _dom, "url": "https://" + _dom + "/"})
                                    changed[0] = True
                    walk(v)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(data)
        if not changed[0]:
            return m.group(0)
        return m.group(1) + _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + m.group(3)

    return re.sub(r'(<script[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)', schema, h, flags=re.S | re.I)


def main():
    domain = detect_domain()
    cfg = SITES[domain]
    en_home = open(os.path.join(ROOT, "index.html"), encoding="utf-8", errors="replace").read()
    nav_en = extract_nav(en_home, "en")
    ar_home_p = os.path.join(ROOT, "ar", "index.html")
    nav_ar = extract_nav(open(ar_home_p, encoding="utf-8", errors="replace").read(), "ar") if os.path.exists(ar_home_p) else []
    if os.path.exists(os.path.join(ROOT, "data.html")) and not any(h == "data.html" for _, h in nav_en):
        nav_en.append(("Data", "data.html"))
    if os.path.exists(os.path.join(ROOT, "ar", "data.html")) and not any(h == "data.html" for _, h in nav_ar):
        nav_ar.append(("البيانات", "data.html"))


    html_files = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for f in files:
            if f.endswith(".html"):
                rel = os.path.relpath(os.path.join(root, f), ROOT).replace("\\", "/")
                html_files.append(rel)

    count = 0
    for rel in sorted(html_files):
        lang = "ar" if (rel == "ar/index.html" or rel.startswith("ar/")) else "en"
        nav = nav_ar if lang == "ar" else nav_en
        if rel in ("index.html", "ar/index.html"):
            transform_home(domain, cfg, rel, lang, nav)
        else:
            transform_inner(domain, cfg, rel, lang, nav)
        _p = os.path.join(ROOT, rel)
        with open(_p, encoding="utf-8") as _f:
            _h = _f.read()
        _synced = sync_site18(_h, lang)
        if _synced != _h:
            with open(_p, "w", encoding="utf-8") as _f:
                _f.write(_synced)
        count += 1
    apply_logo_removal_sweep(ROOT)
    print(f"{domain}: redesigned {count} HTML pages cleanly.")

"""Sourced country overview for middleeastagent.com, retrieved 26 December 2026."""
import html as _html
import json as _json

MEA_DATA = {'uae': {'iso': 'ARE', 'population': 11513149, 'year': '2025', 'currency_en': 'UAE dirham', 'currency_ar': 'درهم إماراتي', 'code': 'AED', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/united-arab-emirates/'}, 'saudi-arabia': {'iso': 'SAU', 'population': 36973555, 'year': '2025', 'currency_en': 'Saudi riyal', 'currency_ar': 'ريال سعودي', 'code': 'SAR', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/saudi-arabia/'}, 'qatar': {'iso': 'QAT', 'population': 2873401, 'year': '2025', 'currency_en': 'Qatari riyal', 'currency_ar': 'ريال قطري', 'code': 'QAR', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/qatar/'}, 'kuwait': {'iso': 'KWT', 'population': 4865298, 'year': '2025', 'currency_en': 'Kuwaiti dinar', 'currency_ar': 'دينار كويتي', 'code': 'KWD', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/kuwait/'}, 'bahrain': {'iso': 'BHR', 'population': 1603260, 'year': '2025', 'currency_en': 'Bahraini dinar', 'currency_ar': 'دينار بحريني', 'code': 'BHD', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/bahrain/'}, 'oman': {'iso': 'OMN', 'population': 5494691, 'year': '2025', 'currency_en': 'Omani rial', 'currency_ar': 'ريال عُماني', 'code': 'OMR', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/oman/'}, 'egypt': {'iso': 'EGY', 'population': 118365995, 'year': '2025', 'currency_en': 'Egyptian pound', 'currency_ar': 'جنيه مصري', 'code': 'EGP', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/egypt/'}, 'jordan': {'iso': 'JOR', 'population': 11520684, 'year': '2025', 'currency_en': 'Jordanian dinar', 'currency_ar': 'دينار أردني', 'code': 'JOD', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/jordan/'}, 'lebanon': {'iso': 'LBN', 'population': 5849421, 'year': '2025', 'currency_en': 'Lebanese pound', 'currency_ar': 'ليرة لبنانية', 'code': 'LBP', 'language_en': 'Arabic', 'language_ar': 'العربية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/lebanon/'}, 'iraq': {'iso': 'IRQ', 'population': 47020774, 'year': '2025', 'currency_en': 'Iraqi dinar', 'currency_ar': 'دينار عراقي', 'code': 'IQD', 'language_en': 'Arabic, Kurdish', 'language_ar': 'العربية والكردية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/iraq/'}, 'turkey': {'iso': 'TUR', 'population': 85878556, 'year': '2025', 'currency_en': 'Turkish lira', 'currency_ar': 'ليرة تركية', 'code': 'TRY', 'language_en': 'Turkish', 'language_ar': 'التركية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/turkey/'}, 'morocco': {'iso': 'MAR', 'population': 38430770, 'year': '2025', 'currency_en': 'Moroccan dirham', 'currency_ar': 'درهم مغربي', 'code': 'MAD', 'language_en': 'Arabic, Tamazight', 'language_ar': 'العربية والأمازيغية', 'cia': 'https://www.cia.gov/the-world-factbook/countries/morocco/'}}
MEA_SORT_JS = "<script>\n(function(){\n  var tbl=document.getElementById('dataset-table'); if(!tbl)return;\n  var tbody=tbl.tBodies[0], ths=[].slice.call(tbl.tHead.rows[0].cells);\n  var filter=document.getElementById('dataset-filter'), count=document.getElementById('dataset-count');\n  var ar=/^ar\\b/i.test(document.documentElement.lang||'');\n  function updateCount(){\n    if(!count)return;\n    var vis=[].slice.call(tbody.rows).filter(function(r){return !r.hidden;}).length;\n    count.textContent=ar?(vis+' صف معروض'):(vis+' rows shown');\n  }\n  ths.forEach(function(th,idx){\n    if(!th.hasAttribute('data-sort'))return;\n    th.setAttribute('tabindex','0');\n    function doSort(){\n      var dir=th.getAttribute('aria-sort')==='ascending'?'descending':'ascending';\n      ths.forEach(function(h){h.removeAttribute('aria-sort');});\n      th.setAttribute('aria-sort',dir);\n      var isNum=th.getAttribute('data-sort')==='num';\n      var rows=[].slice.call(tbody.rows);\n      rows.sort(function(a,b){\n        var av=a.cells[idx].getAttribute('data-val')||a.cells[idx].textContent.trim();\n        var bv=b.cells[idx].getAttribute('data-val')||b.cells[idx].textContent.trim();\n        if(isNum){\n          var an=parseFloat(av), bn=parseFloat(bv);\n          if(isNaN(an))an=-1e18; if(isNaN(bn))bn=-1e18;\n          return dir==='ascending'?an-bn:bn-an;\n        }\n        return dir==='ascending'?av.localeCompare(bv):bv.localeCompare(av);\n      });\n      rows.forEach(function(r){tbody.appendChild(r);});\n    }\n    th.addEventListener('click',doSort);\n    th.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();doSort();}});\n  });\n  if(filter){\n    filter.addEventListener('input',function(){\n      var q=filter.value.trim().toLowerCase();\n      [].slice.call(tbody.rows).forEach(function(r){\n        r.hidden=!!q&&r.textContent.toLowerCase().indexOf(q)===-1;\n      });\n      updateCount();\n    });\n  }\n  updateCount();\n})();\n</script>"

def mea_data_content(lang, countries):
    ar = lang == "ar"
    T = lambda en, a: a if ar else en
    E = _html.escape
    title = T("Middle East Country Overview", "نظرة عامة على دول الشرق الأوسط")
    desc = T("Population, capital, currency and official languages for the 12 countries covered by middleeastagent.com, based on World Bank data and the CIA World Factbook.",
             "عدد السكان والعاصمة والعملة واللغات الرسمية للدول الاثنتي عشرة التي يغطيها middleeastagent.com، استناداً إلى بيانات البنك الدولي وكتاب حقائق العالم الصادر عن وكالة الاستخبارات المركزية الأمريكية.")
    canon = "https://middleeastagent.com/" + ("ar/" if ar else "") + "data.html"
    sources = [
        ("World Bank — Population, total (SP.POP.TOTL)", "البنك الدولي — إجمالي عدد السكان (SP.POP.TOTL)", "https://data.worldbank.org/indicator/SP.POP.TOTL"),
        ("World Bank — Country API (capitals)", "البنك الدولي — بيانات الدول (العواصم)", "https://api.worldbank.org/v2/country/ARE;SAU;QAT;KWT;BHR;OMN;EGY;JOR;LBN;IRQ;TUR;MAR?format=json"),
        ("CIA World Factbook", "كتاب حقائق العالم — وكالة الاستخبارات المركزية الأمريكية", "https://www.cia.gov/the-world-factbook/"),
        ("ISO 4217 currency codes — SIX (maintenance agency)", "رموز العملات ISO 4217 — وكالة الصيانة SIX", "https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html"),
    ]
    trs=[]
    for c in countries:
        d=MEA_DATA[c[0]]
        wb="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=" + {"ARE":"AE","SAU":"SA","QAT":"QA","KWT":"KW","BHR":"BH","OMN":"OM","EGY":"EG","JOR":"JO","LBN":"LB","IRQ":"IQ","TUR":"TR","MAR":"MA"}[d["iso"]]
        trs.append(
          f'<tr><td><a href="{c[0]}.html">{E(c[2] if ar else c[1])}</a></td>'
          f'<td data-val="{d["population"]}"><span dir="ltr">{d["population"]:,}</span></td>'
          f'<td>{E(c[4] if ar else c[3])}</td>'
          f'<td>{E(d["currency_ar"] if ar else d["currency_en"])} (<span dir="ltr">{d["code"]}</span>)</td>'
          f'<td>{E(d["language_ar"] if ar else d["language_en"])}</td>'
          f'<td><a href="{E(wb)}" target="_blank" rel="noopener noreferrer">{T("World Bank","البنك الدولي")}</a> · '
          f'<a href="{E(d["cia"])}" target="_blank" rel="noopener noreferrer">{T("CIA World Factbook","كتاب حقائق العالم")}</a></td></tr>'
        )
    cols=[(T("Country","الدولة"),"str"),(T("Population (2025)","عدد السكان (2025)"),"num"),(T("Capital","العاصمة"),"str"),(T("Currency","العملة"),"str"),(T("Official language(s)","اللغة أو اللغات الرسمية"),"str"),(T("Sources","المصادر"),None)]
    ths="".join((f'<th scope="col" data-sort="{typ}">{E(label)}</th>' if typ else f'<th scope="col">{E(label)}</th>') for label,typ in cols)
    total=sum(d["population"] for d in MEA_DATA.values())
    src="".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener noreferrer">{E(a if ar else en)}</a></li>' for en,a,u in sources)
    ph=T("Filter table rows...","ابحث أو صفّ الجدول...")
    body=f"""<section class="data-hero">
  <div class="wrap">
    <p class="eyebrow">{T("Sourced Dataset","بيانات موثّقة")} · <span dir="ltr">middleeastagent.com</span></p>
    <h1>{E(title)}</h1>
    <p class="lead">{E(desc)}</p>
    <div class="data-meta"><span>{T("Last updated: 26 December 2026","آخر تحديث: 26 ديسمبر 2026")}</span><span>{T("12 verified rows","12 سجل موثّق")}</span><span dir="ltr">middleeastagent.com</span></div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="data-kpis"><div class="data-kpi"><b>12</b><span>{T("Countries","دولة")}</span></div><div class="data-kpi"><b dir="ltr">{total:,}</b><span>{T("Combined population (2025)","إجمالي عدد السكان (2025)")}</span></div><div class="data-kpi"><b>12</b><span>{T("National currencies","عملة وطنية")}</span></div><div class="data-kpi"><b>2025</b><span>{T("Population reference year","سنة بيانات السكان")}</span></div></div>
    <div class="data-tools"><input id="dataset-filter" type="search" placeholder="{ph}" aria-label="{ph}"><span id="dataset-count" class="data-count"></span></div>
    <p style="font-size:13px;color:var(--muted,#525A66);margin:0 0 10px">{T("Click any column header to sort ascending or descending.","اضغط على أي عنوان عمود للفرز تصاعدياً أو تنازلياً.")}</p>
    <div class="data-table-wrap"><table id="dataset-table" class="data-table"><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>
    <div class="data-grid2">
      <div class="data-card"><h2>{T("Methodology & verification","المنهجية والتحقق")}</h2>
      <p>{T("Population figures are the World Bank's 2025 values (indicator SP.POP.TOTL, updated 16 December 2026), retrieved on 26 December 2026. Capitals are from the World Bank and were checked against the CIA World Factbook. Currencies and official languages are from the CIA World Factbook; currency codes follow ISO 4217. Other languages are also widely spoken in several of these countries. In Iraq, Turkmen and Syriac are also recognised as official languages in areas where their speakers are present.","أرقام السكان هي قيم البنك الدولي لعام 2025 (المؤشر SP.POP.TOTL، المحدّث في 16 ديسمبر 2026)، وتم استرجاعها في 26 ديسمبر 2026. العواصم مأخوذة من البنك الدولي وتم التحقق منها بمقارنتها بكتاب حقائق العالم. العملات واللغات الرسمية مأخوذة من كتاب حقائق العالم، ورموز العملات وفق معيار ISO 4217. وتُستخدم لغات أخرى على نطاق واسع في عدد من هذه الدول. وفي العراق، يُعترف أيضاً بالتركمانية والسريانية لغتين رسميتين في المناطق التي يتواجد فيها الناطقون بهما.")}</p></div>
      <div class="data-card"><h2>{T("Official & independent sources","المصادر الرسمية والمستقلة")}</h2><ul>{src}</ul></div>
    </div>
  </div>
</section>
"""
    ld={"@context":"https://schema.org","@type":"Dataset","name":title,"description":desc,"url":canon,
        "inLanguage":lang,"dateModified":"2026-12-26","temporalCoverage":"2025","isAccessibleForFree":True,"license":"https://creativecommons.org/licenses/by-nc/4.0/",
        "creator":{"@type":"Organization","name":"Infinitle","url":"https://infinitle.com/"},
        "publisher":{"@type":"Organization","name":"middleeastagent.com","url":"https://middleeastagent.com/"},
        "spatialCoverage":[{"@type":"Place","name":c[2] if ar else c[1]} for c in countries],
        "variableMeasured":[T("Population","عدد السكان"),T("Capital","العاصمة"),T("Currency","العملة"),T("Official language(s)","اللغة أو اللغات الرسمية")],
        "citation":[u for _,_,u in sources]}
    return title,desc,body,ld



# ---- middleeastagent.com: Middle East expansion hub ----
import json

MEA = "middleeastagent.com"
MEA_CFG = dict(
    id="middleeastagent",
    brand='middleeastagent<span>.com</span>',
    accent="#1F4E8C", ink="#163A6B", soft="#E8EFF8",
    en="The Middle East expansion of the independent Infinitle network: 12 live country guides across 17 specialist topics each, in 5 languages.",
    ar="امتداد شبكة Infinitle المستقلة في الشرق الأوسط: 12 دليلاً حيّاً للدول عبر 17 موضوعاً متخصصاً لكل دولة، بخمس لغات.",
)

# slug, English, Arabic, capital EN, capital AR, intro EN, intro AR, photo EN, photo AR
COUNTRIES = [
 ("uae","United Arab Emirates","الإمارات العربية المتحدة","Abu Dhabi","أبوظبي",
  "The United Arab Emirates, whose capital is Abu Dhabi, is where the Infinitle network began. All of our UAE guides are live, from international schools and property to business, culture and technology.",
  "الإمارات العربية المتحدة، وعاصمتها أبوظبي، هي نقطة انطلاق شبكة Infinitle. جميع أدلتنا عن الإمارات متاحة الآن، وتشمل المدارس الدولية والعقارات والأعمال والثقافة والتكنولوجيا.",
  "Dubai skyline and Burj Khalifa","أفق دبي وبرج خليفة"),
 ("saudi-arabia","Saudi Arabia","المملكة العربية السعودية","Riyadh","الرياض",
  "Saudi Arabia, whose capital is Riyadh, lies between the Red Sea and the Arabian Gulf. It is home to Makkah and Madinah, as well as the historic districts of Diriyah and the heritage sites of AlUla.",
  "تقع المملكة العربية السعودية، وعاصمتها الرياض، بين البحر الأحمر والخليج العربي. تضم المملكة مكة المكرمة والمدينة المنورة، إلى جانب أحياء الدرعية التاريخية ومواقع التراث في العلا.",
  "Riyadh skyline","أفق الرياض"),
 ("qatar","Qatar","قطر","Doha","الدوحة",
  "Qatar is a peninsula on the Arabian Gulf, and its capital is Doha. The city's waterfront Corniche connects views of West Bay with landmarks such as the Museum of Islamic Art, near the traditional market of Souq Waqif.",
  "قطر شبه جزيرة على الخليج العربي، وعاصمتها الدوحة. يطل كورنيش الدوحة على الخليج الغربي ومعالم مثل متحف الفن الإسلامي، بالقرب من السوق التقليدي سوق واقف.",
  "Doha skyline from the Corniche","أفق الدوحة من الكورنيش"),
 ("kuwait","Kuwait","الكويت","Kuwait City","مدينة الكويت",
  "Kuwait lies at the northwestern end of the Arabian Gulf, and its capital is Kuwait City. The Kuwait Towers are a well-known landmark on the city's seafront.",
  "تقع الكويت في الطرف الشمالي الغربي من الخليج العربي، وعاصمتها مدينة الكويت. وتُعد أبراج الكويت من أبرز المعالم على الواجهة البحرية للمدينة.",
  "Kuwait City skyline","أفق مدينة الكويت"),
 ("bahrain","Bahrain","البحرين","Manama","المنامة",
  "Bahrain is an island kingdom in the Arabian Gulf, linked to Saudi Arabia by the King Fahd Causeway. Its capital is Manama, and the country has a long history of pearling and maritime trade.",
  "البحرين مملكة جزرية في الخليج العربي، يربطها جسر الملك فهد بالمملكة العربية السعودية. عاصمتها المنامة، ولها تاريخ طويل في صيد اللؤلؤ والتجارة البحرية.",
  "Bahrain Bay, Manama","خليج البحرين، المنامة"),
 ("oman","Oman","عُمان","Muscat","مسقط",
  "Oman occupies the southeastern part of the Arabian Peninsula, and its capital is Muscat. The country's coastline, mountains and historic forts reflect a long maritime and trading heritage.",
  "تقع عُمان في الجزء الجنوبي الشرقي من شبه الجزيرة العربية، وعاصمتها مسقط. وتعكس سواحلها وجبالها وقلاعها التاريخية إرثاً بحرياً وتجارياً عريقاً.",
  "Muttrah coastline, Muscat","ساحل مطرح، مسقط"),
 ("egypt","Egypt","مصر","Cairo","القاهرة",
  "Egypt spans the northeast corner of Africa and the Sinai Peninsula, and its capital is Cairo. The Nile runs through the country, which is home to the pyramids of Giza and the temples of Luxor.",
  "تمتد مصر في الركن الشمالي الشرقي من أفريقيا وتشمل شبه جزيرة سيناء، وعاصمتها القاهرة. يجري نهر النيل عبر البلاد، التي تضم أهرامات الجيزة ومعابد الأقصر.",
  "Pyramids of Giza","أهرامات الجيزة"),
 ("jordan","Jordan","الأردن","Amman","عمّان",
  "Jordan lies in the Levant, and its capital is Amman. Its landscapes and heritage include the ancient city of Petra, the desert of Wadi Rum and the shores of the Dead Sea.",
  "يقع الأردن في بلاد الشام، وعاصمته عمّان. ومن معالمه الطبيعية والتراثية مدينة البتراء الأثرية وصحراء وادي رم وشواطئ البحر الميت.",
  "Al-Khazneh, Petra","الخزنة، البتراء"),
 ("lebanon","Lebanon","لبنان","Beirut","بيروت",
  "Lebanon lies on the eastern coast of the Mediterranean Sea, and its capital is Beirut. Its mountains, coastal cities and historic sites such as Byblos and Baalbek are central to its heritage.",
  "يقع لبنان على الساحل الشرقي للبحر الأبيض المتوسط، وعاصمته بيروت. وتشكل جباله ومدنه الساحلية ومواقعه التاريخية، مثل جبيل وبعلبك، جزءاً أساسياً من تراثه.",
  "Pigeon Rocks, Beirut","صخرة الروشة، بيروت"),
 ("iraq","Iraq","العراق","Baghdad","بغداد",
  "Iraq, whose capital is Baghdad, covers much of ancient Mesopotamia between the Tigris and Euphrates rivers. Baghdad, Basra, Mosul and Erbil are among its historic cities.",
  "يضم العراق، وعاصمته بغداد، معظم بلاد ما بين النهرين التاريخية بين نهري دجلة والفرات. ومن مدنه التاريخية بغداد والبصرة والموصل وأربيل.",
  "Erbil Citadel","قلعة أربيل"),
 ("turkey","Turkey","تركيا","Ankara","أنقرة",
  "Türkiye spans Anatolia and a smaller part of southeastern Europe, and its capital is Ankara. Istanbul, on the Bosphorus, connects the European and Asian sides of the country.",
  "تمتد تركيا عبر الأناضول وجزء أصغر من جنوب شرق أوروبا، وعاصمتها أنقرة. وتربط إسطنبول، الواقعة على مضيق البوسفور، بين الجانبين الأوروبي والآسيوي للبلاد.",
  "Hagia Sophia, Istanbul","آيا صوفيا، إسطنبول"),
 ("morocco","Morocco","المغرب","Rabat","الرباط",
  "Morocco lies in northwestern Africa on the Atlantic Ocean and the Mediterranean Sea, and its capital is Rabat. The historic medinas of Fez and Marrakesh are part of its cultural heritage.",
  "يقع المغرب في شمال غرب أفريقيا على المحيط الأطلسي والبحر الأبيض المتوسط، وعاصمته الرباط. وتُعد المدينتان العتيقتان في فاس ومراكش من أبرز معالم تراثه الثقافي.",
  "Bahia Palace, Marrakesh","قصر الباهية، مراكش"),
]

TOPICS = [
 ("dubaiite.com","Local heritage & identity","التراث والهوية المحلية"),
 ("internationalschools.ae","International schools","المدارس الدولية"),
 ("gulfproperty.ae","Property & communities","العقارات والمجمعات السكنية"),
 ("finedining.ae","Fine dining","المطاعم الفاخرة"),
 ("uaefz.ae","Free zones & business setup","المناطق الحرة وتأسيس الأعمال"),
 ("antiaging.ae","Aesthetics & anti-aging","التجميل ومكافحة الشيخوخة"),
 ("surgeons.ae","Surgeons, hospitals & health","الجراحة والمستشفيات والصحة"),
 ("oldmoney.ae","Old money & heritage style","العراقة وأناقة التراث"),
 ("elites.ae","Luxury & private services","الخدمات الفاخرة والخاصة"),
 ("dubaimesh.com","Cities & neighbourhoods","المدن والأحياء"),
 ("dubaiboutiques.com","Boutiques & shopping","البوتيكات والتسوق"),
 ("dubaiguidelines.com","City guidelines & etiquette","قواعد المدن وآدابها"),
 ("robos.ae","Robotics","الروبوتات"),
 ("embodied.ae","Embodied AI & humanoids","الذكاء الاصطناعي المجسّد والروبوتات البشرية"),
 ("synth.ae","Lab-grown diamonds","الألماس المزروع مخبرياً"),
 ("ai1.ae","Sovereign AI","الذكاء الاصطناعي السيادي"),
 ("arabcamelracing.com","Camel racing & traditions","سباقات الهجن والتقاليد"),
]

MEA_CSS = """
.mea-hero{display:grid;gap:24px;align-items:center}
.mea-hero figure{margin:0}
.mea-hero img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:18px;border:1px solid var(--line,#E6E8EC)}
.mea-hero figcaption{font-size:12px;color:var(--muted,#525A66);margin-top:6px}
@media(min-width:860px){.mea-hero{grid-template-columns:1.25fr 1fr}}
.mea-tiles .tile{height:100%;aspect-ratio:1/1}
.mea-tiles .tile-media{flex:0 0 54%;aspect-ratio:auto;min-height:0}
.mea-tiles .tile-media img{height:100%}
.mea-tiles .tile-body{padding-top:10px;overflow:hidden}
.mea-tiles .tile h3{margin:0;padding:0}
.mea-tiles .tag.live{color:#166534;background:#E8F5EC}
.mea-tiles .tag.soon{color:var(--accent-ink);background:var(--accent-soft)}
.mea-tiles .tile p{margin-top:4px}
.mea-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.mea-btn{display:inline-flex;align-items:center;justify-content:center;padding:11px 20px;border-radius:999px;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;font-size:14px}
.mea-btn.alt{background:#fff;color:var(--accent-ink);border:1px solid var(--line,#E6E8EC)}
.mea-credits{list-style:none;display:grid;gap:12px}
.mea-credits li{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:12px;padding:14px 16px;overflow-wrap:anywhere;line-height:1.6}
.mea-credits a{color:var(--accent-ink)}
.mea-hero .crumbs{margin-bottom:14px}
[hidden]{display:none!important}
@media(max-width:639px){
 .mea-tiles .tile{aspect-ratio:auto;min-height:100%}
 .mea-tiles .tile-media{flex:none;aspect-ratio:3/2}
 .site-header .brand-logo{height:22px}
 .site-header .brand-name{font-size:12.5px;white-space:normal;overflow:visible;letter-spacing:-.03em}
}
"""

TOPIC_SLUGS = [
    "local-heritage",
    "international-schools",
    "property-communities",
    "fine-dining",
    "free-zones",
    "aesthetics-anti-aging",
    "surgeons-hospitals",
    "old-money-heritage",
    "luxury-private-services",
    "cities-neighbourhoods",
    "boutiques-shopping",
    "city-guidelines",
    "robotics",
    "embodied-ai",
    "lab-grown-diamonds",
    "sovereign-ai",
    "camel-racing",
]

MEA_TOPIC_CSS = """
.mea-prose{max-width:74ch;font-size:16px;line-height:1.72;color:var(--ink,#111827)}
.mea-prose p{margin:0 0 14px}
.mea-prose p:last-child{margin-bottom:0}
.mea-context-note{margin:0 0 20px;padding:14px 18px;border:1px solid var(--line,#E6E8EC);border-inline-start:4px solid var(--accent);border-radius:12px;background:var(--accent-soft);color:var(--ink,#111827);font-size:14.5px;line-height:1.6}
.mea-facts{list-style:none;padding:0;margin:0;display:grid;gap:12px}
@media(min-width:760px){.mea-facts{grid-template-columns:repeat(2,minmax(0,1fr))}}
.mea-facts li{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:12px;padding:14px 16px;font-size:14.5px;line-height:1.6;color:var(--ink,#111827)}
.mea-facts strong{display:block;margin-bottom:4px;color:var(--accent-ink)}
.mea-sources{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.mea-sources li{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:12px;padding:12px 16px;font-size:14px;line-height:1.55;overflow-wrap:anywhere}
.mea-sources a{color:var(--accent-ink);font-weight:600;text-decoration:none}
.mea-sources a:hover{text-decoration:underline}
.mea-sources .src-org{display:block;font-size:12.5px;color:var(--muted,#525A66);margin-top:2px}
.mea-ext{color:var(--accent-ink);font-weight:600;text-decoration:none;white-space:nowrap}
.mea-ext:hover{text-decoration:underline}
.lang-group{display:inline-flex;gap:6px;align-items:center;flex-wrap:wrap}
.lang-group .lang{padding:5px 10px;font-size:13px}
.mea-badge-sq{display:inline-flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:14px;background:var(--accent-soft);color:var(--accent-ink);font-weight:800;font-size:18px;border:1px solid var(--line,#E6E8EC);flex:none}
.mea-topic-head{display:flex;align-items:flex-start;gap:16px}
.mea-disclaimer{font-size:13px;color:var(--muted,#525A66);margin-top:14px;max-width:74ch}
"""

def load_country_data():
    data_dir = os.path.join(ROOT, ".github", "scripts", "data")
    out = {}
    if not os.path.isdir(data_dir):
        return out
    for fn in sorted(os.listdir(data_dir)):
        if fn.endswith(".json"):
            slug = fn[:-5]
            with open(os.path.join(data_dir, fn), encoding="utf-8") as fh:
                out[slug] = json.load(fh)
    return out


_FD_EXPAND_COUNTS = None

def finedining_expand_counts():
    """Rows apply_finedining_expand*() appends to each fine-dining table at deploy."""
    global _FD_EXPAND_COUNTS
    if _FD_EXPAND_COUNTS is None:
        _FD_EXPAND_COUNTS = {}
        p = os.path.join(ROOT, "assets", "finedining-expand.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as fh:
                _FD_EXPAND_COUNTS = {c: len(rs) for c, rs in json.load(fh).items()}
    return _FD_EXPAND_COUNTS

def actual_topic_count(country, slug, td):
    """Entity rows the topic page table actually shows (entries + fine-dining expansion)."""
    n = len(td.get("entries", []))
    if slug == "fine-dining":
        n += finedining_expand_counts().get(country, 0)
    return n

def fix_leading_count(blurb, actual):
    """Tile blurbs must lead with the actual row count, never a stale subset count."""
    if not blurb or not actual:
        return blurb
    return re.sub(r"^\s*[\d\u0660-\u0669\u06f0-\u06f9]+", str(actual), blurb, count=1)

def sync_finedining_counts(h, lang="en"):
    """After expansion rows are appended, make eyebrow + row counter match the table."""
    m = re.search(r"<tbody>(.*?)</tbody>", h, re.S)
    if not m:
        return h
    total = m.group(1).count("<tr")
    if not total:
        return h
    h = re.sub(r'(<span id="dataset-count">)[^<]*?(</span>)',
               lambda mm: mm.group(1) + re.sub(r"^[\d\u0660-\u0669\u06f0-\u06f9]+", str(total), mm.group(0)[len(mm.group(1)):-len(mm.group(2))]) + mm.group(2), h, count=1)
    h = re.sub(r"\d+( verified entries)", str(total) + r"\1", h, count=1)
    h = re.sub(r"\d+( إدراجاً موثّقاً)", str(total) + r"\1", h, count=1)
    h = re.sub(r"(Entrées vérifiées|Doğrulanmış kayıtlar|تۆمارە پشتڕاستکراوەکان) \(\d+\)",
               r"\1 (" + str(total) + ")", h, count=1)
    ctx = {"en": ("Context guide", f"{total} verified entries"),
           "ar": ("دليل سياقي", f"{total} إدراجاً موثّقاً"),
           "fr": ("Note de contexte", f"Entrées vérifiées ({total})"),
           "tr": ("Bağlam notu", f"Doğrulanmış kayıtlar ({total})"),
           "ckb": ("تێبینی دۆخی ناوخۆیی", f"تۆمارە پشتڕاستکراوەکان ({total})")}.get(lang)
    if ctx and ctx[0] in h:
        h = h.replace(ctx[0], ctx[1], 1)
    return h

def mea_main():
    D=MEA; cfg=MEA_CFG
    credits=json.load(open(os.path.join(ROOT,".github","scripts","photo_credits.json"),encoding="utf-8"))
    country_data=load_country_data()
    extra_sitemap_names=[]

    def render(lang, name, title, desc, body, image="uae", country=None, dataset=None, has_table=False, page_langs=None):
        ar=(lang=="ar")
        is_extra=(lang in STRINGS)
        S=STRINGS.get(lang,{})
        T=lambda en,a: a if ar else en
        depth_lang=name.count("/")
        depth_root=depth_lang+(0 if lang=="en" else 1)
        r_lang="../"*depth_lang
        r_root="../"*depth_root
        if page_langs is None:
            page_langs=["en","ar","fr","tr","ckb"]
        def canon(l,n):
            pref="" if l=="en" else (l+"/")
            return "https://"+D+"/"+pref+("" if n=="index.html" else n)
        def rel_to(target_l):
            pref="" if target_l=="en" else (target_l+"/")
            return r_root + pref + name
        _LBL={"en":"EN","ar":"عربي","fr":"FR","tr":"TR","ckb":"کوردی"}
        alt="".join(f'<a href="{rel_to(lc)}" hreflang="{lc}" lang="{lc}"'+(' aria-current="page"' if lc==lang else '')+f'>{_LBL[lc]}</a>' for lc in ["en","ar","fr","tr","ckb"])
        og_loc=LANG_META.get(lang,("English","ltr","en_US"))[2]
        alt_links=[f'<link rel="alternate" hreflang="{l}" href="{canon(l,name)}">' for l in page_langs]
        alt_links.append(f'<link rel="alternate" hreflang="x-default" href="{canon("en",name)}">')
        seo=[
          f'<meta name="description" content="{E(desc)}">',
          f'<meta name="robots" content="index,follow">',
          f'<link rel="canonical" href="{canon(lang,name)}">',
          *alt_links,
          '<meta property="og:type" content="website">',
          f'<meta property="og:site_name" content="{D}">',
          f'<meta property="og:title" content="{E(title)}">',
          f'<meta property="og:description" content="{E(desc)}">',
          f'<meta property="og:url" content="{canon(lang,name)}">',
          f'<meta property="og:locale" content="{og_loc}">',
          f'<meta property="og:image" content="https://{D}/assets/countries/{image}.webp">',
          '<meta name="twitter:card" content="summary_large_image">',
        ]
        ld={"@context":"https://schema.org","@type":"WebSite" if name=="index.html" else "WebPage",
            "name":title,"url":canon(lang,name),"description":desc,"inLanguage":lang,
            "publisher":{"@type":"Organization","name":"Infinitle","url":"https://infinitle.com/"}}
        if dataset is not None:
            ld=dataset
        seo.append('<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace("<","\u003c")+'</script>')
        if is_extra:
            nav=[(S["nav_countries"],r_root+"index.html#countries"),(S["nav_uae"],r_root+"uae.html"),
                 (S["nav_data"],r_root+"data.html"),(S["nav_notify"],"#newsletter"),("infinitle.com","https://infinitle.com/")]
        else:
            nav=[(T("Countries","الدول"),"index.html#countries"),(T("United Arab Emirates","الإمارات"),"uae.html"),
                 (T("Data","البيانات"),"data.html"),(T("Newsletter","النشرة البريدية"),"#newsletter"),("infinitle.com","https://infinitle.com/"+("ar/" if ar else ""))]
        h=build_head(D,cfg,lang,depth_root,title,"\n".join(seo))
        h=h.replace("</style>",MEA_CSS+"\n"+MEA_TOPIC_CSS+"\n</style>",1)
        hdr=build_header(D,cfg,lang,depth_lang,nav,alt)
        if is_extra:
            hdr=hdr.replace(f'href="{r_lang}index.html"',f'href="{r_root}index.html"',1)
            for _,nh in nav:
                if nh.startswith("../"):
                    hdr=hdr.replace(f'href="{r_lang}{nh}"',f'href="{nh}"')
        if len(page_langs)>2:
            sw=[]
            for ol in page_langs:
                if ol==lang:
                    continue
                ol_label=LANG_META[ol][0]
                sw.append(f'<a class="lang" href="{rel_to(ol)}" hreflang="{ol}" lang="{ol}">{E(ol_label)}</a>')
            old_lang_tag=re.search(r'<a class="lang"[^>]*>.*?</a>',hdr)
            if old_lang_tag:
                hdr=hdr.replace(old_lang_tag.group(0),'<span class="lang-group">'+"".join(sw)+'</span>',1)
        h+=hdr
        h+='<main id="main">\n'+body+'\n</main>\n'
        f=build_footer(D,cfg,lang,depth_lang,HOME_SEARCH_JS)
        data_href=(r_root+"data.html") if is_extra else (r_lang+"data.html")
        pc_href=(r_root+"photo-credits.html") if is_extra else (r_lang+"photo-credits.html")
        data_lbl=S["nav_data"] if is_extra else T("Data","البيانات")
        f=f.replace('<nav class="f-links" aria-label="Footer">',f'<nav class="f-links" aria-label="Footer"><a href="{data_href}">'+E(data_lbl)+'</a>',1)
        if dataset is not None or has_table:
            f=f.replace("</body>",MEA_SORT_JS+"</body>",1)
        f=f.replace('href="https://infinitle.com/photo-credits.html"',f'href="{pc_href}"')
        f=f.replace('href="https://infinitle.com/ar/advertise.html"','href="https://infinitle.com/advertise.html"')
        if country:
            f=f.replace(f'<input type="hidden" name="language" value="{lang}">',
                        f'<input type="hidden" name="language" value="{lang}">\n<input type="hidden" name="country" value="{E(country[1])}">')
        h+=f
        pref="" if lang=="en" else (lang+"/")
        path=os.path.join(ROOT,pref+name)
        os.makedirs(os.path.dirname(path),exist_ok=True)
        open(path,"w",encoding="utf-8").write(h)

    def tile(i,href,img,alt,tag,title,blurb,live=False):
        cls="live" if live else "soon"
        inner=(f'<span class="tile-media"><img src="{E(img)}" alt="{E(alt)}" width="600" height="400" loading="lazy" decoding="async"><span class="tile-badge">{i+1:02d}</span></span>'
               f'<span class="tile-body"><span class="tag {cls}">{E(tag)}</span><h3>{E(title)}</h3><p>{blurb}</p></span>')
        return f'<li><a class="tile cat has-img c{i%4+1}" href="{E(href)}" data-search="{E((title+" "+strip_tags(blurb)+" "+tag).lower())}">{inner}</a></li>'

    def newsletter(lang,c=None):
        ar=lang=="ar"
        s=build_newsletter_section(D,lang)
        old_h="اشترك في ملخص شبكة Infinitle" if ar else "Get the shared Infinitle briefing"
        new_h="النشرة البريدية لشبكة Infinitle" if ar else "Infinitle Network Newsletter"
        s=s.replace(f"<h2>{old_h}</h2>",f"<h2>{E(new_h)}</h2>")
        s=re.sub(r'(<div><p class="eyebrow">.*?</p><h2>.*?</h2><p>).*?(</p></div>)',
                 lambda m:m.group(1)+("نشرة موحّدة عبر جميع مواقع شبكة Infinitle الـ 19 (17 دليلاً متخصصاً + middleeastagent.com + westasia.ai): بيانات جديدة وأدلة محدثة وأبرز التحولات — بلا رسائل مزعجة." if ar else "One shared briefing across all 19 Infinitle network publications (17 specialist guides + middleeastagent.com + westasia.ai): new datasets, updated guides, and key shifts — zero spam.")+m.group(2),s,flags=re.S)
        s=s.replace(f'Newsletter signup – {D}',f'Newsletter signup – {D}'+(f' – {c[1]}' if c else ''))
        if c:
            field=f'<input type="hidden" name="language" value="{lang}">'
            s=s.replace(field,field+f'<input type="hidden" name="country" value="{E(c[1])}">')
        return s

    def country_tiles(lang,items):
        ar=lang=="ar";r="../" if ar else ""
        out=[]
        for i,c in enumerate(items):
            live=(c[0]=="uae" or c[0] in country_data)
            name=c[2] if ar else c[1]
            cap=("العاصمة: "+c[4]) if ar else ("Capital: "+c[3])
            if c[0] in country_data:
                n_topics=len(country_data[c[0]].get("topics",{}))
                sub=f"{cap} · {n_topics} دليل متاح" if ar else f"{cap} · {n_topics} live guides"
            elif c[0] == "uae":
                sub=f"{cap} · 17 دليل متاح" if ar else f"{cap} · 17 live guides"
            else:
                sub=cap
            out.append(tile(i,c[0]+".html",f"{r}assets/countries/{c[0]}.webp",c[8] if ar else c[7],
                            ("متاح الآن" if ar else "Live") if live else ("غير متاح" if ar else "Not available"),
                            name,E(sub),live))
        return '<ul class="tiles mea-tiles">'+"".join(out)+"</ul>"

    def sec(id,ey,h2,p,content,soft=False):
        return (f'<section class="section{" soft" if soft else ""}" id="{id}"><div class="wrap">'
                f'<div class="sec-head"><div><p class="eyebrow">{E(ey)}</p><h2>{E(h2)}</h2></div>'
                +(f'<p>{E(p)}</p>' if p else "")+f'</div>{content}</div></section>\n')

    live_gcc_en=[c[1] for c in COUNTRIES[:6] if c[0]=="uae" or c[0] in country_data]
    live_gcc_ar=[c[2] for c in COUNTRIES[:6] if c[0]=="uae" or c[0] in country_data]
    n_live_countries=len([c for c in COUNTRIES if c[0]=="uae" or c[0] in country_data])

    for lang in ["en","ar"]:
        ar=lang=="ar";r="../" if ar else ""
        T=lambda en,a:a if ar else en
        chips="".join(f'<a class="chip c{i%4+1}" href="{c[0]}.html"><i></i>{E(c[2] if ar else c[1])}</a>' for i,c in enumerate(COUNTRIES[:6]))
        ph=T("Find a country…","ابحث عن دولة…")
        gcc_sub_en=(f"Live now: {', '.join(live_gcc_en)} ({len(live_gcc_en)} of 6 GCC countries). Remaining Gulf guides are not yet published." if len(live_gcc_en)<6 else "All 6 Gulf Cooperation Council countries are now live with 17 sourced guides each.")
        gcc_sub_ar=(f"متاح الآن: {'، '.join(live_gcc_ar)} ({len(live_gcc_ar)} من 6 دول خليجية). بقية أدلة الخليج غير متاحة بعد." if len(live_gcc_ar)<6 else "جميع دول مجلس التعاون الخليجي الست متاحة الآن مع 17 دليلاً موثّقاً لكل دولة.")
        home=(
          f'<section class="hero"><div class="wrap mea-hero"><div>'
          f'<p class="eyebrow">{T(f"Infinitle network · {n_live_countries} of 12 countries live",f"شبكة Infinitle · {n_live_countries} من 12 دولة متاحة الآن")}</p>'
          f'<h1>{T("The Middle East, country by country","الشرق الأوسط، دولةً بعد دولة")}</h1>'
          f'<p class="lead">{T("middleeastagent.com brings the independent, source-verified guides of the Infinitle network to the wider Middle East. Explore all 12 live country guides across 17 specialist topics each, in 5 languages.","ينقل موقع middleeastagent.com أدلة شبكة Infinitle المستقلة والموثّقة بالمصادر إلى مختلف دول الشرق الأوسط. استكشف أدلة الدول الـ 12 المتاحة الآن عبر 17 موضوعاً متخصصاً لكل دولة، بخمس لغات.")}</p>'
          f'<form class="search" id="site-search" role="search"><input type="search" placeholder="{ph}" aria-label="{ph}"><button type="submit">{T("Search","بحث")}</button></form>'
          f'<p style="margin:14px 0 4px"><a href="#reviews-board" style="display:inline-block;background:#1F4E8C;color:#fff;font-weight:700;padding:12px 20px;border-radius:999px;text-decoration:none;font-size:16px">{T("⭐ Verified reviews board","⭐ لوحة التقييمات الموثّقة")}</a> <a href="places-of-worship.html" style="display:inline-block;background:#000;color:#fff;border:2px solid #fbbf24;font-weight:700;padding:10px 18px;border-radius:999px;text-decoration:none;font-size:16px;margin-top:8px">{T("🕌 Places of worship &amp; prayer times","🕌 أماكن العبادة وأوقات الصلاة")}</a></p>'
          f'<div class="chips">{chips}</div></div>'
          f'<figure><img src="{r}assets/countries/uae.webp" alt="{T("Dubai skyline and Burj Khalifa","أفق دبي وبرج خليفة")}" width="600" height="400" fetchpriority="high"></figure>'
          f'</div></section>\n'
        )
        home=(open(os.path.join(ROOT,'assets','news-feed-section-ar.html' if ar else 'news-feed-section.html'),encoding='utf-8').read().replace('href="/news/','href="news/').replace('href="news/','href="'+r+'news/') if os.path.exists(os.path.join(ROOT,'assets','news-feed-section.html')) else '')+(f'<a href="places-of-worship.html" style="display:flex;align-items:center;gap:12px;max-width:1100px;margin:10px auto;padding:14px 16px;background:#000;color:#fff;border:2px solid #fbbf24;border-radius:14px;text-decoration:none;box-sizing:border-box"><span style="font-size:28px;line-height:1" aria-hidden="true">🕌⛪🕍</span><span style="flex:1"><strong style="display:block;font-size:18px;line-height:1.25">{T("Places of worship &amp; prayer times","أماكن العبادة وأوقات الصلاة")}</strong><span style="display:block;color:#dbe4f0;font-size:13px;margin-top:2px">{T("Mosques, churches &amp; synagogues · capital prayer times · 2027 religious events — 12 country guides","مساجد وكنائس ومعابد يهودية · أوقات الصلاة في العواصم · المناسبات الدينية 2027 — أدلة 12 دولة")}</span></span><span style="font-size:22px;color:#fbbf24;font-weight:700" aria-hidden="true">{T("→","←")}</span></a>')+home
        home+=open(os.path.join(ROOT,'assets','reviews-board-section.html'),encoding='utf-8').read().replace('src="assets/reviews-board.js"',f'src="{r}assets/reviews-board.js"')
        home+=sec("countries",T("Explore","استكشف"),T("Gulf Cooperation Council","دول مجلس التعاون الخليجي"),
                  T(gcc_sub_en,gcc_sub_ar),
                  country_tiles(lang,COUNTRIES[:6]))
        home+=sec("wider-region",T("Beyond the Gulf","خارج الخليج"),T("The wider Middle East and North Africa","الشرق الأوسط وشمال أفريقيا"),
                  T("All 6 wider Middle East and North Africa countries are now live with 17 sourced guides each.","جميع دول الشرق الأوسط وشمال أفريقيا الست متاحة الآن مع 17 دليلاً موثّقاً لكل دولة."),
                  country_tiles(lang,COUNTRIES[6:]),True)
        home+=f'<section class="section"><div class="wrap"><div class="data-callout"><div><strong>{T("Middle East country data","بيانات دول الشرق الأوسط")}</strong><span>{T("Compare population, capitals, currencies and official languages across 12 countries.","قارن عدد السكان والعواصم والعملات واللغات الرسمية في 12 دولة.")}</span></div><a href="data.html">{T("Explore the dataset","تصفح البيانات")}</a></div></div></section>\n'
        about=(f'<section class="section"><div class="wrap"><div class="about"><div>'
               f'<p class="eyebrow">{T("About","عن الموقع")}</p><h2>{T("One network, growing across the region","شبكة واحدة تتوسع في المنطقة")}</h2>'
               f'<p>{T("Each country receives independent, source-verified guides across the 17 topics covered by the Infinitle network. middleeastagent.com is part of the 19-site Infinitle network and is an independent publication not affiliated with any government. Use the Infinitle Agent search above to search across the network.","تحصل كل دولة على أدلة مستقلة وموثّقة بالمصادر تغطي الموضوعات الـ 17 التي تتناولها شبكة Infinitle. موقع middleeastagent.com جزء من شبكة Infinitle المكوّنة من 19 موقعاً، وهو موقع مستقل وغير تابع لأي جهة حكومية. يتيح بحث Infinitle Agent أعلاه البحث في مواقع الشبكة.")}</p>'
               f'<div class="mea-actions"><a class="mea-btn" href="uae.html">{T("Explore the live UAE guides","استكشف أدلة الإمارات المتاحة")}</a>'
               f'<a class="mea-btn alt" href="https://infinitle.com/advertise.html">{T("Advertise with us","أعلن معنا")}</a></div>'
               f'</div></div></div></section>\n')
        home+=about+'<div id="wa-neighbourhood-map"></div><script src="https://infinitle.com/assets/js/wa-map-widget.js" defer></script>'+newsletter(lang)+build_network_section(D,lang)
        render(lang,"index.html",T("middleeastagent.com — Middle East guides, country by country","middleeastagent.com — أدلة الشرق الأوسط دولةً بعد دولة"),
               T("Explore live, source-verified guides across 12 Middle East countries and 17 specialist topics in 5 languages, part of the Infinitle network.","استكشف الأدلة المستقلة والموثّقة عبر 12 دولة في الشرق الأوسط و17 موضوعاً متخصصاً بخمس لغات، ضمن شبكة Infinitle."),home)

        for c in COUNTRIES:
            c_slug=c[0]
            has_json=c_slug in country_data
            live=(c_slug=="uae" or has_json)
            name=c[2] if ar else c[1]
            cdata=country_data.get(c_slug,{})
            ctopics=cdata.get("topics",{})
            tiles=[]
            for i,(dom,en,a) in enumerate(TOPICS):
                tslug=TOPIC_SLUGS[i]
                title=a if ar else en
                slug=NET_SITE_PHOTO[dom]
                img=TILE_BASE+slug+".webp";alt=title
                if c_slug=="uae":
                    url=f"https://{dom}/"+("ar/" if ar else "")
                    tiles.append(tile(i,url,img,alt,T("Live","متاح الآن"),title,f'<span dir="ltr">{E(dom)}</span>',True))
                elif has_json and tslug in ctopics:
                    td=ctopics[tslug]
                    href=f"{c_slug}/{tslug}.html"
                    n_ent=actual_topic_count(c_slug,tslug,td)
                    is_ctx=td.get("is_context_page",False)
                    if is_ctx and tslug!="fine-dining":
                        blurb=td.get("short_blurb_ar" if ar else "short_blurb_en") or T("Regional & local context guide","دليل سياقي إقليمي ومحلي")
                    else:
                        blurb=fix_leading_count(td.get("short_blurb_ar" if ar else "short_blurb_en"),n_ent) or T(f"{n_ent} verified listings",f"{n_ent} إدراجاً موثّقاً")
                    tiles.append(tile(i,href,img,alt,T("Live","متاح الآن"),title,E(blurb),True))
                else:
                    blurb=T(f"Not yet published for {name}",f"غير متاح بعد — {name}")
                    tiles.append(tile(i,"#newsletter",img,alt,T("Not available","غير متاح"),title,E(blurb),False))
            tiles.append(tile(17,f"{r}{c_slug}-touristic-places.html",f"{r}assets/countries/{c_slug}.webp",T(f"Touristic places in {name}",f"الأماكن السياحية في {name}"),T("Live","متاح الآن"),T("🏛 Touristic places","🏛 الأماكن السياحية"),E(T(f"Verified places to visit in {name}",f"أماكن موثّقة للزيارة في {name}")),True))
            tiles.append(tile(18,f"{r}{c_slug}-places-of-worship.html",f"{r}assets/countries/{c_slug}.webp",T(f"Places of worship in {name}",f"أماكن العبادة في {name}"),T("Live","متاح الآن"),T("🕌⛪🕍 Places of worship","🕌⛪🕍 أماكن العبادة"),E(T("Mosques, churches, synagogues, prayer times and events","مساجد وكنائس ومعابد وأوقات الصلاة والمناسبات")),True))
            intro=c[6] if ar else c[5]
            body=(
              f'<section class="hero"><div class="wrap mea-hero"><div>'
              f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">{D}</a><span>/</span><span>{E(name)}</span></nav>'
              f'<p class="eyebrow">{T("Live · 17 guides","متاح الآن · 17 دليلاً") if live else T("Not yet published","غير متاح بعد")} · {T("Capital","العاصمة")}: {E(c[4] if ar else c[3])}</p>'
              f'<h1>{E(name)}</h1><p class="lead">{E(intro)}</p>'
              f'<div class="mea-actions"><a class="mea-btn" href="#categories">{T("Explore topics","استكشف الموضوعات")}</a>'
              f'<a class="mea-btn" href="{r}{c_slug}-touristic-places.html">🏛 {T("Touristic places","الأماكن السياحية")}</a>'
              f'<a class="mea-btn" href="{r}{c_slug}-places-of-worship.html">🕌⛪🕍 {T("Places of worship","أماكن العبادة")}</a>'
              f'<a class="mea-btn alt" href="#newsletter">{T("Get updates","احصل على التحديثات") if live else T("Notify me","أبلغني")}</a></div></div>'
              f'<figure><img src="{r}assets/countries/{c_slug}.webp" alt="{E(c[8] if ar else c[7])}" width="600" height="400" fetchpriority="high"><figcaption>{E(c[8] if ar else c[7])}</figcaption></figure>'
              f'</div></section>\n'
            )
            cat_sub=(T("All UAE topics are live on the Infinitle network sites.","جميع موضوعات الإمارات متاحة على مواقع شبكة Infinitle.") if c_slug=="uae" else
                     (T(f"All 17 sourced guides for {name} are now live. Every listing is checked against official or independent sources.",f"جميع الأدلة الـ 17 الموثّقة عن {name} متاحة الآن. كل إدراج مراجع من مصادر رسمية أو مستقلة.") if has_json else
                      T(f"Guides for {name} are not yet published. Select a topic to be notified when they launch.",f"أدلة {name} غير متاحة بعد. اختر موضوعاً لتصلك إشعارات عند إطلاقها.")))
            body+=sec("categories",T("Topics","الموضوعات"),T(f"Topics for {name}",f"موضوعات {name}"),cat_sub,'<ul class="tiles mea-tiles">'+"".join(tiles)+"</ul>")
            body+=newsletter(lang,c)
            others="".join(f'<a class="chip c{i%4+1}" href="{o[0]}.html"><i></i>{E(o[2] if ar else o[1])}</a>' for i,o in enumerate(COUNTRIES) if o[0]!=c_slug)
            body+=sec("other-countries",T("Explore","استكشف"),T("Other countries","دول أخرى"),"",f'<div class="chips">{others}</div>',True)
            desc=T(f"{name} on middleeastagent.com: "+("17 live, source-verified guides covering schools, property, fine dining, free zones, healthcare, culture and technology." if live else "guides to schools, property, business, culture and technology are not yet published. Sign up to be notified."),
                   f"{name} على middleeastagent.com: "+("17 دليلاً متاحاً وموثّقاً بالمصادر حول المدارس والعقارات والمطاعم والمناطق الحرة والصحة والثقافة والتكنولوجيا." if live else "أدلة المدارس والعقارات والأعمال والثقافة والتكنولوجيا غير متاحة بعد. سجّل لتصلك إشعارات عند إطلاقها."))
            c_langs=["en","ar","fr","tr","ckb"]
            render(lang,c_slug+".html",T(f"{name} — "+("live guides" if live else "guides not yet published")+f" | {D}",f"{name} — "+("أدلة متاحة" if live else "أدلة غير متاحة بعد")+f" | {D}"),desc,body,c_slug,c,page_langs=c_langs)

            # Render all 17 topic pages for countries with JSON data
            if has_json:
                for i,(dom,en,a) in enumerate(TOPICS):
                    tslug=TOPIC_SLUGS[i]
                    if tslug not in ctopics:
                        continue
                    td=ctopics[tslug]
                    rel_page=f"{c_slug}/{tslug}.html"
                    if lang=="en":
                        extra_sitemap_names.append(rel_page)
                    t_title=a if ar else en
                    page_h1=T(f"{t_title} in {c[1]}",f"{t_title} في {c[2]}")
                    meta_desc=td.get("meta_desc_ar" if ar else "meta_desc_en") or T(
                        f"Independent, source-verified guide to {en.lower()} in {c[1]} on middleeastagent.com.",
                        f"دليل مستقل وموثّق بالمصادر حول {a} في {c[2]} على موقع middleeastagent.com."
                    )
                    entries=td.get("entries",[])
                    is_ctx=td.get("is_context_page",False)
                    intros=td.get("intro_ar" if ar else "intro_en",[])
                    if isinstance(intros,str):
                        intros=[intros]
                    lead_p=intros[0] if intros else meta_desc
                    rest_ps=intros[1:] if len(intros)>1 else []

                    tbody_html=""
                    hero_html=(
                      f'<section class="hero"><div class="wrap">'
                      f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">{D}</a><span>/</span><a href="../{c_slug}.html">{E(name)}</a><span>/</span><span>{E(t_title)}</span></nav>'
                      f'<div class="mea-topic-head"><span class="mea-badge-sq">{i+1:02d}</span><div>'
                      f'<p class="eyebrow">{E(name)} · {T("Context guide","دليل سياقي") if is_ctx else T(f"{len(entries)} verified entries",f"{len(entries)} إدراجاً موثّقاً")}</p>'
                      f'<h1>{E(page_h1)}</h1>'
                      f'<p class="lead">{E(lead_p)}</p>'
                      f'</div></div>'
                      f'<div class="mea-actions">'
                      +(f'<a class="mea-btn" href="#directory">{T("View verified table","عرض الجدول الموثّق")}</a>' if entries else '')
                      +f'<a class="mea-btn alt" href="#facts">{T("Key facts &amp; rules","حقائق وقواعد أساسية")}</a>'
                      +f'<a class="mea-btn alt" href="#sources">{T("Sources","المصادر")}</a>'
                      +f'</div>'
                      +f'<p class="mea-disclaimer">{T("Independent editorial guide published by middleeastagent.com (Infinitle network). Not affiliated with or endorsed by any government authority.","دليل تحريري مستقل صادر عن موقع middleeastagent.com (شبكة Infinitle)، وغير تابع أو معتمد من أي جهة حكومية.")}</p>'
                      +f'</div></section>\n'
                    )
                    tbody_html+=hero_html

                    if rest_ps or is_ctx:
                        overview_inner=""
                        if is_ctx:
                            cnote=td.get("context_note_ar" if ar else "context_note_en") or T(
                                f"Editorial note: This sector is currently nascent or niche in {c[1]}. Rather than padding listings, this page documents the verified regional context and the real institutions or regulations that apply today.",
                                f"ملاحظة تحريرية: يُعد هذا القطاع ناشئاً أو محدوداً حالياً في {c[2]}. بدلاً من إضافة إدراجات غير موثّقة، توثّق هذه الصفحة السياق الإقليمي الفعلي والجهات أو اللوائح المعمول بها اليوم."
                            )
                            overview_inner+=f'<div class="mea-context-note">{E(cnote)}</div>'
                        overview_inner+='<div class="mea-prose">'+"".join(f"<p>{E(p)}</p>" for p in rest_ps)+'</div>'
                        tbody_html+=sec("overview",T("Overview","نظرة عامة"),T(f"How {en.lower()} works in {c[1]}",f"مشهد {a} في {c[2]}"),"",overview_inner)

                    has_tbl=False
                    if entries:
                        has_tbl=True
                        cols=td.get("columns_ar" if ar else "columns_en") or [T("Name","الاسم"),T("Category","الفئة"),T("Location","الموقع"),T("Notes","ملاحظات")]
                        th_html="".join(f'<th data-sort="str">{E(col)}</th>' for col in cols) + f'<th>{T("Official link","الرابط الرسمي")}</th>'
                        rows_html=[]
                        for ent in entries:
                            ename=ent.get("name_ar" if ar else "name_en") or ent.get("name_en","")
                            ecols=ent.get("cols_ar" if ar else "cols_en") or []
                            eurl=ent.get("url","")
                            enote=ent.get("notes_ar" if ar else "notes_en") or ""
                            tds=[f'<td><strong>{E(ename)}</strong></td>']
                            for val in ecols:
                                tds.append(f'<td>{E(str(val))}</td>')
                            # Pad if fewer cols than header-1 (name is col 0)
                            while len(tds)<len(cols):
                                tds.append(f'<td>{E(enote)}</td>' if len(tds)==len(cols)-1 else '<td>—</td>')
                            link_cell=f'<td><a class="mea-ext" href="{E(eurl)}" target="_blank" rel="noopener noreferrer">{T("Official site ↗","الموقع الرسمي ↗")}</a></td>' if eurl else '<td>—</td>'
                            rows_html.append("<tr>"+"".join(tds[:len(cols)])+link_cell+"</tr>")
                        flt_ph=T("Filter table…","تصفية الجدول…")
                        tbl_block=(
                            f'<div class="dt-bar">'
                            f'<input id="dataset-filter" type="search" placeholder="{flt_ph}" aria-label="{flt_ph}">'
                            f'<span id="dataset-count">{len(entries)} {T("rows shown","صف معروض")}</span>'
                            f'</div>'
                            f'<div class="dt-wrap"><table id="dataset-table" class="dt-table">'
                            f'<thead><tr>{th_html}</tr></thead>'
                            f'<tbody>{"".join(rows_html)}</tbody>'
                            f'</table></div>'
                        )
                        tbody_html+=sec("directory",T("Verified directory","الدليل الموثّق"),
                                        T(f"Verified {en.lower()} entries in {c[1]}",f"الإدراجات الموثّقة: {a} في {c[2]}"),
                                        T("Click any column heading to sort. Every link leads to an official or independent reference.","انقر على أي عمود للفرز. جميع الروابط تقود إلى مواقع رسمية أو مراجع مستقلة."),
                                        tbl_block, True)

                    facts=td.get("facts_ar" if ar else "facts_en",[])
                    if facts:
                        flis=[]
                        for fitem in facts:
                            if isinstance(fitem,dict):
                                flis.append(f'<li><strong>{E(fitem.get("title",""))}</strong>{E(fitem.get("text",""))}</li>')
                            else:
                                flis.append(f'<li>{E(str(fitem))}</li>')
                        tbody_html+=sec("facts",T("Regulations &amp; facts","اللوائح والحقائق"),
                                        T(f"Key facts &amp; rules for {c[1]}",f"أبرز الحقائق والقواعد في {c[2]}"),
                                        "",'<ul class="mea-facts">'+"".join(flis)+'</ul>', not has_tbl)

                    srcs=td.get("sources",[])
                    if srcs:
                        slis=[]
                        for sr in srcs:
                            stitle=sr.get("title_ar" if ar else "title_en") or sr.get("title_en","")
                            sorg=sr.get("org","")
                            surl=sr.get("url","")
                            slis.append(f'<li><a href="{E(surl)}" target="_blank" rel="noopener noreferrer">{E(stitle)} ↗</a>'+(f'<span class="src-org">{E(sorg)}</span>' if sorg else '')+'</li>')
                        tbody_html+=sec("sources",T("References","المراجع"),T("Sources","المصادر"),
                                        T("Official authorities, registries, and independent publications consulted for this guide.","الجهات الرسمية والسجلات والمطبوعات المستقلة التي استند إليها هذا الدليل."),
                                        '<ul class="mea-sources">'+"".join(slis)+'</ul>', has_tbl)

                    # Other topics in same country
                    ochips="".join(
                        f'<a class="chip c{j%4+1}" href="{TOPIC_SLUGS[j]}.html"><i></i>{E(ta if ar else ten)}</a>'
                        for j,(_,ten,ta) in enumerate(TOPICS) if j!=i and TOPIC_SLUGS[j] in ctopics
                    )
                    tbody_html+=sec("more-topics",T(f"More on {c[1]}",f"المزيد عن {c[2]}"),
                                    T(f"All topics for {c[1]}",f"جميع موضوعات {c[2]}"),"",
                                    f'<div class="chips"><a class="chip c1" href="../{c_slug}.html"><i></i>{T(f"← {c[1]} overview",f"← نظرة عامة على {c[2]}")}</a>{ochips}</div>',True)
                    tbody_html+=newsletter(lang,c)

                    canon_url="https://"+D+"/"+("ar/" if ar else "")+rel_page
                    if entries:
                        ld_obj={
                            "@context":"https://schema.org",
                            "@type":"ItemList",
                            "name":page_h1,
                            "description":meta_desc,
                            "url":canon_url,
                            "inLanguage":lang,
                            "numberOfItems":len(entries),
                            "itemListElement":[
                                {"@type":"ListItem","position":idx+1,"name":ent.get("name_ar" if ar else "name_en") or ent.get("name_en",""),"url":ent.get("url",canon_url)}
                                for idx,ent in enumerate(entries)
                            ],
                        }
                    else:
                        ld_obj={
                            "@context":"https://schema.org",
                            "@type":"WebPage",
                            "name":page_h1,
                            "description":meta_desc,
                            "url":canon_url,
                            "inLanguage":lang,
                            "publisher":{"@type":"Organization","name":"Infinitle","url":"https://infinitle.com/"},
                        }
                    render(lang,rel_page,f"{page_h1} | {D}",meta_desc,tbody_html,c_slug,c,dataset=ld_obj,has_table=has_tbl,page_langs=c_langs)

        def credit_item(label,x):
            title=x["title"].removeprefix("File:")
            lic=E(x["license"])
            if x.get("license_url"):lic=f'<a href="{E(x["license_url"])}" rel="noopener">{lic}</a>'
            return f'<li><b>{E(label)}</b><br><a href="{E(x["page_url"])}" rel="noopener" dir="auto">{E(title)}</a> — <span dir="auto">{E(x["artist"])}</span> — {lic}</li>'
        cl="".join(credit_item(c[2] if ar else c[1],credits["countries"][c[0]]) for c in COUNTRIES)
        tl="".join(credit_item(T(en,a),credits["topics"][NET_SITE_PHOTO[dom]]) for dom,en,a in TOPICS)
        cb=(f'<section class="hero"><div class="wrap"><nav class="crumbs"><a href="index.html">{D}</a><span>/</span><span>{T("Photo credits","مصادر الصور")}</span></nav>'
            f'<h1>{T("Photo credits","مصادر الصور")}</h1><p class="lead">{T("Photographs used on this site are published under the licenses listed below. Images have been resized and cropped for display.","الصور المستخدمة في هذا الموقع منشورة بموجب التراخيص المذكورة أدناه. تم تغيير حجم الصور واقتصاصها لعرضها.")}</p></div></section>\n')
        cb+=sec("country-photos",T("Countries","الدول"),T("Country photographs","صور الدول"),"",f'<ul class="mea-credits">{cl}</ul>')
        cb+=sec("topic-photos",T("Topics","الموضوعات"),T("Topic photographs","صور الموضوعات"),T("Illustrative photographs shared with the Infinitle network.","صور توضيحية مشتركة مع شبكة Infinitle."),f'<ul class="mea-credits">{tl}</ul>',True)
        cb+=newsletter(lang)
        render(lang,"photo-credits.html",T(f"Photo credits | {D}",f"مصادر الصور | {D}"),T("Sources, photographers and licenses for the photographs on middleeastagent.com.","مصادر الصور والمصورون والتراخيص الخاصة بالصور المنشورة على middleeastagent.com."),cb)

    for lang in ["en","ar"]:
        title,desc,body,ld=mea_data_content(lang,COUNTRIES)
        render(lang,"data.html",title+" | "+D,desc,body+newsletter(lang),dataset=ld)

    # Render extra local-language editions (FR for Lebanon/Morocco, TR for Turkey, CKB for Iraq)
    page_lang_map={}
    for c in COUNTRIES:
        c_slug=c[0]
        if c_slug not in country_data:
            continue
        elangs=EXTRA_COUNTRY_LANGS.get(c_slug,[])
        if not elangs:
            continue
        cdata=country_data[c_slug]
        ctopics=cdata.get("topics",{})
        c_langs=["en","ar"]+elangs
        page_lang_map[c_slug+".html"]=c_langs
        for tslug in TOPIC_SLUGS:
            if tslug in ctopics:
                page_lang_map[f"{c_slug}/{tslug}.html"]=c_langs
        for el in elangs:
            S=STRINGS[el]
            cmeta=cdata.get(f"country_meta_{el}",{})
            cname=cmeta.get("name",c[1])
            ccap=cmeta.get("capital",c[3])
            cintro=cmeta.get("intro",c[5])
            cphoto=cmeta.get("photo",c[7])
            # Hub page /{el}/{c_slug}.html
            tiles=[]
            for i,(dom,en,a) in enumerate(TOPICS):
                tslug=TOPIC_SLUGS[i]
                ttitle=TOPICS_I18N[el][tslug]
                slug=NET_SITE_PHOTO[dom]
                img=TILE_BASE+slug+".webp"
                if tslug in ctopics:
                    td=ctopics[tslug]
                    blurb=fix_leading_count(td.get(f"short_blurb_{el}") or td.get("short_blurb_en",""),actual_topic_count(c_slug,tslug,td))
                    tiles.append(tile(i,f"{c_slug}/{tslug}.html",img,ttitle,S["live"],ttitle,E(blurb),True))
            tiles.append(tile(17,f"../{c_slug}-touristic-places.html",f"../assets/countries/{c_slug}.webp",cname,S["live"],"🏛 "+{"fr":"Lieux touristiques","tr":"Turistik yerler","ckb":"شوێنە گەشتیارییەکان"}.get(el,"Touristic places"),E(cname),True))
            hub_body=(
              f'<section class="hero"><div class="wrap mea-hero"><div>'
              f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">{D}</a><span>/</span><span>{E(cname)}</span></nav>'
              f'<p class="eyebrow">{E(S["live"])} · {E(S["guides_count"].format(n=len(ctopics)))} · {E(S["capital"].format(cap=ccap))}</p>'
              f'<h1>{E(cname)}</h1><p class="lead">{E(cintro)}</p>'
              f'<div class="mea-actions"><a class="mea-btn" href="#categories">{E(S["explore_topics"])}</a>'
              f'<a class="mea-btn" href="../{c_slug}-touristic-places.html">🏛 {E({"fr":"Lieux touristiques","tr":"Turistik yerler","ckb":"شوێنە گەشتیارییەکان"}.get(el,"Touristic places"))}</a>'
              f'<a class="mea-btn alt" href="../index.html#countries">{E(S["all_countries"])}</a></div></div>'
              f'<figure><img src="../assets/countries/{c_slug}.webp" alt="{E(cphoto)}" width="600" height="400" fetchpriority="high"><figcaption>{E(cphoto)}</figcaption></figure>'
              f'</div></section>\n'
            )
            hub_body+=sec("categories",S["topics_ey"],S["topics_h"].format(country=cname),S["topics_p"],'<ul class="tiles mea-tiles">'+"".join(tiles)+"</ul>")
            hub_body+=newsletter(el,c)
            hub_desc=S["meta_country"].format(country=cname,n=len(ctopics))
            render(el,c_slug+".html",f"{cname} | {D}",hub_desc,hub_body,c_slug,c,page_langs=c_langs)

            # Topic pages /{el}/{c_slug}/{tslug}.html
            for i,(dom,en,a) in enumerate(TOPICS):
                tslug=TOPIC_SLUGS[i]
                if tslug not in ctopics:
                    continue
                td=ctopics[tslug]
                rel_page=f"{c_slug}/{tslug}.html"
                ttitle=TOPICS_I18N[el][tslug]
                page_h1=S["overview_h"].format(topic=ttitle,country=cname)
                meta_desc=td.get(f"meta_desc_{el}") or td.get("meta_desc_en","")
                entries=td.get("entries",[])
                is_ctx=td.get("is_context_page",False)
                intros=td.get(f"intro_{el}") or td.get("intro_en",[])
                if isinstance(intros,str):
                    intros=[intros]
                lead_p=intros[0] if intros else meta_desc
                rest_ps=intros[1:] if len(intros)>1 else []
                tbody_html=(
                  f'<section class="hero"><div class="wrap">'
                  f'<nav class="crumbs" aria-label="Breadcrumb"><a href="../../index.html">{D}</a><span>/</span><a href="../{c_slug}.html">{E(cname)}</a><span>/</span><span>{E(ttitle)}</span></nav>'
                  f'<div class="mea-topic-head"><span class="mea-badge-sq">{i+1:02d}</span><div>'
                  f'<p class="eyebrow">{E(S["verified_ey"].format(country=cname))} · {E(S["context_badge"] if is_ctx else S["verified_entries"].format(n=len(entries)))}</p>'
                  f'<h1>{E(page_h1)}</h1>'
                  f'<p class="lead">{E(lead_p)}</p>'
                  f'</div></div>'
                  f'<div class="mea-actions">'
                  +(f'<a class="mea-btn" href="#directory">{E(S["verified_entries"].format(n=len(entries)))}</a>' if entries else '')
                  +f'<a class="mea-btn alt" href="#facts">{E(S["facts_ey"])}</a>'
                  +f'<a class="mea-btn alt" href="#sources">{E(S["sources_btn"])}</a>'
                  +f'</div>'
                  +f'<p class="mea-disclaimer">{E(S["disclaimer"])}</p>'
                  +f'</div></section>\n'
                )
                if rest_ps or is_ctx:
                    ov=""
                    if is_ctx:
                        cnote=td.get(f"context_note_{el}") or S["default_ctx"].format(country=cname)
                        ov+=f'<div class="mea-context-note">{E(cnote)}</div>'
                    ov+='<div class="mea-prose">'+"".join(f"<p>{E(p)}</p>" for p in rest_ps)+'</div>'
                    tbody_html+=sec("overview",S["overview_ey"],page_h1,"",ov)
                has_tbl=False
                if entries:
                    has_tbl=True
                    cols=td.get(f"columns_{el}") or td.get("columns_en",["Name","Category","Location","Notes"])
                    th_html="".join(f'<th data-sort="str">{E(col)}</th>' for col in cols)+f'<th>{E(S["official_link"])}</th>'
                    rows_html=[]
                    for ent in entries:
                        ename=ent.get(f"name_{el}") or ent.get("name_en","")
                        ecols=ent.get(f"cols_{el}") or ent.get("cols_en",[])
                        eurl=ent.get("url","")
                        tds=[f'<td><strong>{E(ename)}</strong></td>']+[f'<td>{E(str(v))}</td>' for v in ecols]
                        while len(tds)<len(cols):
                            tds.append('<td>—</td>')
                        lcell=f'<td><a class="mea-ext" href="{E(eurl)}" target="_blank" rel="noopener noreferrer">{E(S["official_site"])}</a></td>' if eurl else '<td>—</td>'
                        rows_html.append("<tr>"+"".join(tds[:len(cols)])+lcell+"</tr>")
                    tbl_block=(
                        f'<div class="dt-bar"><input id="dataset-filter" type="search" placeholder="{E(S["filter_ph"])}" aria-label="{E(S["filter_ph"])}">'
                        f'<span id="dataset-count">{E(S["rows_shown"].format(n=len(entries)))}</span></div>'
                        f'<div class="dt-wrap"><table id="dataset-table" class="dt-table"><thead><tr>{th_html}</tr></thead><tbody>{"".join(rows_html)}</tbody></table></div>'
                    )
                    tbody_html+=sec("directory",S["dir_ey"],S["dir_h"].format(topic=ttitle,country=cname),S["dir_p"],tbl_block,True)
                facts=td.get(f"facts_{el}") or td.get("facts_en",[])
                if facts:
                    flis=[f'<li><strong>{E(fi.get("title",""))}</strong>{E(fi.get("text",""))}</li>' if isinstance(fi,dict) else f'<li>{E(str(fi))}</li>' for fi in facts]
                    tbody_html+=sec("facts",S["facts_ey"],S["facts_h"].format(country=cname),"",'<ul class="mea-facts">'+"".join(flis)+'</ul>',not has_tbl)
                srcs=td.get("sources",[])
                if srcs:
                    slis=[]
                    for sr in srcs:
                        stitle=sr.get(f"title_{el}") or sr.get("title_en","")
                        sorg=sr.get("org","")
                        surl=sr.get("url","")
                        slis.append(f'<li><a href="{E(surl)}" target="_blank" rel="noopener noreferrer">{E(stitle)} ↗</a>'+(f'<span class="src-org">{E(sorg)}</span>' if sorg else '')+'</li>')
                    tbody_html+=sec("sources",S["src_ey"],S["src_h"],S["src_p"],'<ul class="mea-sources">'+"".join(slis)+'</ul>',has_tbl)
                ochips="".join(
                    f'<a class="chip c{j%4+1}" href="{TOPIC_SLUGS[j]}.html"><i></i>{E(TOPICS_I18N[el][TOPIC_SLUGS[j]])}</a>'
                    for j in range(len(TOPICS)) if j!=i and TOPIC_SLUGS[j] in ctopics
                )
                tbody_html+=sec("more-topics",S["more_ey"].format(country=cname),S["more_h"].format(country=cname),"",
                                f'<div class="chips"><a class="chip c1" href="../{c_slug}.html"><i></i>{E(S["back_overview"].format(country=cname))}</a>{ochips}</div>',True)
                tbody_html+=newsletter(el,c)
                canon_url=f"https://{D}/{el}/{rel_page}"
                if entries:
                    ld_obj={
                        "@context":"https://schema.org","@type":"ItemList","name":page_h1,"description":meta_desc,
                        "url":canon_url,"inLanguage":el,"numberOfItems":len(entries),
                        "itemListElement":[{"@type":"ListItem","position":idx+1,"name":ent.get(f"name_{el}") or ent.get("name_en",""),"url":ent.get("url",canon_url)} for idx,ent in enumerate(entries)],
                    }
                else:
                    ld_obj={"@context":"https://schema.org","@type":"WebPage","name":page_h1,"description":meta_desc,"url":canon_url,"inLanguage":el,
                            "publisher":{"@type":"Organization","name":"Infinitle","url":"https://infinitle.com/"}}
                render(el,rel_page,f"{page_h1} | {D}",meta_desc,tbody_html,c_slug,c,dataset=ld_obj,has_table=has_tbl,page_langs=c_langs)


    # Generate fr, tr, ckb versions of hub pages (index.html, uae.html, data.html, photo-credits.html)
    for el in ["fr", "tr", "ckb"]:
        hc = HUB_COPY[el]
        def _cname(c): return COUNTRY_NAMES_EXTRA.get(c[0], {}).get(el, (c[1], c[3]))[0]
        def _ccap(c): return COUNTRY_NAMES_EXTRA.get(c[0], {}).get(el, (c[1], c[3]))[1]
        def _ctiles(clist):
            out = []
            for idx, c in enumerate(clist):
                nm, cap = _cname(c), _ccap(c)
                out.append(f'<li><a class="tile cat has-img c{idx%4+1}" href="{c[0]}.html" data-search="{E((nm+" "+cap+" "+c[1]).lower())}"><span class="tile-media"><img src="../assets/countries/{c[0]}.webp" alt="{E(nm)}" width="600" height="400" loading="lazy" decoding="async"><span class="tile-badge">{E(hc["live_tag"])}</span></span><span class="tile-body"><span class="tag">{E(cap)}</span><h3>{E(nm)}</h3></span></a></li>')
            return '<ul class="tiles mea-tiles">' + "".join(out) + '</ul>'
        chips = "".join(f'<a class="chip c{i%4+1}" href="{c[0]}.html"><i></i>{E(_cname(c))}</a>' for i, c in enumerate(COUNTRIES[:6]))
        hbody = (f'<section class="hero"><div class="wrap mea-hero"><div><p class="eyebrow">{E(hc["ey"])}</p><h1>{E(hc["h1"])}</h1><p class="lead">{E(hc["lead"])}</p><div class="chips">{chips}</div></div><div class="mea-hero-img"><img src="../assets/countries/uae.webp" alt="middleeastagent.com" width="600" height="400"></div></div></section>\n' + sec("countries", hc["gcc_ey"], hc["gcc_h"], hc["gcc_p"], _ctiles(COUNTRIES[:6])) + sec("more", hc["reg_ey"], hc["reg_h"], hc["reg_p"], _ctiles(COUNTRIES[6:]), True) + newsletter(el) + build_network_section(D, el))
        render(el, "index.html", f'{hc["h1"]} | {D}', hc["lead"], hbody, "uae", page_langs=["en","ar","fr","tr","ckb"])
        uae_links = "".join(f'<li><a class="tile has-img c{i%4+1}" href="https://{dom}/{el}/"><span class="tile-body"><h3>{E(dom)}</h3><p>{E(en_l)}</p></span></a></li>' for i, (dom, en_l, ar_l) in enumerate(NETWORK) if dom not in ("infinitle.com", "middleeastagent.com", "westasia.ai"))
        ubody = (f'<section class="hero"><div class="wrap"><p class="eyebrow">{E(hc["ey"])}</p><h1>{E(hc["uae_h"])}</h1><p class="lead">{E(hc["uae_lead"])}</p></div></section>\n' + sec("uae-sites", hc["uae_btn"], hc["uae_h"], "", f'<ul class="tiles">{uae_links}</ul>') + newsletter(el))
        render(el, "uae.html", f'{hc["uae_h"]} | {D}', hc["uae_lead"], ubody, "uae", page_langs=["en","ar","fr","tr","ckb"])
        rows = "".join(f'<tr><td><a href="{c[0]}.html">{E(_cname(c))}</a></td><td>{E(_ccap(c))}</td><td>17</td></tr>' for c in COUNTRIES)
        dbody = (f'<section class="hero"><div class="wrap"><p class="eyebrow">{E(hc["ey"])}</p><h1>{E(hc["data_title"])}</h1><p class="lead">{E(hc["data_desc"])}</p></div></section>\n' + sec("coverage", hc["data_title"], hc["h1"], "", f'<div class="dt-wrap"><table class="dt-table"><thead><tr><th>Country</th><th>Capital</th><th>Guides</th></tr></thead><tbody>{rows}</tbody></table></div>') + newsletter(el))
        render(el, "data.html", hc["data_title"], hc["data_desc"], dbody, "uae", page_langs=["en","ar","fr","tr","ckb"])
        cl = "".join(credit_item(_cname(c), credits["countries"][c[0]]) for c in COUNTRIES)
        pbody = f'<section class="hero"><div class="wrap"><h1>{E(hc["pc_title"])}</h1><p class="lead">{E(hc["pc_desc"])}</p></div></section><section class="section"><div class="wrap"><ul class="credits">{cl}</ul></div></section>'
        render(el, "photo-credits.html", hc["pc_title"], hc["pc_desc"], pbody, "uae", page_langs=["en","ar","fr","tr","ckb"])

    touristic_sitemap_names=[c[0]+"-touristic-places.html" for c in COUNTRIES if os.path.exists(os.path.join(ROOT,c[0]+"-touristic-places.html"))]
    for _tp in touristic_sitemap_names:
        page_lang_map[_tp]=["en"]
    for _c in COUNTRIES:
        page_lang_map[_c[0]+"-places-of-worship.html"]=["en","ar"]
    for _n in ["news/"+os.path.basename(x) for x in sorted(__import__("glob").glob(os.path.join(ROOT,"news","*.html")))]:
        page_lang_map[_n]=["en"]
    _worship_lang_names=[f"{_l}/{_c[0]}/places-of-worship.html" for _l in ["fr","tr","ckb"] for _c in COUNTRIES if os.path.exists(os.path.join(ROOT,_l,_c[0],"places-of-worship.html"))]
    for _n in _worship_lang_names:
        page_lang_map[_n]=["en"]
    names=["index.html"]+[c[0]+".html" for c in COUNTRIES]+extra_sitemap_names+touristic_sitemap_names+[c[0]+"-places-of-worship.html" for c in COUNTRIES if os.path.exists(os.path.join(ROOT,c[0]+"-places-of-worship.html"))]+["news/"+os.path.basename(x) for x in sorted(__import__("glob").glob(os.path.join(ROOT,"news","*.html")))]+_worship_lang_names+["data.html","photo-credits.html"]
    def url(l,n):return "https://"+D+"/"+("" if l=="en" else l+"/")+("" if n=="index.html" else n)
    sm=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    total_pages=0
    for n in names:
        plangs=page_lang_map.get(n,["en","ar","fr","tr","ckb"])
        alts="".join(f'<xhtml:link rel="alternate" hreflang="{al}" href="{url(al,n)}"/>' for al in plangs)+f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("en",n)}"/>'
        for l in plangs:
            sm.append(f'<url><loc>{url(l,n)}</loc><lastmod>2026-12-31</lastmod>{alts}</url>')
            total_pages+=1
    sm.append("</urlset>")
    open(os.path.join(ROOT,"sitemap.xml"),"w",encoding="utf-8").write("\n".join(sm)+"\n")
    open(os.path.join(ROOT,"robots.txt"),"w",encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: https://{D}/sitemap.xml\n")
    print(f"{D}: generated {total_pages} pages.")


def _sync_mea_network_counts():
    import glob
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "node_modules")]
        for f in files:
            if not f.endswith(".html"): continue
            fp = os.path.join(root, f)
            h = open(fp, encoding="utf-8", errors="ignore").read()
            nh = h.replace("16 site Infinitle", "19-site Infinitle").replace("16-site Infinitle", "19-site Infinitle").replace("18-site Infinitle", "19-site Infinitle").replace("16 sites", "19 sites").replace("16 موقع", "19 موقع")
            if nh != h:
                open(fp, "w", encoding="utf-8").write(nh)

def apply_dataset_licenses(root):
    """Apply the approved CC BY-NC 4.0 license to Dataset markup and add a visible notice."""
    import hashlib as _hashlib, html as _html, json as _json, os as _os, re as _re, sys as _sys

    license_url = "https://creativecommons.org/licenses/by-nc/4.0/"
    en_notice = "Data compilation licensed {license}: free to reuse with credit and a link for non-commercial use; commercial use requires permission. Third-party sources cited remain under their own terms."
    en_business = "For commercial use, contact us through our {partners}."
    en_partners = "partners page"
    ar_values = {
        en_notice: "مجموعة البيانات مرخّصة بموجب {license}: يمكن إعادة استخدامها مجاناً لأغراض غير تجارية مع ذكر المصدر وإضافة رابط؛ ويتطلب الاستخدام التجاري الحصول على إذن. تبقى مصادر الأطراف الثالثة المذكورة خاضعة لشروطها الخاصة.",
        en_business: "للاستخدام التجاري، تواصلوا معنا عبر {partners}.",
        en_partners: "صفحة الشركاء",
    }
    cache = {}

    def translated(text, lang):
        if lang == "en":
            return text
        if lang == "ar":
            return ar_values[text]
        if lang not in cache:
            script_dir = _os.path.join(root, ".github", "scripts")
            path = _os.path.join(script_dir, "i18n", lang + ".json")
            if _os.path.isfile(path):
                with open(path, encoding="utf-8") as f:
                    cache[lang] = _json.load(f)
            elif _os.path.isfile(_os.path.join(script_dir, "mea_i18n.py")):
                if script_dir not in _sys.path:
                    _sys.path.insert(0, script_dir)
                from mea_i18n import DATA_LICENSE_I18N
                cache[lang] = DATA_LICENSE_I18N[lang]
            else:
                raise SystemExit("BUILD CHECK FAILED: missing dataset license translations for " + lang)
        key = _hashlib.md5(_re.sub(r"\s+", " ", text).strip().encode("utf-8")).hexdigest()[:12]
        if key not in cache[lang]:
            raise SystemExit("BUILD CHECK FAILED: missing dataset license translation for " + lang + ": " + text)
        return cache[lang][key]

    def reject_constant(value):
        raise ValueError("nonstandard JSON constant " + value)

    def add_license(obj):
        changed = False
        found = False
        if isinstance(obj, dict):
            kind = obj.get("@type")
            if kind == "Dataset" or (isinstance(kind, list) and "Dataset" in kind):
                found = True
                if obj.get("license") != license_url:
                    obj["license"] = license_url
                    changed = True
            children = obj.values()
        elif isinstance(obj, list):
            children = obj
        else:
            children = []
        for child in children:
            c, f = add_license(child)
            changed = changed or c
            found = found or f
        return changed, found

    script_re = _re.compile(r'(<script\b[^>]*\bld\+json[^>]*>)(.*?)(<\/script\s*>)', _re.I | _re.S)
    notice_re = _re.compile(r'<p class="inf-data-license"[^>]*>.*?</p>\n?', _re.S)

    for base, dirs, files in _os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "node_modules", "notrack")]
        for name in files:
            if not name.endswith(".html"):
                continue
            path = _os.path.join(base, name)
            rel = _os.path.relpath(path, root).replace(_os.sep, "/")
            with open(path, encoding="utf-8") as f:
                original = f.read()
            has_dataset = [False]

            def replace_script(m):
                try:
                    data = _json.loads(m.group(2), parse_constant=reject_constant)
                except ValueError as exc:
                    raise SystemExit("BUILD CHECK FAILED: invalid JSON-LD in " + rel + ": " + str(exc))
                changed, found = add_license(data)
                has_dataset[0] = has_dataset[0] or found
                if not changed:
                    return m.group(0)
                encoded = _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
                _json.loads(encoded, parse_constant=reject_constant)
                return m.group(1) + encoded + m.group(3)

            h = script_re.sub(replace_script, original)
            sub = rel
            for lc in ("ar", "fr", "tr", "ckb"):
                if rel.startswith(lc + "/"):
                    sub = rel[len(lc) + 1:]
                    break
            cname = _os.path.join(root, "CNAME")
            domain = ""
            if _os.path.isfile(cname):
                with open(cname, encoding="utf-8") as f:
                    domain = f.read().strip()
            extra = (
                (domain == "middleeastagent.com" and sub == "data.html")
                or (domain == "infinitle.com" and sub in ("editorial-policy.html", "indices.html"))
            )
            if has_dataset[0] or extra:
                lm = _re.search(r'<html\b[^>]*\blang=["\']([^"\']+)', h, _re.I)
                lang = lm.group(1).lower().split("-")[0] if lm else "en"
                if lang not in ("en", "ar", "fr", "tr", "ckb"):
                    raise SystemExit("BUILD CHECK FAILED: unsupported language in " + rel)
                lic = '<a href="' + license_url + '" rel="license noopener" target="_blank" dir="ltr">CC BY-NC 4.0</a>'
                partner_url = "https://infinitle.com/" + ("" if lang == "en" else lang + "/") + "partners.html"
                partner = '<a href="' + partner_url + '">' + _html.escape(translated(en_partners, lang), quote=False) + "</a>"
                text = _html.escape(translated(en_notice, lang), quote=False).replace("{license}", lic)
                business = _html.escape(translated(en_business, lang), quote=False).replace("{partners}", partner)
                notice = '<p class="inf-data-license" style="margin:16px 0;font-size:14px;line-height:1.6">' + text + " " + business + "</p>\n"
                h = notice_re.sub("", h)
                if '<div class="data-grid2">' in h:
                    h = h.replace('<div class="data-grid2">', notice + '<div class="data-grid2">', 1)
                elif domain == "middleeastagent.com" and "</table></div>" in h:
                    h = h.replace("</table></div>", "</table></div>" + notice, 1)
                elif domain == "infinitle.com" and sub == "editorial-policy.html" and "</div>\n</div></main>" in h:
                    h = h.replace("</div>\n</div></main>", notice + "</div>\n</div></main>", 1)
                elif "</main>" in h:
                    if domain == "infinitle.com" and "</div></main>" in h:
                        h = h.replace("</div></main>", notice + "</div></main>", 1)
                    else:
                        h = h.replace("</main>", notice + "</main>", 1)
                else:
                    raise SystemExit("BUILD CHECK FAILED: no place for dataset license notice in " + rel)
            if h != original:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(h)



def finalize_dataset_metadata(root):
    """Keep Dataset structured data consistent with Google's supported types."""
    import csv as _csv, html as _html, io as _io, json as _json, os as _os, re as _re
    from html.parser import HTMLParser as _HTMLParser

    cname = _os.path.join(root, "CNAME")
    if not _os.path.isfile(cname):
        return
    with open(cname, encoding="utf-8") as f:
        domain = f.read().strip()
    if domain not in ("middleeastagent.com", "internationalschools.ae", "uaefz.ae"):
        return

    class _Table(_HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.inside = False
            self.done = False
            self.rows = []
            self.row = None
            self.cell = None
            self.links = []
            self.header = False

        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag == "table" and a.get("id") == "dataset-table" and not self.done:
                self.inside = True
            if not self.inside:
                return
            if tag == "tr":
                self.row = []
            elif tag in ("td", "th") and self.row is not None:
                self.cell = []
                self.links = []
            elif tag == "a" and self.cell is not None and a.get("href", "").startswith(("https://", "http://")):
                self.links.append(a["href"])

        def handle_endtag(self, tag):
            if not self.inside:
                return
            if tag in ("td", "th") and self.cell is not None:
                value = _re.sub(r"\s+", " ", "".join(self.cell)).strip()
                self.row.append((value, list(self.links)))
                self.cell = None
            elif tag == "tr" and self.row is not None:
                self.rows.append(self.row)
                self.row = None
            elif tag == "table":
                self.inside = False
                self.done = True

        def handle_data(self, data):
            if self.inside and self.cell is not None:
                self.cell.append(data)

    distribution = None
    source = _os.path.join(root, "data.html")
    if _os.path.isfile(source):
        with open(source, encoding="utf-8") as f:
            parser = _Table()
            parser.feed(f.read())
            parser.close()
        if len(parser.rows) > 1:
            headers = [v for v, _ in parser.rows[0]]
            out = _io.StringIO(newline="")
            writer = _csv.writer(out, lineterminator="\n")
            writer.writerow(headers)
            for row in parser.rows[1:]:
                if len(row) != len(headers):
                    raise SystemExit("BUILD CHECK FAILED: inconsistent dataset table columns")
                values = []
                for i, (value, links) in enumerate(row):
                    if headers[i] == "Sources" and links:
                        value = " | ".join(links)
                    values.append(value)
                writer.writerow(values)
            content = out.getvalue()
            if _re.search(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}", content):
                raise SystemExit("BUILD CHECK FAILED: email address in dataset download")
            target = _os.path.join(root, "dataset.csv")
            with open(target, "w", encoding="utf-8", newline="") as f:
                f.write(content)
            distribution = {"@type": "DataDownload", "encodingFormat": "text/csv",
                            "contentUrl": "https://" + domain + "/dataset.csv"}

    def datasets(obj):
        if isinstance(obj, dict):
            kind = obj.get("@type")
            if kind == "Dataset" or (isinstance(kind, list) and "Dataset" in kind):
                yield obj
            for value in list(obj.values()):
                yield from datasets(value)
        elif isinstance(obj, list):
            for value in obj:
                yield from datasets(value)

    def normalize_place(value):
        if isinstance(value, list):
            return [normalize_place(v) for v in value]
        if isinstance(value, dict) and value.get("@type") not in (None, "Place"):
            value = dict(value)
            value["@type"] = "Place"
        return value

    pattern = _re.compile(r'(<script\b[^>]*\bld\+json[^>]*>)(.*?)(<\/script\s*>)', _re.I | _re.S)
    for base, dirs, files in _os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "node_modules", "notrack")]
        for name in files:
            if not name.endswith(".html"):
                continue
            path = _os.path.join(base, name)
            rel = _os.path.relpath(path, root).replace(_os.sep, "/")
            with open(path, encoding="utf-8") as f:
                original = f.read()
            if "Dataset" not in original:
                continue

            def replace(m):
                obj = _json.loads(m.group(2))
                found = list(datasets(obj))
                if not found:
                    return m.group(0)
                before = _json.dumps(obj, ensure_ascii=False)
                for ds in found:
                    ds["license"] = "https://creativecommons.org/licenses/by-nc/4.0/"
                    if not ds.get("creator"):
                        ds["creator"] = {"@type": "Organization", "name": "Infinitle", "url": "https://infinitle.com"}
                    if not ds.get("url"):
                        ds["url"] = "https://" + domain + "/" + rel
                    if "spatialCoverage" in ds:
                        ds["spatialCoverage"] = normalize_place(ds["spatialCoverage"])
                    if distribution and rel in ("data.html", "ar/data.html", "fr/data.html", "tr/data.html", "ckb/data.html"):
                        ds["distribution"] = dict(distribution)
                    if not ds.get("name") or not isinstance(ds.get("description"), str) or not 50 <= len(ds["description"]) <= 5000:
                        raise SystemExit("BUILD CHECK FAILED: invalid Dataset name or description in " + rel)
                    if _re.search(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}", _json.dumps(ds, ensure_ascii=False)):
                        raise SystemExit("BUILD CHECK FAILED: email address in Dataset markup in " + rel)
                if _json.dumps(obj, ensure_ascii=False) == before:
                    return m.group(0)
                encoded = _json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
                return m.group(1) + encoded + m.group(3)

            updated = pattern.sub(replace, original)
            if updated != original:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(updated)


def apply_finedining_expand(root):
    import json as _j
    p=os.path.join(root,'assets','finedining-expand.json')
    if not os.path.exists(p): return
    rows=_j.load(open(p,encoding='utf-8'))
    for c,rs in rows.items():
        fp=os.path.join(root,c,'fine-dining.html')
        if not os.path.exists(fp): continue
        h=open(fp,encoding='utf-8').read()
        if '2026-12-29' in h: continue
        h=h.replace('</tbody>','\n'.join(rs)+'\n</tbody>',1)
        h=sync_finedining_counts(h,"en")
        open(fp,'w',encoding='utf-8').write(h)

AR_CITY = {
 "Kuwait City":"مدينة الكويت","Muscat":"مسقط","Doha":"الدوحة","Manama":"المنامة","Amman":"عمّان","Baghdad":"بغداد","Erbil":"أربيل","Istanbul":"إسطنبول","Riyadh":"الرياض","Beirut":"بيروت","Cairo":"القاهرة","Marrakech":"مراكش","Al Khobar":"الخبر","Jeddah":"جدة","El Gouna":"الجونة","Broumana":"برمانا","Essaouira":"الصويرة","AlUla":"العلا","Sohar":"صحار","Adliya":"العدلية","Juffair":"الجفير","Riffa":"الرفاع","Giza":"الجيزة","Sheikh Zayed City":"مدينة الشيخ زايد","Hurghada":"الغردقة","Alexandria":"الإسكندرية","Madaba":"مادبا","Dead Sea":"البحر الميت","Jerash":"جرش","Tripoli":"طرابلس","Antelias":"أنطلياس","Batroun":"البترون","Sulaymaniyah":"السليمانية","Duhok":"دهوك","Bodrum":"بودروم","Urla":"أورلا","Casablanca":"الدار البيضاء","Fes":"فاس",
}
AR_CUISINE = {
 "Italian":"إيطالي","Lebanese":"لبناني","Japanese":"ياباني","International":"عالمي","Indian":"هندي","Contemporary":"معاصر","Seafood":"مأكولات بحرية","Chinese":"صيني","Moroccan":"مغربي","Mediterranean":"متوسطي","Regional":"إقليمي","Latin American":"أمريكي لاتيني","Peruvian":"بيروفي","Steakhouse":"ستيك هاوس","Greek":"يوناني","Italian fine dining":"إيطالي راقٍ","Modern Turkish":"تركي حديث","Greek-Mediterranean":"يوناني متوسطي","French-Mediterranean":"فرنسي متوسطي","Persian":"فارسي","Japanese fusion":"ياباني مدمج","Fine dining":"مطعم راقٍ","Mexican":"مكسيكي","Middle Eastern":"شرق أوسطي","Restaurant":"مطعم","Iraqi":"عراقي","Turkish":"تركي","Japanese; Peruvian":"ياباني؛ بيروفي","Grill":"مشويات","Modern Cantonese":"كانتوني حديث","French brasserie":"براسيري فرنسي","International steakhouse":"ستيك هاوس عالمي","Mediterranean fusion":"متوسطي مدمج","Japanese izakaya":"إيزاكايا ياباني","Contemporary grill":"مشويات معاصرة","French steakhouse":"ستيك هاوس فرنسي","Turkish; Steak House":"تركي؛ ستيك هاوس","Kuwaiti contemporary":"كويتي معاصر","Indian; Thai; Seafood":"هندي؛ تايلاندي؛ مأكولات بحرية","Mediterranean; Lebanese":"متوسطي؛ لبناني","Barbecue steakhouse":"ستيك هاوس ومشاوي","Omani":"عُماني","Thai":"تايلاندي","Polynesian":"بولينيزي","Japanese-Peruvian":"ياباني-بيروفي","Japanese; Korean":"ياباني؛ كوري","Japanese; Sushi; Teppanyaki":"ياباني؛ سوشي؛ تيبانياكي","Modern Indian":"هندي حديث","American; French; Italian":"أمريكي؛ فرنسي؛ إيطالي","Japanese robatayaki":"ياباني روباتاياكي","Mediterranean, seafood":"متوسطي، مأكولات بحرية","Steak house":"ستيك هاوس","Japanese-Peruvian Nikkei":"نيكاي (ياباني-بيروفي)","Seafood, mediterranean":"مأكولات بحرية، متوسطي","Lebanese, bar and grill":"لبناني، بار ومشاوي","Cocktail bar / dining":"بار كوكتيل ومطعم","Levantine rooftop dining":"مطعم شامي على السطح","French":"فرنسي","Modern Lebanese":"لبناني حديث","Lebanese / Levantine":"لبناني / شامي","European brasserie / steakhouse":"براسيري أوروبي / ستيك هاوس","French-Italian-Californian brasserie":"براسيري فرنسي-إيطالي-كاليفورني","Levantine / Middle Eastern":"شامي / شرق أوسطي","Asian / Japanese":"آسيوي / ياباني","International, regional":"عالمي، إقليمي","Rooftop grill":"مشويات على السطح","Modern Levantine":"شامي حديث","Armenian-Lebanese":"أرمني-لبناني","French fine dining":"فرنسي راقٍ","German":"ألماني","Lebanese, seafood":"لبناني، مأكولات بحرية","Lebanese / Armenian":"لبناني / أرمني","Armenian-Lebanese fine dining":"أرمني-لبناني راقٍ","Italian, american":"إيطالي، أمريكي","Lebanese, arab":"لبناني، عربي","Elegant dining":"مطعم أنيق","Steakhouse; Middle Eastern":"ستيك هاوس؛ شرق أوسطي","Premium dining":"مطعم فاخر","Lebanese; Arab":"لبناني؛ عربي","Yemeni mandi":"مندي يمني","Syrian":"سوري","Italian-Japanese":"إيطالي-ياباني","International fine dining":"عالمي راقٍ","International and regional":"عالمي وإقليمي","Eastern; Syrian; Kurdish":"شرقي؛ سوري؛ كردي","International and seafood":"عالمي ومأكولات بحرية","Fusion fine dining":"مطعم راقٍ مدمج","Fusion rooftop":"مطعم مدمج على السطح","Mediterranean and Asian":"متوسطي وآسيوي","Modern European / Turkish":"أوروبي حديث / تركي","Turkish, italian, french":"تركي، إيطالي، فرنسي","Modern Turkish / Mediterranean":"تركي حديث / متوسطي","Greek, turkish":"يوناني، تركي","Mediterranean fine dining":"متوسطي راقٍ","Modern Turkish fine dining":"تركي حديث راقٍ","French, local, moroccan":"فرنسي، محلي، مغربي","Regional, fish":"إقليمي، أسماك","Moroccan, regional":"مغربي، إقليمي",
}

def ar_expand_row(row):
    import re as _re
    def cell(m):
        return m.group(0)
    row = row.replace("Verified listing · checked ", "إدراج موثّق · تم التحقق في ")
    row = row.replace(">Official site ↗<", ">الموقع الرسمي ↗<")
    row = row.replace(">Source<", ">المصدر<")
    row = row.replace("No verified website", "لا يوجد موقع موثّق")
    tds = list(_re.finditer(r"<td>(.*?)</td>", row, _re.S))
    if len(tds) == 5:
        cui = tds[2].group(1)
        city = tds[3].group(1)
        new_cui = AR_CUISINE.get(cui, cui)
        new_city = AR_CITY.get(city, city)
        # replace from the right so offsets stay valid
        row = row[:tds[3].start(1)] + new_city + row[tds[3].end(1):]
        row = row[:tds[2].start(1)] + new_cui + row[tds[2].end(1):]
    return row

def apply_finedining_expand_ar(root):
    import json as _j
    p=os.path.join(root,'assets','finedining-expand.json')
    if not os.path.exists(p): return
    rows=_j.load(open(p,encoding='utf-8'))
    for c,rs in rows.items():
        fp=os.path.join(root,'ar',c,'fine-dining.html')
        if not os.path.exists(fp): continue
        h=open(fp,encoding='utf-8').read()
        if '2026-12-29' in h: continue
        h=h.replace('</tbody>','\n'.join(ar_expand_row(r) for r in rs)+'\n</tbody>',1)
        h=sync_finedining_counts(h,"ar")
        open(fp,'w',encoding='utf-8').write(h)

FD_TRANSLATIONS = {
    'fr': {
        'labels': {
            'verified': 'Établissement vérifié · vérifié le ',
            'official': 'Site officiel ↗',
            'source': 'Source',
            'none': 'Aucun site web vérifié',
        },
        'cities': {
            'Kuwait City': 'Ville de Koweït',
            'Muscat': 'Mascate',
            'Doha': 'Doha',
            'Manama': 'Manama',
            'Amman': 'Amman',
            'Baghdad': 'Bagdad',
            'Erbil': 'Erbil',
            'Istanbul': 'Istanbul',
            'Riyadh': 'Riyad',
            'Beirut': 'Beyrouth',
            'Cairo': 'Le Caire',
            'Marrakech': 'Marrakech',
            'Al Khobar': 'Al-Khobar',
            'Jeddah': 'Djeddah',
            'El Gouna': 'El Gouna',
            'Broumana': 'Broumana',
            'Essaouira': 'Essaouira',
            'AlUla': 'Al-Ula',
            'Sohar': 'Sohar',
            'Adliya': 'Adliya',
            'Juffair': 'Juffair',
            'Riffa': 'Riffa',
            'Giza': 'Gizeh',
            'Sheikh Zayed City': 'Ville du Cheikh Zayed',
            'Hurghada': 'Hurghada',
            'Alexandria': 'Alexandrie',
            'Madaba': 'Madaba',
            'Dead Sea': 'Mer Morte',
            'Jerash': 'Gérasa',
            'Tripoli': 'Tripoli',
            'Antelias': 'Antélias',
            'Batroun': 'Batroun',
            'Sulaymaniyah': 'Souleimaniye',
            'Duhok': 'Dohouk',
            'Bodrum': 'Bodrum',
            'Urla': 'Urla',
            'Casablanca': 'Casablanca',
            'Fes': 'Fès',
        },
        'cuisines': {
            'Italian': 'Italien',
            'Lebanese': 'Libanais',
            'Japanese': 'Japonais',
            'International': 'International',
            'Indian': 'Indien',
            'Contemporary': 'Contemporain',
            'Seafood': 'Fruits de mer',
            'Chinese': 'Chinois',
            'Moroccan': 'Marocain',
            'Mediterranean': 'Méditerranéen',
            'Regional': 'Régional',
            'Latin American': 'Latino-américain',
            'Peruvian': 'Péruvien',
            'Steakhouse': 'Restaurant de steaks',
            'Greek': 'Grec',
            'Italian fine dining': 'Gastronomie italienne',
            'Modern Turkish': 'Turc moderne',
            'Greek-Mediterranean': 'Gréco-méditerranéen',
            'French-Mediterranean': 'Franco-méditerranéen',
            'Persian': 'Persan',
            'Japanese fusion': 'Fusion japonaise',
            'Fine dining': 'Gastronomie',
            'Mexican': 'Mexicain',
            'Middle Eastern': 'Moyen-Orient',
            'Restaurant': 'Restaurant',
            'Iraqi': 'Irakien',
            'Turkish': 'Turc',
            'Japanese; Peruvian': 'Japonais ; péruvien',
            'Grill': 'Grillades',
            'Modern Cantonese': 'Cantonais moderne',
            'French brasserie': 'Brasserie française',
            'International steakhouse': 'Restaurant de steaks international',
            'Mediterranean fusion': 'Fusion méditerranéenne',
            'Japanese izakaya': 'Izakaya japonais',
            'Contemporary grill': 'Grillades contemporaines',
            'French steakhouse': 'Restaurant de steaks français',
            'Turkish; Steak House': 'Turc ; restaurant de steaks',
            'Kuwaiti contemporary': 'Koweïtien contemporain',
            'Indian; Thai; Seafood': 'Indien ; thaï ; fruits de mer',
            'Mediterranean; Lebanese': 'Méditerranéen ; libanais',
            'Barbecue steakhouse': 'Restaurant de steaks et grillades',
            'Omani': 'Omanais',
            'Thai': 'Thaï',
            'Polynesian': 'Polynésien',
            'Japanese-Peruvian': 'Japonais-péruvien',
            'Japanese; Korean': 'Japonais ; coréen',
            'Japanese; Sushi; Teppanyaki': 'Japonais ; sushis ; teppanyaki',
            'Modern Indian': 'Indien moderne',
            'American; French; Italian': 'Américain ; français ; italien',
            'Japanese robatayaki': 'Robatayaki japonais',
            'Mediterranean, seafood': 'Méditerranéen, fruits de mer',
            'Steak house': 'Restaurant de steaks',
            'Japanese-Peruvian Nikkei': 'Nikkei (japonais-péruvien)',
            'Seafood, mediterranean': 'Fruits de mer, méditerranéen',
            'Lebanese, bar and grill': 'Libanais, bar et grillades',
            'Cocktail bar / dining': 'Bar à cocktails / restaurant',
            'Levantine rooftop dining': 'Cuisine levantine sur le toit',
            'French': 'Français',
            'Modern Lebanese': 'Libanais moderne',
            'Lebanese / Levantine': 'Libanais / levantin',
            'European brasserie / steakhouse': 'Brasserie européenne / restaurant de steaks',
            'French-Italian-Californian brasserie': 'Brasserie franco-italo-californienne',
            'Levantine / Middle Eastern': 'Levantin / Moyen-Orient',
            'Asian / Japanese': 'Asiatique / japonais',
            'International, regional': 'International, régional',
            'Rooftop grill': 'Grillades sur le toit',
            'Modern Levantine': 'Levantin moderne',
            'Armenian-Lebanese': 'Arméno-libanais',
            'French fine dining': 'Gastronomie française',
            'German': 'Allemand',
            'Lebanese, seafood': 'Libanais, fruits de mer',
            'Lebanese / Armenian': 'Libanais / arménien',
            'Armenian-Lebanese fine dining': 'Gastronomie arméno-libanaise',
            'Italian, american': 'Italien, américain',
            'Lebanese, arab': 'Libanais, arabe',
            'Elegant dining': 'Restaurant élégant',
            'Steakhouse; Middle Eastern': 'Restaurant de steaks ; Moyen-Orient',
            'Premium dining': 'Restaurant haut de gamme',
            'Lebanese; Arab': 'Libanais ; arabe',
            'Yemeni mandi': 'Mandi yéménite',
            'Syrian': 'Syrien',
            'Italian-Japanese': 'Italo-japonais',
            'International fine dining': 'Gastronomie internationale',
            'International and regional': 'International et régional',
            'Eastern; Syrian; Kurdish': 'Oriental ; syrien ; kurde',
            'International and seafood': 'International et fruits de mer',
            'Fusion fine dining': 'Gastronomie fusion',
            'Fusion rooftop': 'Cuisine fusion sur le toit',
            'Mediterranean and Asian': 'Méditerranéen et asiatique',
            'Modern European / Turkish': 'Européen moderne / turc',
            'Turkish, italian, french': 'Turc, italien, français',
            'Modern Turkish / Mediterranean': 'Turc moderne / méditerranéen',
            'Greek, turkish': 'Grec, turc',
            'Mediterranean fine dining': 'Gastronomie méditerranéenne',
            'Modern Turkish fine dining': 'Gastronomie turque moderne',
            'French, local, moroccan': 'Français, local, marocain',
            'Regional, fish': 'Régional, poisson',
            'Moroccan, regional': 'Marocain, régional',
        },
    },
    'tr': {
        'labels': {
            'verified': 'Doğrulanmış kayıt · kontrol tarihi: ',
            'official': 'Resmi site ↗',
            'source': 'Kaynak',
            'none': 'Doğrulanmış web sitesi yok',
        },
        'cities': {
            'Kuwait City': 'Kuveyt Şehri',
            'Muscat': 'Maskat',
            'Doha': 'Doha',
            'Manama': 'Manama',
            'Amman': 'Amman',
            'Baghdad': 'Bağdat',
            'Erbil': 'Erbil',
            'Istanbul': 'İstanbul',
            'Riyadh': 'Riyad',
            'Beirut': 'Beyrut',
            'Cairo': 'Kahire',
            'Marrakech': 'Marakeş',
            'Al Khobar': 'El-Huber',
            'Jeddah': 'Cidde',
            'El Gouna': 'El Gouna',
            'Broumana': 'Broumana',
            'Essaouira': 'Essaouira',
            'AlUla': 'Ulâ',
            'Sohar': 'Suhar',
            'Adliya': 'Adliya',
            'Juffair': 'Cüfeyr',
            'Riffa': 'Rifa',
            'Giza': 'Gize',
            'Sheikh Zayed City': 'Şeyh Zayid Şehri',
            'Hurghada': 'Hurgada',
            'Alexandria': 'İskenderiye',
            'Madaba': 'Madaba',
            'Dead Sea': 'Ölü Deniz',
            'Jerash': 'Jeraş',
            'Tripoli': 'Trablusşam',
            'Antelias': 'Antelyas',
            'Batroun': 'Batroun',
            'Sulaymaniyah': 'Süleymaniye',
            'Duhok': 'Duhok',
            'Bodrum': 'Bodrum',
            'Urla': 'Urla',
            'Casablanca': 'Kazablanka',
            'Fes': 'Fas Şehri',
        },
        'cuisines': {
            'Italian': 'İtalyan',
            'Lebanese': 'Lübnan',
            'Japanese': 'Japon',
            'International': 'Uluslararası',
            'Indian': 'Hint',
            'Contemporary': 'Çağdaş',
            'Seafood': 'Deniz ürünleri',
            'Chinese': 'Çin',
            'Moroccan': 'Fas',
            'Mediterranean': 'Akdeniz',
            'Regional': 'Yöresel',
            'Latin American': 'Latin Amerika',
            'Peruvian': 'Peru',
            'Steakhouse': 'Steak restoranı',
            'Greek': 'Yunan',
            'Italian fine dining': 'İtalyan seçkin yemekleri',
            'Modern Turkish': 'Modern Türk',
            'Greek-Mediterranean': 'Yunan-Akdeniz',
            'French-Mediterranean': 'Fransız-Akdeniz',
            'Persian': 'İran',
            'Japanese fusion': 'Japon füzyon',
            'Fine dining': 'Seçkin yemekler',
            'Mexican': 'Meksika',
            'Middle Eastern': 'Orta Doğu',
            'Restaurant': 'Restoran',
            'Iraqi': 'Irak',
            'Turkish': 'Türk',
            'Japanese; Peruvian': 'Japon; Peru',
            'Grill': 'Izgara',
            'Modern Cantonese': 'Modern Kanton',
            'French brasserie': "Fransız brasserie'si",
            'International steakhouse': 'Uluslararası steak restoranı',
            'Mediterranean fusion': 'Akdeniz füzyon',
            'Japanese izakaya': 'Japon izakaya',
            'Contemporary grill': 'Çağdaş ızgara',
            'French steakhouse': 'Fransız steak restoranı',
            'Turkish; Steak House': 'Türk; steak restoranı',
            'Kuwaiti contemporary': 'Çağdaş Kuveyt',
            'Indian; Thai; Seafood': 'Hint; Tayland; deniz ürünleri',
            'Mediterranean; Lebanese': 'Akdeniz; Lübnan',
            'Barbecue steakhouse': 'Barbekü ve steak restoranı',
            'Omani': 'Umman',
            'Thai': 'Tayland',
            'Polynesian': 'Polinezya',
            'Japanese-Peruvian': 'Japon-Peru',
            'Japanese; Korean': 'Japon; Kore',
            'Japanese; Sushi; Teppanyaki': 'Japon; suşi; teppanyaki',
            'Modern Indian': 'Modern Hint',
            'American; French; Italian': 'Amerikan; Fransız; İtalyan',
            'Japanese robatayaki': 'Japon robatayaki',
            'Mediterranean, seafood': 'Akdeniz, deniz ürünleri',
            'Steak house': 'Steak restoranı',
            'Japanese-Peruvian Nikkei': 'Nikkei (Japon-Peru)',
            'Seafood, mediterranean': 'Deniz ürünleri, Akdeniz',
            'Lebanese, bar and grill': 'Lübnan, bar ve ızgara',
            'Cocktail bar / dining': 'Kokteyl barı / yemek',
            'Levantine rooftop dining': 'Çatı terasında Şam mutfağı',
            'French': 'Fransız',
            'Modern Lebanese': 'Modern Lübnan',
            'Lebanese / Levantine': 'Lübnan / Şam',
            'European brasserie / steakhouse': "Avrupa brasserie'si / steak restoranı",
            'French-Italian-Californian brasserie': "Fransız-İtalyan-Kaliforniya brasserie'si",
            'Levantine / Middle Eastern': 'Şam / Orta Doğu',
            'Asian / Japanese': 'Asya / Japon',
            'International, regional': 'Uluslararası, yöresel',
            'Rooftop grill': 'Çatı terasında ızgara',
            'Modern Levantine': 'Modern Şam',
            'Armenian-Lebanese': 'Ermeni-Lübnan',
            'French fine dining': 'Fransız seçkin yemekleri',
            'German': 'Alman',
            'Lebanese, seafood': 'Lübnan, deniz ürünleri',
            'Lebanese / Armenian': 'Lübnan / Ermeni',
            'Armenian-Lebanese fine dining': 'Ermeni-Lübnan seçkin yemekleri',
            'Italian, american': 'İtalyan, Amerikan',
            'Lebanese, arab': 'Lübnan, Arap',
            'Elegant dining': 'Seçkin ve şık yemekler',
            'Steakhouse; Middle Eastern': 'Steak restoranı; Orta Doğu',
            'Premium dining': 'Üst düzey yemekler',
            'Lebanese; Arab': 'Lübnan; Arap',
            'Yemeni mandi': 'Yemen mandisi',
            'Syrian': 'Suriye',
            'Italian-Japanese': 'İtalyan-Japon',
            'International fine dining': 'Uluslararası seçkin yemekler',
            'International and regional': 'Uluslararası ve yöresel',
            'Eastern; Syrian; Kurdish': 'Doğu; Suriye; Kürt',
            'International and seafood': 'Uluslararası ve deniz ürünleri',
            'Fusion fine dining': 'Seçkin füzyon yemekleri',
            'Fusion rooftop': 'Çatı terasında füzyon',
            'Mediterranean and Asian': 'Akdeniz ve Asya',
            'Modern European / Turkish': 'Modern Avrupa / Türk',
            'Turkish, italian, french': 'Türk, İtalyan, Fransız',
            'Modern Turkish / Mediterranean': 'Modern Türk / Akdeniz',
            'Greek, turkish': 'Yunan, Türk',
            'Mediterranean fine dining': 'Akdeniz seçkin yemekleri',
            'Modern Turkish fine dining': 'Modern Türk seçkin yemekleri',
            'French, local, moroccan': 'Fransız, yerel, Fas',
            'Regional, fish': 'Yöresel, balık',
            'Moroccan, regional': 'Fas, yöresel',
        },
    },
    'ckb': {
        'labels': {
            'verified': 'تۆماری پشتڕاستکراوە · پشکنراو لە ',
            'official': 'ماڵپەڕی فەرمی ↗',
            'source': 'سەرچاوە',
            'none': 'ماڵپەڕی پشتڕاستکراوە نییە',
        },
        'cities': {
            'Kuwait City': 'شاری کوەیت',
            'Muscat': 'مەسکەت',
            'Doha': 'دەوحە',
            'Manama': 'مەنامە',
            'Amman': 'عەممان',
            'Baghdad': 'بەغدا',
            'Erbil': 'هەولێر',
            'Istanbul': 'ئەستەنبوڵ',
            'Riyadh': 'ڕیاز',
            'Beirut': 'بەیروت',
            'Cairo': 'قاهیرە',
            'Marrakech': 'مەراکەش',
            'Al Khobar': 'خوبەر',
            'Jeddah': 'جیددە',
            'El Gouna': 'گۆنە',
            'Broumana': 'برۆمانا',
            'Essaouira': 'سەویرە',
            'AlUla': 'عولا',
            'Sohar': 'سوحار',
            'Adliya': 'عەدلیە',
            'Juffair': 'جوفەیر',
            'Riffa': 'ریفەع',
            'Giza': 'جیزە',
            'Sheikh Zayed City': 'شاری شێخ زایەد',
            'Hurghada': 'غوردەقە',
            'Alexandria': 'سکەندەریە',
            'Madaba': 'مادەبا',
            'Dead Sea': 'دەریای مردوو',
            'Jerash': 'جەرەش',
            'Tripoli': 'تەرابلوس',
            'Antelias': 'ئەنتلیاس',
            'Batroun': 'بەترۆن',
            'Sulaymaniyah': 'سلێمانی',
            'Duhok': 'دهۆک',
            'Bodrum': 'بودروم',
            'Urla': 'ئورلا',
            'Casablanca': 'کازابلانکا',
            'Fes': 'فاس',
        },
        'cuisines': {
            'Italian': 'ئیتاڵی',
            'Lebanese': 'لوبنانی',
            'Japanese': 'ژاپۆنی',
            'International': 'نێودەوڵەتی',
            'Indian': 'هیندی',
            'Contemporary': 'هاوچەرخ',
            'Seafood': 'خواردنی دەریایی',
            'Chinese': 'چینی',
            'Moroccan': 'مەغریبی',
            'Mediterranean': 'دەریای ناوەڕاست',
            'Regional': 'خۆجێیی',
            'Latin American': 'ئەمریکای لاتینی',
            'Peruvian': 'پیرۆ',
            'Steakhouse': 'ڕیستۆرانتی ستێک',
            'Greek': 'یۆنانی',
            'Italian fine dining': 'خواردنی نایابی ئیتاڵی',
            'Modern Turkish': 'تورکی مۆدێرن',
            'Greek-Mediterranean': 'یۆنانی-دەریای ناوەڕاست',
            'French-Mediterranean': 'فەڕەنسی-دەریای ناوەڕاست',
            'Persian': 'فارسی',
            'Japanese fusion': 'تێکەڵەی ژاپۆنی',
            'Fine dining': 'خواردنی نایاب',
            'Mexican': 'مەکسیکی',
            'Middle Eastern': 'ڕۆژهەڵاتی ناوەڕاست',
            'Restaurant': 'ڕیستۆرانت',
            'Iraqi': 'عێراقی',
            'Turkish': 'تورکی',
            'Japanese; Peruvian': 'ژاپۆنی؛ پیرۆ',
            'Grill': 'برژاو',
            'Modern Cantonese': 'کانتۆنی مۆدێرن',
            'French brasserie': 'براسێریی فەڕەنسی',
            'International steakhouse': 'ڕیستۆرانتی ستێکی نێودەوڵەتی',
            'Mediterranean fusion': 'تێکەڵەی دەریای ناوەڕاست',
            'Japanese izakaya': 'ئیزاکایای ژاپۆنی',
            'Contemporary grill': 'برژاوی هاوچەرخ',
            'French steakhouse': 'ڕیستۆرانتی ستێکی فەڕەنسی',
            'Turkish; Steak House': 'تورکی؛ ڕیستۆرانتی ستێک',
            'Kuwaiti contemporary': 'کوەیتی هاوچەرخ',
            'Indian; Thai; Seafood': 'هیندی؛ تایلەندی؛ خواردنی دەریایی',
            'Mediterranean; Lebanese': 'دەریای ناوەڕاست؛ لوبنانی',
            'Barbecue steakhouse': 'ڕیستۆرانتی ستێک و باربیکیوبیکیو',
            'Omani': 'عومانی',
            'Thai': 'تایلەندی',
            'Polynesian': 'پۆلینیزی',
            'Japanese-Peruvian': 'ژاپۆنی-پیرۆ',
            'Japanese; Korean': 'ژاپۆنی؛ کۆری',
            'Japanese; Sushi; Teppanyaki': 'ژاپۆنی؛ سوشی؛ تێپانیاگی',
            'Modern Indian': 'هیندی مۆدێرن',
            'American; French; Italian': 'ئەمریکی؛ فەڕەنسی؛ ئیتاڵی',
            'Japanese robatayaki': 'ڕۆباتایاکیی ژاپۆنی',
            'Mediterranean, seafood': 'دەریای ناوەڕاست، خواردنی دەریایی',
            'Steak house': 'ڕیستۆرانتی ستێک',
            'Japanese-Peruvian Nikkei': 'نیککەی (ژاپۆنی-پیرۆ)',
            'Seafood, mediterranean': 'خواردنی دەریایی، دەریای ناوەڕاست',
            'Lebanese, bar and grill': 'لوبنانی، بار و برژاو',
            'Cocktail bar / dining': 'باری کۆکتەیل / خواردن',
            'Levantine rooftop dining': 'خواردنی شامی لەسەر سەربان',
            'French': 'فەڕەنسی',
            'Modern Lebanese': 'لوبنانی مۆدێرن',
            'Lebanese / Levantine': 'لوبنانی / شامی',
            'European brasserie / steakhouse': 'براسێریی ئەورووپی / ڕیستۆرانتی ستێک',
            'French-Italian-Californian brasserie': 'براسێریی فەڕەنسی-ئیتاڵی-کالیفۆرنی',
            'Levantine / Middle Eastern': 'شامی / ڕۆژهەڵاتی ناوەڕاست',
            'Asian / Japanese': 'ئاسیایی / ژاپۆنی',
            'International, regional': 'نێودەوڵەتی، خۆجێیی',
            'Rooftop grill': 'برژاو لەسەر سەربان',
            'Modern Levantine': 'شامی مۆدێرن',
            'Armenian-Lebanese': 'ئەرمەنی-لوبنانی',
            'French fine dining': 'خواردنی نایابی فەڕەنسی',
            'German': 'ئەڵمانی',
            'Lebanese, seafood': 'لوبنانی، خواردنی دەریایی',
            'Lebanese / Armenian': 'لوبنانی / ئەرمەنی',
            'Armenian-Lebanese fine dining': 'خواردنی نایابی ئەرمەنی-لوبنانی',
            'Italian, american': 'ئیتاڵی، ئەمریکی',
            'Lebanese, arab': 'لوبنانی، عەرەبی',
            'Elegant dining': 'خواردنی ڕازاوە',
            'Steakhouse; Middle Eastern': 'ڕیستۆرانتی ستێک؛ ڕۆژهەڵاتی ناوەڕاست',
            'Premium dining': 'خواردنی پلە یەکەم',
            'Lebanese; Arab': 'لوبنانی؛ عەرەبی',
            'Yemeni mandi': 'مەندیی یەمەنی',
            'Syrian': 'سووری',
            'Italian-Japanese': 'ئیتاڵی-ژاپۆنی',
            'International fine dining': 'خواردنی نایابی نێودەوڵەتی',
            'International and regional': 'نێودەوڵەتی و خۆجێیی',
            'Eastern; Syrian; Kurdish': 'ڕۆژهەڵاتی؛ سووری؛ کوردی',
            'International and seafood': 'نێودەوڵەتی و خواردنی دەریایی',
            'Fusion fine dining': 'خواردنی نایابی تێکەڵ',
            'Fusion rooftop': 'خواردنی تێکەڵ لەسەر سەربان',
            'Mediterranean and Asian': 'دەریای ناوەڕاست و ئاسیایی',
            'Modern European / Turkish': 'ئەورووپی مۆدێرن / تورکی',
            'Turkish, italian, french': 'تورکی، ئیتاڵی، فەڕەنسی',
            'Modern Turkish / Mediterranean': 'تورکی مۆدێرن / دەریای ناوەڕاست',
            'Greek, turkish': 'یۆنانی، تورکی',
            'Mediterranean fine dining': 'خواردنی نایابی دەریای ناوەڕاست',
            'Modern Turkish fine dining': 'خواردنی نایابی تورکی مۆدێرن',
            'French, local, moroccan': 'فەڕەنسی، ناوچەیی، مەغریبی',
            'Regional, fish': 'خۆجێیی، ماسی',
            'Moroccan, regional': 'مەغریبی، خۆجێیی',
        },
    },
}

def translated_expand_row(row, lang):
    t = FD_TRANSLATIONS[lang]
    lab = t['labels']

    def parts(cell, fn):
        return ''.join(part if part.startswith('<') else fn(part)
                       for part in re.split(r'(<[^>]+>)', cell))

    cells = list(re.finditer(r'<td>(.*?)</td>', row, re.S))
    if len(cells) != 5:
        return row
    links = {
        'Official site ↗': lab['official'],
        'Official website ↗': lab['official'],
        'Source': lab['source'],
        'No verified website': lab['none'],
    }
    replacements = {
        1: parts(cells[1].group(1), lambda x: x.replace('Verified listing · checked ', lab['verified'])),
        2: t['cuisines'].get(cells[2].group(1), cells[2].group(1)),
        3: t['cities'].get(cells[3].group(1), cells[3].group(1)),
        4: parts(cells[4].group(1), lambda x: links.get(x, x.replace('No verified website', lab['none']))),
    }
    for i in sorted(replacements, reverse=True):
        row = row[:cells[i].start(1)] + replacements[i] + row[cells[i].end(1):]
    return row

def apply_finedining_expand_languages(root):
    import json as _j
    p = os.path.join(root, 'assets', 'finedining-expand.json')
    if not os.path.exists(p):
        return
    rows = _j.load(open(p, encoding='utf-8'))
    for lang in ('fr', 'tr', 'ckb'):
        for c, rs in rows.items():
            fp = os.path.join(root, lang, c, 'fine-dining.html')
            if not os.path.exists(fp):
                continue
            with open(fp, encoding='utf-8') as f:
                h = f.read()
            if '2026-12-29' in h or '</tbody>' not in h:
                continue
            translated = [translated_expand_row(r, lang) for r in rs]
            h = h.replace('</tbody>', '\n'.join(translated) + '\n</tbody>', 1)
            h = sync_finedining_counts(h, lang)
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(h)

def apply_touristic_analytics(root):
    import glob as _g
    gid='G-PNY8SHN97G'
    snip=('<head>\n<!-- Google tag (gtag.js) -->\n'
          '<script async src="https://www.googletagmanager.com/gtag/js?id='+gid+'"></script>\n'
          '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag(\'js\',new Date());gtag(\'config\',\''+gid+'\');</script>')
    for fp in sorted(_g.glob(os.path.join(root,'*-touristic-places.html'))+ _g.glob(os.path.join(root,'*','*-touristic-places.html'))):
        h=open(fp,encoding='utf-8').read()
        if gid in h or '<head>' not in h: continue
        h=h.replace('<head>',snip,1)
        open(fp,'w',encoding='utf-8').write(h)

# --- Visible menu/language bar (Perez 2026-12-31) ---
# On phones the shared mobile-nav CSS hides nav+langs and leaves only the
# hamburger, so the language and menu bars were invisible on first screen.
# Inject a visible bar (language dropdown / For Business / menu) into every
# header; idempotent, design-only, existing hrefs reused.
VB_LABELS = {
 "en": ("Language", "For Business", "Menu"),
 "ar": ("اللغة", "للأعمال", "القائمة"),
 "fr": ("Langue", "Entreprises", "Menu"),
 "tr": ("Dil", "İşletmeler için", "Menü"),
 "ckb": ("زمان", "بۆ کار", "لیست"),
}
VB_CSS = """
.inf-visible-bar{display:none}
@media(max-width:899.98px){
 header.inf-mobile-header>.inf-mobile-bar>.inf-visible-bar{display:flex!important;order:2!important;flex:0 0 100%!important;gap:6px!important;align-items:center!important;padding:8px 0 2px!important;box-sizing:border-box!important}
 .inf-visible-bar details{position:relative;flex:1 1 auto}
 .inf-visible-bar summary{list-style:none;cursor:pointer;white-space:nowrap;text-align:center;font-weight:700;font-size:13px;padding:10px 8px;border-radius:999px;background:#111;border:1px solid #444;color:#fff}
 .inf-visible-bar summary::-webkit-details-marker{display:none}
 .inf-visible-bar .vb-panel{position:fixed;inset-inline:14px;top:132px;z-index:1001;max-height:66vh;overflow-y:auto;border-radius:18px;padding:10px;background:#101214;border:1px solid #333;box-shadow:0 24px 60px rgba(0,0,0,.5)}
 .inf-visible-bar .vb-panel a{display:block;text-decoration:none;padding:11px 12px;border-radius:12px;font-size:15px;color:#dfe5ea}
 .inf-visible-bar .vb-panel a:hover{background:#1b1f23;color:#fff}
}

/* MEA header overflow fix 2026-12-31 (Perez screenshot): header children
   (desktop nav + langs row + details.menu + mobile toggle/panel + visible
   bar) must never render together/run together on phones. Final block in
   every generator source (design CSS, mobile_nav CSS, VB_CSS and the
   ghost-black style injected last at deploy) so it wins regardless of
   which earlier header layer a page carries. Design-only: no href,
   content, SEO, Analytics or form changes. */
html,body{overflow-x:clip!important;max-width:100%!important}
header.site-header,header.inf-mobile-header{background:#000!important;color:#f5f5f5!important;border-bottom:1px solid #2e2e2e!important;max-width:100%!important;box-sizing:border-box!important}
header.site-header .brand,header.inf-mobile-header .brand{display:flex!important;align-items:center!important;gap:8px!important;min-width:0!important;color:#fff!important;text-decoration:none!important}
header.site-header .brand img.ghost-logo,header.inf-mobile-header .brand img.ghost-logo,header.site-header .brand img.brand-logo.ghost-logo{display:block!important;width:40px!important;height:33px!important;flex:0 0 40px!important;object-fit:cover!important;border-radius:9px!important;background:#000!important}
header.site-header .brand-name,header.inf-mobile-header .brand-name{white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;min-width:0!important;color:#fff!important}
@media(max-width:899.98px){
 header.site-header>.hd,header.inf-mobile-header>.inf-mobile-bar{display:flex!important;flex-wrap:wrap!important;align-items:center!important;justify-content:space-between!important;gap:0!important;width:100%!important;max-width:100%!important;min-width:0!important;box-sizing:border-box!important;margin:0!important;padding:8px 12px!important;overflow:visible!important}
 /* Desktop duplicates: destinations stay reachable once, via the visible
    bar (language / For Business / menu) and the hamburger panel. */
 header.site-header>.hd>nav.nav,header.site-header>.hd>nav.langs,header.site-header>.hd>details.menu,header.inf-mobile-header>.inf-mobile-bar>nav.nav,header.inf-mobile-header>.inf-mobile-bar>nav.langs,header.inf-mobile-header>.inf-mobile-bar>details.menu{display:none!important}
 header.site-header .brand,header.inf-mobile-header .brand{flex:1 1 auto!important;max-width:calc(100% - 54px)!important;margin:0!important;order:0!important}
 header.site-header .brand-name,header.inf-mobile-header .brand-name{font-size:clamp(13px,4vw,17px)!important}
 header.site-header .inf-mobile-toggle,header.inf-mobile-header .inf-mobile-toggle{display:inline-flex!important;align-items:center!important;justify-content:center!important;flex:0 0 44px!important;width:44px!important;height:44px!important;min-width:44px!important;margin:0 0 0 auto!important;padding:0!important;border:1px solid #454545!important;border-radius:11px!important;background:#111!important;color:#fff!important;cursor:pointer!important;order:1!important;box-sizing:border-box!important}
 html[dir=rtl] header.site-header .inf-mobile-toggle,html[dir=rtl] header.inf-mobile-header .inf-mobile-toggle{margin:0 auto 0 0!important}
 header.site-header .inf-mobile-panel,header.inf-mobile-header .inf-mobile-panel{display:none!important;flex:0 0 100%!important;width:100%!important;max-width:100%!important;box-sizing:border-box!important;order:3!important;margin:8px 0 0!important;padding:10px 12px 14px!important;background:#0d0d0d!important;color:#f5f5f5!important;border:1px solid #3a3a3a!important;border-radius:12px!important;max-height:calc(100dvh - 150px)!important;overflow-x:hidden!important;overflow-y:auto!important;text-align:start!important}
 header.site-header.inf-menu-open .inf-mobile-panel,header.inf-mobile-header.inf-menu-open .inf-mobile-panel{display:block!important}
 header.site-header .inf-mobile-links,header.inf-mobile-header .inf-mobile-links{display:flex!important;flex-direction:column!important;width:100%!important;max-width:100%!important}
 header.site-header .inf-mobile-links a,header.inf-mobile-header .inf-mobile-links a{display:block!important;padding:9px 4px!important;color:#f0f0f0!important;text-decoration:none!important;font-size:16px!important;line-height:1.4!important;white-space:normal!important;overflow-wrap:anywhere!important;border-bottom:1px solid #2e2e2e!important;background:transparent!important;box-sizing:border-box!important}
 header.site-header .inf-mobile-links a.inf-mobile-map,header.inf-mobile-header .inf-mobile-links a.inf-mobile-map{display:flex!important;align-items:center!important;gap:9px!important;color:#fff!important;background:#1a1a1a!important;border:1px solid #454545!important;border-radius:8px!important;padding:9px 10px!important;margin:4px 0!important;font-weight:700!important}
 header.site-header .inf-mobile-lang-label,header.inf-mobile-header .inf-mobile-lang-label{display:block!important;margin:14px 0 8px!important;color:#c9ced6!important;font-size:13px!important;font-weight:600!important}
 header.site-header .inf-mobile-langs,header.inf-mobile-header .inf-mobile-langs{display:flex!important;flex-wrap:wrap!important;gap:8px!important;width:100%!important;max-width:100%!important}
 header.site-header .inf-mobile-langs a,header.site-header .inf-mobile-langs span,header.inf-mobile-header .inf-mobile-langs a,header.inf-mobile-header .inf-mobile-langs span{display:inline-flex!important;align-items:center!important;justify-content:center!important;min-height:40px!important;padding:6px 10px!important;border:1px solid #454545!important;border-radius:8px!important;font-size:14px!important;color:#f5f5f5!important;background:#111!important;text-decoration:none!important;box-sizing:border-box!important}
 header.site-header .inf-mobile-panel a.inf-mobile-cta,header.inf-mobile-header .inf-mobile-panel a.inf-mobile-cta{display:block!important;margin-top:14px!important;padding:12px 14px!important;text-align:center!important;background:#161a1f!important;color:#e8edf2!important;border:1px solid #3a4249!important;border-radius:10px!important;font-weight:700!important;text-decoration:none!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar,header.inf-mobile-header .inf-visible-bar{display:flex!important;order:2!important;flex:0 0 100%!important;width:100%!important;max-width:100%!important;min-width:0!important;gap:6px!important;align-items:center!important;padding:8px 0 2px!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar details,header.inf-mobile-header .inf-visible-bar details{position:relative!important;flex:1 1 0!important;min-width:0!important}
 header.site-header .inf-visible-bar summary,header.inf-mobile-header .inf-visible-bar summary{list-style:none!important;cursor:pointer!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;text-align:center!important;font-weight:700!important;font-size:12.5px!important;line-height:1.25!important;padding:10px 4px!important;border-radius:999px!important;background:#111!important;border:1px solid #454545!important;color:#fff!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar summary::-webkit-details-marker,header.inf-mobile-header .inf-visible-bar summary::-webkit-details-marker{display:none!important}
 header.site-header .inf-visible-bar .vb-panel,header.inf-mobile-header .inf-visible-bar .vb-panel{display:none!important}
 header.site-header .inf-visible-bar details[open] .vb-panel,header.inf-mobile-header .inf-visible-bar details[open] .vb-panel{display:block!important;position:fixed!important;inset-inline:12px!important;top:128px!important;z-index:1001!important;max-height:calc(100dvh - 150px)!important;overflow-y:auto!important;overflow-x:hidden!important;border-radius:16px!important;padding:10px!important;background:#0d0d0d!important;border:1px solid #3a3a3a!important;box-shadow:0 24px 60px rgba(0,0,0,.5)!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar .vb-panel a,header.inf-mobile-header .inf-visible-bar .vb-panel a{display:block!important;text-decoration:none!important;padding:11px 12px!important;border-radius:12px!important;font-size:15px!important;color:#e8edf2!important;background:transparent!important;white-space:normal!important;overflow-wrap:anywhere!important;box-sizing:border-box!important}
}
@media(min-width:900px){
 header.site-header .inf-mobile-toggle,header.site-header .inf-mobile-panel,header.site-header .inf-visible-bar,header.inf-mobile-header .inf-mobile-toggle,header.inf-mobile-header .inf-mobile-panel,header.inf-mobile-header .inf-visible-bar{display:none!important}
}
"""
VB_JS = """<script id="inf-visible-bar-js">(function(){var d=document.querySelectorAll('.inf-visible-bar details');d.forEach(function(x){x.addEventListener('toggle',function(){if(x.open)d.forEach(function(y){if(y!==x)y.open=false;});});});document.addEventListener('click',function(e){d.forEach(function(x){if(x.open&&!x.contains(e.target))x.open=false;});});})();</script>"""

def apply_visible_header_bar(root):
    names = {"en": "English", "ar": "العربية", "fr": "Français",
             "tr": "Türkçe", "ckb": "کوردی"}
    codes = {"en": "EN", "ar": "عربي", "fr": "FR", "tr": "TR", "ckb": "کوردی"}
    biz = [("https://infinitle.com/agents.html#vault", "Data Vault"),
           ("https://infinitle.com/api-demo.html", "Vault API demo"),
           ("https://infinitle.com/agents.html", "Agent Network"),
           ("https://infinitle.com/partners.html", "Partners"),
           ("https://infinitle.com/advertise.html", "Media kit"),
           ("https://infinitle.com/briefing.html", "Briefing request"),
           ("https://ghost.infinitle.com/preview.html", "Ghost (private beta)")]
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "notrack", "node_modules", "assets")]
        for name in files:
            if not name.endswith(".html") or name.startswith("google"):
                continue
            fp = os.path.join(base, name)
            h = open(fp, encoding="utf-8", errors="replace").read()
            if "<header" not in h or "</header>" not in h:
                continue
            h = re.sub(r"<!--inf-visible-bar:start-->.*?<!--inf-visible-bar:end-->",
                       "", h, flags=re.S)
            h = re.sub(r'<style id="inf-visible-bar-css">.*?</style>', "", h, flags=re.S)
            h = re.sub(r'<script id="inf-visible-bar-js">.*?</script>', "", h, flags=re.S)
            lm = re.search(r'<html[^>]*lang="([a-z]+)"', h)
            lang = lm.group(1) if lm and lm.group(1) in VB_LABELS else "en"
            lang_label, biz_label, menu_label = VB_LABELS[lang]
            header = h[h.find("<header"):h.find("</header>")]
            lang_items = ""
            navm = re.search(r'<nav\b[^>]*class="langs"[^>]*>(.*?)</nav>', header, re.S | re.I)
            if navm:
                for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', navm.group(1), re.S | re.I):
                    href = re.search(r'href="([^"]*)"', m.group(1))
                    code = re.search(r'hreflang="([^"]*)"', m.group(1))
                    if href:
                        c = code.group(1) if code else ""
                        lang_items += '<a href="%s"%s>%s</a>' % (
                            E(href.group(1), quote=True),
                            (' hreflang="%s" lang="%s"' % (c, c)) if c else "",
                            E(names.get(c, re.sub("<[^>]+>", "", m.group(2)).strip())))
            if not lang_items:
                continue
            # MEA header overflow fix: Ghost mark-only logo in header on
            # static/residual pages too (old badger picture/img swapped,
            # inserted when the brand has no img). Design-only, idempotent.
            _ghost = ('<img class="ghost-logo" '
                      'src="https://infinitle.com/assets/img/ghost-logo.svg?v=20261231" '
                      'alt="" width="44" height="36" decoding="async">')
            _hs, _he = h.find("<header"), h.find("</header>")
            _hdr = h[_hs:_he]
            _hdr2 = re.sub(r"<picture>(?:(?!</picture>).)*?(?:brand-logo|infinitle-badger)(?:(?!</picture>).)*?</picture>",
                           _ghost, _hdr, count=1, flags=re.S | re.I)
            if _hdr2 == _hdr:
                _hdr2 = re.sub(r'<img[^>]*class="[^"]*brand-logo[^"]*"[^>]*>',
                               _ghost, _hdr, count=1, flags=re.I)
            if _hdr2 == _hdr and "ghost-logo" not in _hdr:
                _hdr2 = re.sub(r'(<a\b[^>]*class="brand"[^>]*>)', r"\1" + _ghost,
                               _hdr, count=1, flags=re.I)
            h = h[:_hs] + _hdr2 + h[_he:]
            menu_items = ""
            navm = re.search(r'<nav\b[^>]*class="nav"[^>]*>(.*?)</nav>', header, re.S | re.I)
            if navm:
                menu_items = navm.group(1)
            biz_items = "".join('<a href="%s">%s</a>' % (u, E({'en': 'Ghost (private beta)', 'ar': 'Ghost (نسخة تجريبية خاصة)', 'fr': 'Ghost (bêta privée)', 'tr': 'Ghost (özel beta)', 'ckb': 'Ghost (وەشانی تاقیکردنەوەی تایبەت)'}.get(lang, t) if t == "Ghost (private beta)" else t)) for u, t in biz)
            bar = ("<!--inf-visible-bar:start-->"
                   '<nav class="inf-visible-bar" aria-label="Infinitle">'
                   '<details><summary aria-label="%s">🌐 %s ▾</summary>'
                   '<div class="vb-panel">%s</div></details>'
                   '<details><summary>%s ▾</summary>'
                   '<div class="vb-panel">%s</div></details>'
                   '<details><summary aria-label="%s">☰ %s</summary>'
                   '<div class="vb-panel">%s</div></details></nav>'
                   "<!--inf-visible-bar:end-->") % (
                       E(lang_label), codes[lang], lang_items,
                       E(biz_label), biz_items,
                       E(menu_label), E(menu_label), menu_items)
            idx = h.rfind("</div>", 0, h.find("</header>"))
            if idx < 0:
                continue
            h = h[:idx] + bar + h[idx:]
            h = h.replace("</head>",
                          '<style id="inf-visible-bar-css">' + VB_CSS + "</style></head>", 1)
            if "</body>" in h:
                h = h.replace("</body>", VB_JS + "</body>", 1)
            open(fp, "w", encoding="utf-8").write(h)


GHOST_BLACK_CSS = r'''/* Ghost black design 2026-12-31: black/silver/white, design-only override.
   Perez: same black design all pages/websites, fast/light. No content/link changes. */
:root{--bg:#050505!important;--bg2:#0a0a0a!important;--bg-soft:#0d0d0d!important;--panel:#121212!important;--card:#121212!important;--ink:#f5f5f5!important;--tx:#f0f0f0!important;--muted:#b8bcc2!important;--mut:#b8bcc2!important;--line:#2e2e2e!important;--line-strong:#454545!important;--accent:#d7dbe0!important;--accent-ink:#ffffff!important;--accent-soft:#1a1a1a!important;--cy:#e8e8e8!important;--gold:#c0c6ce!important;--acc:#e8e8e8!important;--acc-soft:#1a1a1a!important;--ok:#d7dbe0!important;--ok-bg:#161616!important;--warn:#e8e8e8!important;--warn-bg:#1c1c1c!important;--hue-1:#c0c6ce!important;--hue-2:#9aa0a8!important;--hue-3:#d7dbe0!important;--hue-4:#7d838c!important;color-scheme:dark}
html{background:#050505!important}
html body{background:#050505!important;background-image:none!important;color:#f0f0f0!important}
body :where(p,li,td,th,dd,dt,figcaption,small,label,legend,summary){color:#e6e6e6}
body :where(h1,h2,h3,h4,h5,h6,strong,b){color:#ffffff}
body :where(.muted,.meta,.small,.lead,.lede,.sub,.hint,.desc,.description,.caption,.eyebrow,.kicker,.breadcrumb,.crumbs,.f-about,.f-founder-bio,.founder-role,.f-fr-role,.src-org,.data-meta,.ag-res-desc,.iaw-card-desc,.iaw-card-meta){color:#b8bcc2!important}
body a{color:#e8ecf1!important;text-decoration-color:#6b7280!important;text-underline-offset:3px}
body a:hover,body a:focus-visible{color:#ffffff!important;text-decoration-color:#ffffff!important}
body :where(header,footer,nav,.site-header,.site-footer,.top-hdr,.inf-mobile-header,.inf-mobile-bar,.foot,.f-top,.f-bottom){background:#000000!important;background-image:none!important;color:#f5f5f5!important;border-color:#2e2e2e!important}
body :where(.inf-mobile-panel,.menu-panel,.vb-panel,.iaw-panel,.iaw-drawer,.iaw-bar,.iaw-bridge){background:#0d0d0d!important;background-image:none!important;color:#f5f5f5!important;border-color:#3a3a3a!important}
body :where(.inf-visible-bar summary,.inf-mobile-toggle,.lang-switch a,.langs a,.lang a,.nav a,.menu a){background:#111111!important;color:#ffffff!important;border-color:#454545!important}
body :where(.inf-mobile-panel a,.menu-panel a,.vb-panel a,.inf-mobile-langs a,.inf-mobile-links a){color:#f0f0f0!important;background:transparent!important;border-color:#2e2e2e!important}
body :where(.inf-mobile-map,.inf-mobile-cta){background:#f5f5f5!important;color:#000000!important;border-color:#f5f5f5!important}
body :where(main,section,article,aside,.section,.section-alt,.p-sec,.wrap,.container,.layout,.hero,.page-hero,.mea-hero,.data-hero,.nw,.wp){background-color:#050505!important;background-image:none!important;color:#f0f0f0!important;border-color:#2e2e2e!important}
body :where(.hero,.page-hero,.mea-hero,.data-hero){background:linear-gradient(180deg,#000000,#141414)!important}
body :where([class*="card"]:not(.has-img),[class*="tile"]:not(.has-img),[class*="panel"],[class*="box"],.plate,.item,.result,.ag-res,.iaw-card,.nw-card,.stat,.kpi,.data-kpi,.slot,.rule-item,.notice,.notice-banner,.data-callout,.related-box,.sources-box,.compare-bar,.toolbar,.filter-bar,.controls,.search-row,.nl-sec,.nl-box,.founder-card,.model,.demo,.bubble,.step,.partner,.site,.topic,.agent){background:#121212!important;background-image:none!important;color:#f0f0f0!important;border-color:#333333!important;box-shadow:0 10px 30px rgba(0,0,0,.55)!important}
body :where([class*="card"] a,[class*="tile"] a,.nw-card a){color:#ffffff!important}
body :where(.pill,.chip,.tag,.badge,.cat,.meta-pill,.filter-pill,.chip-btn,.pill-btn,.ag-pill,.ag-chip,.iaw-chip,.iaw-site-pill,.tile-badge,.mea-badge-sq,.tab,.slot-row,.lang-group span){background:#1a1a1a!important;background-image:none!important;color:#e8ecf1!important;border:1px solid #454545!important}
body :where(.pill.active,.chip.active,.tag.active,.tab.active,.filter-pill.active,.chip-btn.active,.ag-pill.is-on,.iaw-chip.is-active,[aria-current="page"],[aria-selected="true"]){background:#f5f5f5!important;color:#000000!important;border-color:#f5f5f5!important}
body :where(.btn,.button,button,.mea-btn,.inf-btn,.ag-submit,.iaw-submit,.hdr-cta,.inf-contact-btn){background:#1c1c1c!important;background-image:none!important;color:#ffffff!important;border:1px solid #555555!important;box-shadow:none!important}
body :where(.btn-primary,.btn-p,.primary,.mea-btn.primary,button[type="submit"],input[type="submit"]){background:#f5f5f5!important;background-image:none!important;color:#000000!important;border-color:#f5f5f5!important}
body :where(.btn:hover,button:hover,.mea-btn:hover){background:#2a2a2a!important;color:#ffffff!important;border-color:#c0c6ce!important}
body :where(.btn-primary:hover,.btn-p:hover,button[type="submit"]:hover){background:#ffffff!important;color:#000000!important}
body :where(input,select,textarea,.ag-input,.iaw-input){background:#111111!important;color:#ffffff!important;border:1px solid #4a4a4a!important;caret-color:#ffffff!important}
body :where(input,textarea)::placeholder{color:#9aa0a8!important;opacity:1!important}
body :where(input[type="checkbox"],input[type="radio"]){accent-color:#c0c6ce!important}
body select option{background:#111111!important;color:#ffffff!important}
body :where(table,.data-table,.p-tbl){background:#0d0d0d!important;color:#f0f0f0!important;border-color:#333333!important}
body :where(th){background:#1c1c1c!important;color:#ffffff!important;border-color:#3a3a3a!important}
body :where(td){background:#0d0d0d!important;color:#e6e6e6!important;border-color:#2e2e2e!important}
body tr:nth-child(even) td{background:#141414!important}
body :where(hr,.divider,.model-divider){border-color:#333333!important;background:#333333!important}
body :where([class*="ticker"],[class*="news"],[class*="jobs"],[class*="review"],[class*="worship"],[class*="vault"],.nw,.wp){background:#0d0d0d!important;background-image:none!important;color:#f0f0f0!important;border-color:#333333!important}
body :where(.grad,.gradient-text){background:linear-gradient(180deg,#ffffff,#9aa0a8)!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important}
body :where(.brand,.brand-name,.iaw-brand,.iaw-brand-name,.f-brand){color:#ffffff!important}
body :where(.ghost-logo,.brand-logo){background:#000000!important}
body :where(img,video,canvas){filter:none!important}
body iframe{background:#ffffff!important;border-color:#333333!important}
body :where(.map,.mena-map-wrap,[class*="map-wrap"],[class*="map"]){background:#111111!important;border-color:#333333!important}
body :where(code,pre,kbd){background:#161616!important;color:#f0f0f0!important;border-color:#333333!important}
body :where(blockquote){background:#101010!important;color:#e6e6e6!important;border-inline-start:3px solid #c0c6ce!important}
body :focus-visible{outline:2px solid #ffffff!important;outline-offset:2px!important}
body ::selection{background:#c0c6ce!important;color:#000000!important}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto!important}body *,body *::before,body *::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}}

/* Ghost contrast fix 2026-12-31 (Perez): no white/light pills with light text,
   no dark text on dark. Design-only; high specificity so it also beats older
   inline <style id="ghost-black"> copies and page-level light styles. */
html body .pill,html body .chip,html body .tag,html body .badge,html body .cat,
html body [class*="-pill"],html body [class*="pill-"],html body .lockpill,
html body [class*="-chip"],html body [class*="chip-"],html body [class*="badge"],
html body [class*="-tag"],html body [class*="tag-"],html body .meta-pill,
html body .data-meta>span,html body .data-meta>a,html body .meta>span,html body .meta>a,
html body .meta-pills>*,html body .f-net li a,html body .f-net li span,
html body .langs a,html body .langs span,html body .lang-switch a,html body .lang-switch span,
html body .inf-mobile-langs a,html body .inf-mobile-langs span,html body .lang-group span,
html body .atlas-chip,html body .site-tag,html body .ag-badge,html body .tab,
html body .slot-row,html body .slot-chip,html body .mea-badge-sq,html body .tile-badge,
html body .notice,html body .v-badge,html body .b-off,html body .b-site,html body .b-sec,html body .b-ind,
html body .c-live,html body .c-stub,html body .c-trk,html body .preset-btn{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
html body .pill *,html body .chip a,html body .tag *,html body .badge *,html body .cat *,
html body [class*="-pill"] *,html body [class*="badge"] *,html body .data-meta>span *,
html body .meta>span *,html body .notice *,html body .slot-chip *{color:#e8edf2!important}
html body a.pill:hover,html body a.chip:hover,html body button.chip:hover,html body .preset-btn:hover,
html body .langs a:hover,html body .lang-switch a:hover,html body .f-net li a:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}
html body .pill.active,html body .chip.active,html body .tag.active,html body .tab.active,
html body .filter-pill.active,html body .chip-btn.active,html body .ag-pill.is-on,
html body .iaw-chip.is-active,html body .lang-switch a.on,html body .langs a.on,
html body [aria-current="page"],html body [aria-selected="true"]{background:#f5f5f5!important;background-image:none!important;color:#000000!important;border-color:#f5f5f5!important}
html body .pill.active *,html body .chip.active *,html body .tab.active *,
html body [aria-current="page"] *,html body [aria-selected="true"] *{color:#000000!important}
html body table td a,html body table th a,html body .data-table a,html body .p-tbl a,html body .cov-tbl a{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important}
html body table td a:hover,html body table th a:hover,html body .data-table a:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}
html body button,html body .btn,html body .button,html body [class*="-btn"],html body .btn-g,html body .btn-ghost,
html body .mea-btn,html body .mea-btn.alt,html body .btn.sec,html body .sp-btn,html body .data-callout a,
html body .nl-row button,html body .f-nl button{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
html body button:hover,html body .btn:hover,html body [class*="-btn"]:hover,html body .mea-btn:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}
html body .btn-primary,html body .btn-p,html body .primary,html body .mea-btn.primary,
html body button[type="submit"],html body input[type="submit"]{background:#f5f5f5!important;background-image:none!important;color:#000000!important;border-color:#f5f5f5!important}
html body .btn-primary:hover,html body .btn-p:hover,html body button[type="submit"]:hover{background:#ffffff!important;color:#000000!important}
/* Plan my move: never a white button/section on the black design */
html body a.btn[href*="plan.html"],html body a[href*="plan.html"].btn-p{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important}
html body a.btn[href*="plan.html"]:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}
html body .plan-box,html body .plan-form,html body .lead-card,html body .p-card,html body .cov-wrap,
html body .about,html body .net-tile,html body .search,html body .ag-form,html body .data-table-wrap,
html body .data-card,html body .f-founder,html body .founder-about,html body .f-stats,html body .tray,
html body .mea-credits li,html body .mea-facts li,html body .mea-sources li,html body .p-gap{background:#12161a!important;background-image:none!important;color:#e8edf2!important;border-color:#3a4249!important;box-shadow:none!important}
html body .p-tbl .p-tot td,html body .cov-tbl th,html body .cov-tbl td,html body .cov-tbl th:first-child,html body .cov-tbl td:first-child{background:#161a1f!important;color:#e8edf2!important;border-color:#3a4249!important}
html body .muted,html body .meta,html body .small,html body .lead,html body .lede,html body .sub,
html body .hint,html body .desc,html body .description,html body .caption,html body .eyebrow,
html body .kicker,html body .breadcrumb,html body .crumbs,html body .crumbs a,html body .data-meta,
html body .data-count,html body .data-kpi span,html body .data-card p,html body .data-card li,
html body .data-callout span,html body .nl-box p,html body .f-nl-copy,html body .nl-consent,
html body .p-sub,html body .p-note,html body .slot-bar,html body .v-ledger,html body .ag-chips-lbl,
html body .iaw-card-desc,html body .iaw-card-meta,html body .nw small,html body .nw-card small,
html body small,html body figcaption,html body .f-about,html body .src-org{color:#aeb8c2!important}
html body .data-kpi b,html body .data-callout strong,html body .nl-box h2,html body .f-nl-copy strong,
html body .nw-card h3,html body .nw-card a,html body .p-kpi{color:#ffffff!important}
html body input,html body select,html body textarea,html body .ag-input,html body .iaw-input,
html body .plan-form input,html body .lead-grid input,html body .lead-grid select,html body .lead-grid textarea,
html body .data-tools input,html body .nl-row input,html body .f-nl input{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;caret-color:#e8edf2!important}
html body input::placeholder,html body textarea::placeholder{color:#aeb8c2!important;opacity:1!important}
html body select option{background:#161a1f!important;color:#e8edf2!important}
/* Golden Vault: gold button keeps gold bg + dark text; vault text stays light on dark */
html body a.btn[href*="#vault"],html body a[href="#vault"]{background:linear-gradient(135deg,#f6d365,#d4af37 55%,#b8860b)!important;color:#231a00!important;border:2px solid #8a6508!important}
html body .fbar a[href*="#vault"],html body footer a[href*="#vault"]{background:transparent!important;background-image:none!important;color:#e8c766!important;border:0!important}
html body .vault,html body [class*="vault"] .vault-card{background:#171106!important;background-image:none!important;color:#f5e6b8!important;border-color:#c9a227!important}
html body .vault h2,html body .vault h3,html body .vault-card b,html body .vault strong,html body .vault b{color:#ffd95e!important}
html body .vault p,html body .vault li,html body .vault td,html body .vault-card,html body .vault-card p{color:#f0dfae!important}
html body .vault .p-sub{color:#e8c766!important}
html body .vault a,html body .vault code{color:#ffe9a3!important;background:rgba(0,0,0,.35)!important}
/* Briefing CTA: dark pill, light text (never white / white-on-white) */
html body a.btn[href*="briefing"],html body .hdr-cta,html body .inf-mobile-cta,html body .inf-contact-btn{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
html body a.btn[href*="briefing"]:hover,html body .hdr-cta:hover,html body .inf-mobile-cta:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}

/* Ghost white-card sweep 2026-12-31 (Perez): Agent Majlis white box + every
   remaining white/light card or container network-wide goes dark with light
   readable text. Design-only, appended after the contrast block. */
html body .majlis,html body [class*="majlis"],html body .turn,html body .consensus,
html body .challenge,html body .callout,html body [class*="callout"],html body .dir,
html body .empty,html body .band,html body .look,html body .note,html body .pc,
html body .place,html body .shop,html body .toc,html body .filters,
html body .disclaimer,html body .f-nl,html body .form,html body .contact-form,
html body .mk-form,html body form.mk-form,html body .sp-layer,html body .msg,
html body .facts>div,html body .kv>div,html body .combos>div,html body .value>div,
html body .svc-list a,html body .retail a,
html body [class*="white-card"],html body [class*="light-card"],html body [class*="cream"],
html body div[style*="background:#fff"],html body div[style*="background: #fff"],
html body div[style*="background:white"],html body div[style*="background: white"],
html body div[style*="background-color:#fff"],html body div[style*="background-color: #fff"],
html body section[style*="background:#fff"],html body section[style*="background: #fff"],
html body section[style*="background:white"],html body article[style*="background:#fff"],
html body article[style*="background: #fff"],html body article[style*="background:white"],
html body aside[style*="background:#fff"],html body aside[style*="background:white"],
html body li[style*="background:#fff"],html body li[style*="background:white"]{background:#12161a!important;background-image:none!important;color:#e8edf2!important;border-color:#3a4249!important;box-shadow:none!important}
html body .majlis .q,html body .majlis h2,html body .majlis h3,html body .turn b,
html body .consensus b,html body .challenge b,html body .callout h2,html body .callout h3,
html body .band h2,html body .band h3,html body .place h3,html body .shop h3,
html body .look h3,html body .note h3,html body .toc h2,html body .toc h3{color:#ffffff!important}
html body .majlis p,html body .majlis li,html body .turn p,html body .callout p,
html body .callout li,html body .band p,html body .band li,html body .place p,
html body .shop p,html body .look p,html body .note p,html body .empty,
html body .disclaimer,html body .dir p,html body .dir li,html body .f-nl p,
html body .form p,html body .contact-form p,html body .msg{color:#dfe5ea!important}
html body .majlis .p-sub,html body .turn .cite,html body .majlis small,
html body .turn small,html body .callout small,html body .place small,
html body .shop small{color:#aeb8c2!important}
html body .majlis a,html body .turn a,html body .callout a,html body .band a,
html body .place a,html body .shop a,html body .toc a,html body .dir a{color:#ffffff!important}
html body .af,html body .bd,html body .ei,html body .nb-count,
html body .r-Good,html body .r-Outstanding,html body .r-VeryGood,html body .r-Weak,
html body .r-VeryWeak,html body .r-none,html body .s-mixed,html body .s-np,html body .s-offplan,
html body .s-planned,html body .key i{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important}
html body .skip,html body .skip:focus{background:#161a1f!important;color:#ffffff!important}
html body .eyebrow::before{background:#c0c6ce!important}

/* Ghost pill/inline sweep 2026-12-31 (Perez): advertise white pills (.tags li,
   .lead-cats li) + every remaining tag/chip/pill list and inline white/light
   background network-wide goes dark with light readable text. Design-only,
   appended after the white-card sweep. */
html body .tags li,html body .tags a,html body ul.tags>*,html body [class*="tags"] li,
html body [class*="tags"] a,html body .lead-cats li,html body .lead-cats a,
html body [class*="lead-cat"] li,html body .segments li,html body [class*="segment"] li,
html body .choices label,html body .mk .tags li,html body .mk .lead-cats li,
html body .mk .choices label,html body .chips>*,html body [class*="chips"]>*,
html body .pills>*,html body [class*="pills"]>*,html body .badges>*,
html body [class*="badges"]>*,html body .mk .kpi,html body .mk .status,html body .mk .label,
html body .mk form.mk-form,html body .mk .msg.err{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
html body .tags li *,html body .lead-cats li *,html body .choices label *,
html body .chips>* *,html body .pills>* *,html body .mk .kpi *,
html body .mk .status *{color:#e8edf2!important}
html body .mk .kpi b,html body .mk .status h2{color:#ffffff!important}
html body .mk .kpi>span,html body .mk .kpi b.pending{color:#aeb8c2!important}
html body .tags a:hover,html body .lead-cats a:hover,html body .chips a:hover,
html body .pills a:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}
/* Inline white/light backgrounds on any element (span/a/li/p/td/button/pre/code
   included, not only div/section): dark bg + light text. Images, iframes,
   canvas, svg and the gold vault CTA keep their own colours. */
html body [style*="background:#fff"]:not(img):not(iframe):not(canvas):not(svg):not([href*="#vault"]),
html body [style*="background: #fff"]:not(img):not(iframe):not(canvas):not(svg):not([href*="#vault"]),
html body [style*="background:#ffffff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background: #ffffff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background: white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#fff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color: #fff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color: white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#f8fafc"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background: #f8fafc"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#f1f5f9"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#f5f5f5"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#fafafa"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#fef"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#f8fafc"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#f1f5f9"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#f5f5f5"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:rgb(255"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:rgb(255"]:not(img):not(iframe):not(canvas):not(svg){background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border-color:#3a4249!important;box-shadow:none!important}
html body [style*="background:#fff"] *,html body [style*="background:white"] *,
html body [style*="background:#f8fafc"] *{color:#e8edf2!important}
/* MEA header overflow fix 2026-12-31 (Perez screenshot): header children
   (desktop nav + langs row + details.menu + mobile toggle/panel + visible
   bar) must never render together/run together on phones. Final block in
   every generator source (design CSS, mobile_nav CSS, VB_CSS and the
   ghost-black style injected last at deploy) so it wins regardless of
   which earlier header layer a page carries. Design-only: no href,
   content, SEO, Analytics or form changes. */
html,body{overflow-x:clip!important;max-width:100%!important}
header.site-header,header.inf-mobile-header{background:#000!important;color:#f5f5f5!important;border-bottom:1px solid #2e2e2e!important;max-width:100%!important;box-sizing:border-box!important}
header.site-header .brand,header.inf-mobile-header .brand{display:flex!important;align-items:center!important;gap:8px!important;min-width:0!important;color:#fff!important;text-decoration:none!important}
header.site-header .brand img.ghost-logo,header.inf-mobile-header .brand img.ghost-logo,header.site-header .brand img.brand-logo.ghost-logo{display:block!important;width:40px!important;height:33px!important;flex:0 0 40px!important;object-fit:cover!important;border-radius:9px!important;background:#000!important}
header.site-header .brand-name,header.inf-mobile-header .brand-name{white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;min-width:0!important;color:#fff!important}
@media(max-width:899.98px){
 header.site-header>.hd,header.inf-mobile-header>.inf-mobile-bar{display:flex!important;flex-wrap:wrap!important;align-items:center!important;justify-content:space-between!important;gap:0!important;width:100%!important;max-width:100%!important;min-width:0!important;box-sizing:border-box!important;margin:0!important;padding:8px 12px!important;overflow:visible!important}
 /* Desktop duplicates: destinations stay reachable once, via the visible
    bar (language / For Business / menu) and the hamburger panel. */
 header.site-header>.hd>nav.nav,header.site-header>.hd>nav.langs,header.site-header>.hd>details.menu,header.inf-mobile-header>.inf-mobile-bar>nav.nav,header.inf-mobile-header>.inf-mobile-bar>nav.langs,header.inf-mobile-header>.inf-mobile-bar>details.menu{display:none!important}
 header.site-header .brand,header.inf-mobile-header .brand{flex:1 1 auto!important;max-width:calc(100% - 54px)!important;margin:0!important;order:0!important}
 header.site-header .brand-name,header.inf-mobile-header .brand-name{font-size:clamp(13px,4vw,17px)!important}
 header.site-header .inf-mobile-toggle,header.inf-mobile-header .inf-mobile-toggle{display:inline-flex!important;align-items:center!important;justify-content:center!important;flex:0 0 44px!important;width:44px!important;height:44px!important;min-width:44px!important;margin:0 0 0 auto!important;padding:0!important;border:1px solid #454545!important;border-radius:11px!important;background:#111!important;color:#fff!important;cursor:pointer!important;order:1!important;box-sizing:border-box!important}
 html[dir=rtl] header.site-header .inf-mobile-toggle,html[dir=rtl] header.inf-mobile-header .inf-mobile-toggle{margin:0 auto 0 0!important}
 header.site-header .inf-mobile-panel,header.inf-mobile-header .inf-mobile-panel{display:none!important;flex:0 0 100%!important;width:100%!important;max-width:100%!important;box-sizing:border-box!important;order:3!important;margin:8px 0 0!important;padding:10px 12px 14px!important;background:#0d0d0d!important;color:#f5f5f5!important;border:1px solid #3a3a3a!important;border-radius:12px!important;max-height:calc(100dvh - 150px)!important;overflow-x:hidden!important;overflow-y:auto!important;text-align:start!important}
 header.site-header.inf-menu-open .inf-mobile-panel,header.inf-mobile-header.inf-menu-open .inf-mobile-panel{display:block!important}
 header.site-header .inf-mobile-links,header.inf-mobile-header .inf-mobile-links{display:flex!important;flex-direction:column!important;width:100%!important;max-width:100%!important}
 header.site-header .inf-mobile-links a,header.inf-mobile-header .inf-mobile-links a{display:block!important;padding:9px 4px!important;color:#f0f0f0!important;text-decoration:none!important;font-size:16px!important;line-height:1.4!important;white-space:normal!important;overflow-wrap:anywhere!important;border-bottom:1px solid #2e2e2e!important;background:transparent!important;box-sizing:border-box!important}
 header.site-header .inf-mobile-links a.inf-mobile-map,header.inf-mobile-header .inf-mobile-links a.inf-mobile-map{display:flex!important;align-items:center!important;gap:9px!important;color:#fff!important;background:#1a1a1a!important;border:1px solid #454545!important;border-radius:8px!important;padding:9px 10px!important;margin:4px 0!important;font-weight:700!important}
 header.site-header .inf-mobile-lang-label,header.inf-mobile-header .inf-mobile-lang-label{display:block!important;margin:14px 0 8px!important;color:#c9ced6!important;font-size:13px!important;font-weight:600!important}
 header.site-header .inf-mobile-langs,header.inf-mobile-header .inf-mobile-langs{display:flex!important;flex-wrap:wrap!important;gap:8px!important;width:100%!important;max-width:100%!important}
 header.site-header .inf-mobile-langs a,header.site-header .inf-mobile-langs span,header.inf-mobile-header .inf-mobile-langs a,header.inf-mobile-header .inf-mobile-langs span{display:inline-flex!important;align-items:center!important;justify-content:center!important;min-height:40px!important;padding:6px 10px!important;border:1px solid #454545!important;border-radius:8px!important;font-size:14px!important;color:#f5f5f5!important;background:#111!important;text-decoration:none!important;box-sizing:border-box!important}
 header.site-header .inf-mobile-panel a.inf-mobile-cta,header.inf-mobile-header .inf-mobile-panel a.inf-mobile-cta{display:block!important;margin-top:14px!important;padding:12px 14px!important;text-align:center!important;background:#161a1f!important;color:#e8edf2!important;border:1px solid #3a4249!important;border-radius:10px!important;font-weight:700!important;text-decoration:none!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar,header.inf-mobile-header .inf-visible-bar{display:flex!important;order:2!important;flex:0 0 100%!important;width:100%!important;max-width:100%!important;min-width:0!important;gap:6px!important;align-items:center!important;padding:8px 0 2px!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar details,header.inf-mobile-header .inf-visible-bar details{position:relative!important;flex:1 1 0!important;min-width:0!important}
 header.site-header .inf-visible-bar summary,header.inf-mobile-header .inf-visible-bar summary{list-style:none!important;cursor:pointer!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;text-align:center!important;font-weight:700!important;font-size:12.5px!important;line-height:1.25!important;padding:10px 4px!important;border-radius:999px!important;background:#111!important;border:1px solid #454545!important;color:#fff!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar summary::-webkit-details-marker,header.inf-mobile-header .inf-visible-bar summary::-webkit-details-marker{display:none!important}
 header.site-header .inf-visible-bar .vb-panel,header.inf-mobile-header .inf-visible-bar .vb-panel{display:none!important}
 header.site-header .inf-visible-bar details[open] .vb-panel,header.inf-mobile-header .inf-visible-bar details[open] .vb-panel{display:block!important;position:fixed!important;inset-inline:12px!important;top:128px!important;z-index:1001!important;max-height:calc(100dvh - 150px)!important;overflow-y:auto!important;overflow-x:hidden!important;border-radius:16px!important;padding:10px!important;background:#0d0d0d!important;border:1px solid #3a3a3a!important;box-shadow:0 24px 60px rgba(0,0,0,.5)!important;box-sizing:border-box!important}
 header.site-header .inf-visible-bar .vb-panel a,header.inf-mobile-header .inf-visible-bar .vb-panel a{display:block!important;text-decoration:none!important;padding:11px 12px!important;border-radius:12px!important;font-size:15px!important;color:#e8edf2!important;background:transparent!important;white-space:normal!important;overflow-wrap:anywhere!important;box-sizing:border-box!important}
}
@media(min-width:900px){
 header.site-header .inf-mobile-toggle,header.site-header .inf-mobile-panel,header.site-header .inf-visible-bar,header.inf-mobile-header .inf-mobile-toggle,header.inf-mobile-header .inf-mobile-panel,header.inf-mobile-header .inf-visible-bar{display:none!important}
}

'''

def apply_ghost_black_sweep(root):
    """Perez 2026-12-31: black Ghost design (black/silver/white) on ALL pages.
    Design-only: injects one shared <style id="ghost-black"> before </head>,
    idempotent, runs last at deploy so it overrides atlas/mobile/inline styles.
    No content, href, SEO/meta, Analytics or form changes."""
    import os as _os, re as _re
    _style = '<style id="ghost-black">' + GHOST_BLACK_CSS + '</style>'
    for _base, _dirs, _files in _os.walk(root):
        _dirs[:] = [d for d in _dirs if d not in (".git", ".github", "notrack", "node_modules", "ghost")]
        for _name in _files:
            if not _name.endswith(".html") or _name.startswith("google"):
                continue
            _fp = _os.path.join(_base, _name)
            _h = open(_fp, encoding="utf-8", errors="replace").read()
            if "</head>" not in _h:
                continue
            _nh = _re.sub(r'<style id="ghost-black">.*?</style>', "", _h, flags=_re.S)
            _nh = _nh.replace("</head>", _style + "</head>", 1)
            if _nh != _h:
                open(_fp, "w", encoding="utf-8").write(_nh)


def remove_unavailable_outbound_links(root):
    """Unlink hijacked, suspended, parked or for-sale websites; keep each entry."""
    from urllib.parse import urlparse as _up
    _domains = ['lesiroccorestaurant.com', 'theemptyquarter.com', 'astermedicalcentre.com', 'superyachtegypt.com', 'lebanesehouse-restaurant.com', 'alkamilpower.com', 'lebiderya.com', 'almuheettech.com', 'urgupinncavehotel.com']
    _labels = {'en': 'No verified website', 'ar': 'لا يوجد موقع موثّق', 'fr': 'Aucun site web vérifié', 'tr': 'Doğrulanmış web sitesi yok', 'ckb': 'ماڵپەڕی پشتڕاستکراوە نییە'}

    def _replace(m, lang):
        _a = re.search(r'href="([^"]+)"', m.group(1), re.I)
        if not _a:
            return m.group(0)
        _host = (_up(_a.group(1).replace("&amp;", "&")).hostname or "").lower()
        if any(_host == d or _host.endswith("." + d) for d in _domains):
            return _labels.get(lang, _labels["en"])
        return m.group(0)

    for _base, _dirs, _names in os.walk(root):
        _dirs[:] = [d for d in _dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for _name in _names:
            if not _name.endswith(".html") or _name.startswith("google"):
                continue
            _p = os.path.join(_base, _name)
            with open(_p, encoding="utf-8", errors="replace") as _fh:
                _h = _fh.read()
            if not any(d in _h.lower() for d in _domains):
                continue
            _rel = os.path.relpath(_p, root).replace(os.sep, "/")
            _lang = _rel.split("/")[0]
            _new = re.sub(r'<a\b([^>]*)>(.*?)</a>', lambda m: _replace(m, _lang), _h, flags=re.S | re.I)
            if _new != _h:
                with open(_p, "w", encoding="utf-8") as _fh:
                    _fh.write(_new)


if __name__ == "__main__":
    _sync_mea_network_counts()
    mea_main()
    apply_dataset_licenses(ROOT)
    import sys as _proof_sys
    _proof_dir = os.path.join(str(ROOT), ".github", "scripts")
    if _proof_dir not in _proof_sys.path:
        _proof_sys.path.insert(0, _proof_dir)
    from dataset_proof import apply_dataset_proof
    apply_dataset_proof(ROOT)
    from mobile_nav import apply_mobile_nav
    apply_mobile_nav(ROOT, "middleeastagent.com")
    import sys as _seo_sys
    _seo_dir = os.path.join(str(ROOT), ".github", "scripts")
    if _seo_dir not in _seo_sys.path:
        _seo_sys.path.insert(0, _seo_dir)
    from seo_indexing import apply_seo_indexing
    apply_seo_indexing(ROOT, "middleeastagent.com")
    finalize_dataset_metadata(ROOT)
    apply_finedining_expand(ROOT)
    apply_finedining_expand_ar(ROOT)
    apply_finedining_expand_languages(ROOT)
    apply_touristic_analytics(ROOT)
    apply_footer_coverage(ROOT)
    apply_ghost_icons_sweep(ROOT)
    apply_visible_header_bar(ROOT)
    remove_unavailable_outbound_links(ROOT)
    apply_ghost_black_sweep(ROOT)
    # The news-feed partial is published under /assets/. Its links are written relative
    # (news/...), so if the partial itself is crawled they resolve to /assets/news/...
    # which does not exist. Store them root-absolute; the homepage builder above
    # converts /news/ back to news/ before adding the language prefix.
    for _np in ("assets/news-feed-section.html", "assets/news-feed-section-ar.html"):
        _npp = os.path.join(ROOT, _np)
        if os.path.isfile(_npp):
            _s = open(_npp, encoding="utf-8").read()
            _s2 = _s.replace('href="news/', 'href="/news/').replace('href="../news/', 'href="/news/')
            if _s2 != _s:
                open(_npp, "w", encoding="utf-8").write(_s2)
