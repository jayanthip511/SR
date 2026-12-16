import json
import requests
import streamlit as st

st.set_page_config(page_title="SAR AI Agent Studio", page_icon="🤖", layout="wide")

@st.cache_data
def load_content():
    with open("content.json", encoding="utf-8") as f:
        return json.load(f)

data = load_content()
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Noto+Sans+Telugu:wght@400;500;600;700&display=swap');
html,body,[class*="css"]{font-family:Inter,'Noto Sans Telugu',sans-serif}
.stApp{background:linear-gradient(180deg,#F1F8FF,#fff 55%,#F2F8FF)}
.block-container{max-width:1200px;padding-top:1.4rem}
.hero{padding:3.3rem;border-radius:28px;color:white;background:radial-gradient(circle at 85% 12%,#55c9e866,transparent 28%),linear-gradient(120deg,#08284A,#1769D2 70%,#39A9DF);box-shadow:0 18px 48px #104d8e22}
.hero h1{font-size:clamp(2.3rem,5vw,4rem);font-weight:800;color:white;line-height:1.1;margin:.8rem 0}
.hero p{font-size:1.1rem;color:#e8f5ff;line-height:1.7}
.pill{display:inline-block;background:#ffffff22;border:1px solid #ffffff55;border-radius:30px;padding:8px 13px;margin:5px}
.heading{font-size:2rem;font-weight:800;color:#0b2d52;margin:2.5rem 0 .4rem}
.sub{color:#59738b;line-height:1.7;margin-bottom:1rem}
.svc{background:white;border:1px solid #deebf7;border-radius:18px;padding:20px;min-height:185px;box-shadow:0 8px 25px #164a7c0d;margin-bottom:12px}
.price{font-size:1.55rem;font-weight:800;color:#1769d2;margin:10px 0}
.strip{display:flex;gap:18px;overflow-x:auto;padding:8px 3px 22px;scroll-snap-type:x mandatory}
.bcard{flex:0 0 290px;scroll-snap-align:start;background:white;border:1px solid #deebf7;border-radius:18px;overflow:hidden;box-shadow:0 8px 25px #164a7c12}
.bcard img{width:100%;height:175px;object-fit:cover;display:block}
.binner{padding:16px}.binner h4{margin:0;color:#0b2d52}.binner p{color:#60788e;line-height:1.55;font-size:.9rem}
.info{background:linear-gradient(120deg,#eaf6ff,#f8fcff);border:1px solid #d7eafb;border-radius:16px;padding:18px;min-height:90px}
.footer{background:#08284a;color:#eaf5ff;padding:22px;border-radius:18px;text-align:center;margin-top:30px}
div[data-testid="stForm"]{background:white;padding:20px;border:1px solid #deebf7;border-radius:18px}
.stFormSubmitButton>button{background:linear-gradient(90deg,#1769d2,#2499d5);color:white;border:0;border-radius:11px;font-weight:700}
</style>
""", unsafe_allow_html=True)

brand = data["brand"]
st.markdown(f"""<section class="hero"><span class="pill">✦ AI AUTOMATION • BUSINESS GROWTH</span>
<h1>{brand['name']}</h1><p><b>{brand['tagline_en']}</b><br>{brand['tagline_te']}</p>
<span class="pill">🤖 AI Voice & Enquiry Agents</span><span class="pill">⚡ Smart Follow-ups</span><span class="pill">📈 Business Automation</span></section>""", unsafe_allow_html=True)

st.markdown('<div class="heading">Our AI Solutions | మా AI సొల్యూషన్స్</div><div class="sub">Practical AI agents to save time, respond faster and support your team.<br>మీ సమయాన్ని ఆదా చేసి, వేగంగా స్పందించేందుకు సహాయపడే AI సొల్యూషన్స్.</div>', unsafe_allow_html=True)
cols = st.columns(3, gap="large")
for i, service in enumerate(data["services"]):
    with cols[i % 3]:
        st.markdown(f'<div class="svc"><b style="color:#0b2d52">{service["en"]}</b><br><b style="color:#1769d2">{service["te"]}</b><div class="price">{service["price"]}</div><span style="color:#60788e">{service["desc"]}</span></div>', unsafe_allow_html=True)

st.markdown('<div class="heading">Business Examples | బిజినెస్ ఉదాహరణలు</div><div class="sub">Scroll horizontally to explore five business types.<br>ఐదు బిజినెస్‌లను చూడటానికి కార్డులను పక్కకు స్క్రోల్ చేయండి.</div>', unsafe_allow_html=True)
cards = '<div class="strip">'
for business in data["businesses"]:
    cards += f'<article class="bcard"><img src="{business["image"]}" alt="{business["en"]}"><div class="binner"><h4>{business["en"]}</h4><b style="color:#1769d2">{business["te"]}</b><p>{business["desc"]}</p></div></article>'
cards += '</div>'
st.markdown(cards, unsafe_allow_html=True)

st.markdown('<div class="heading">Why SAR? | ఎందుకు SAR?</div>', unsafe_allow_html=True)
for col, title, desc in zip(st.columns(3), ["⚡ Faster Responses","🧩 Connected Workflows","📊 Organised Leads"], ["కస్టమర్లకు వేగంగా సమాధానాలు","పునరావృత పనులను ఆటోమేట్ చేయండి","లీడ్స్‌ను క్రమంగా నిర్వహించండి"]):
    with col:
        st.markdown(f'<div class="info"><b>{title}</b><br>{desc}</div>', unsafe_allow_html=True)

st.markdown('<div class="heading">Contact Us | సంప్రదించండి</div><div class="sub">Tell us about your business and we will get back to you.<br>మీ బిజినెస్ వివరాలు పంపండి. మా టీమ్ మిమ్మల్ని సంప్రదిస్తుంది.</div>', unsafe_allow_html=True)
with st.form("enquiry"):
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Name | పేరు *")
        phone = st.text_input("Mobile | మొబైల్ నంబర్ *")
    with c2:
        business_type = st.selectbox("Business Type | బిజినెస్ రకం", ["Select","Clinic / Healthcare","Real Estate","Education / Coaching","Salon / Wellness","Retail / E-commerce","Other"])
        interest = st.selectbox("Interested In | కావలసిన సర్వీస్", [x["en"] for x in data["services"]])
    message = st.text_area("Your Requirement | మీ అవసరం")
    submitted = st.form_submit_button("Send Enquiry | వివరాలు పంపండి", use_container_width=True)

if submitted:
    if not name.strip() or not phone.strip():
        st.error("Please enter name and mobile number. | పేరు, మొబైల్ నంబర్ ఇవ్వండి.")
    else:
        webhook = st.secrets.get("WEBHOOK_URL", "").strip()
        if not webhook:
            st.warning("Form is ready, but no webhook is connected. Add WEBHOOK_URL in Streamlit Secrets to receive enquiries.")
        else:
            try:
                response = requests.post(webhook, json={"name":name,"phone":phone,"business_type":business_type,"interest":interest,"message":message,"source":"SAR AI Agent Studio"}, timeout=15)
                response.raise_for_status()
                st.success("Enquiry sent successfully! | మీ enquiry విజయవంతంగా పంపబడింది.")
            except requests.RequestException as error:
                st.error(f"Could not send enquiry. Please try again. Details: {error}")

st.markdown('<div class="footer"><b>SAR AI Agent Studio</b><br>Smart AI Agents. Natural Business Growth.<br>స్మార్ట్ AI ఏజెంట్స్‌తో మీ బిజినెస్‌కు కొత్త వేగం.</div>', unsafe_allow_html=True)
