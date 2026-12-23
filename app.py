from pathlib import Path
import streamlit as st

QR_PATH = Path(__file__).with_name("qr.jpeg")

MESSAGE = (
    "Hey, I just really need to get this off my chest. My feelings for you completely "
    "changed. I like you more than friends, I want to be with you. You always make my "
    "day abit better when you are in it. honestly you're the person I look forward to "
    "talking to most, I've been meaning to tell you that for a while, but I've been "
    "holding back because I don't want to ruin our friendship. It means a lot to me. "
    "And finally the video was about you"
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,600;1,700&display=swap');
.stApp {background: linear-gradient(135deg, #fddde2, #ffecd4 30%, #f9e6e2 65%, #f1dde8);}
header[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 560px; padding-top: 4rem;}
.st-key-card {background: rgba(255,255,255,.75); border-radius: 28px; padding: 2.5rem;
              box-shadow: 0 20px 50px rgba(150,60,120,.12);}
.st-key-card p {font-family: 'Inter', sans-serif; color: #46423f; line-height: 1.75;}
.line {width: 48px; height: 3px; background: linear-gradient(90deg, #f4728c, #c084fc);}
.center {text-align: center;}
.center .line {margin: 0 auto;}
.st-key-card .kicker {color: #cf3a66; letter-spacing: .25em; font-size: .75rem; margin-top: 1.5rem;}
.title {font: 600 2.6rem 'Playfair Display', serif; color: #1c1917; margin: .5rem 0 1rem;}
.title em {font-weight: 700; color: #9f1239;}
.st-key-card button {border-radius: 16px; padding: .8rem 2rem; background: white;
                     border: 1px solid #eee; color: #46423f;}
.st-key-card button[kind="primary"] {background: linear-gradient(135deg, #be185d, #86198f);
                                     border: none; color: white;}
.st-key-card button p {color: inherit;}
.st-key-qr {background: white; border-radius: 24px; padding: 1.2rem; max-width: 330px;
            margin: 0 auto; box-shadow: 0 12px 35px rgba(150,60,120,.12);}
</style>
"""


def go_to(page):
    st.session_state.page = page


def html(content):
    st.markdown(content, unsafe_allow_html=True)


def message_page():
    html('<div class="line"></div>'
         '<p class="kicker">A QUIET NOTE FOR YOU</p>'
         '<div class="title">For You, <em>ARVA</em></div>')
    st.write(MESSAGE)
    st.button("Next →", type="primary", width="stretch",
              on_click=go_to, args=("qr",))


def qr_page():
    html('<div class="center"><div class="line"></div>'
         '<div class="title">Scan This</div>'
         '<p>I made something for you—scan the code below when you’re ready.</p></div>')
    with st.container(key="qr"):
        st.image(str(QR_PATH), width="stretch")
    _, middle, _ = st.columns([1, 3, 1])
    middle.button("← Back to Message", width="stretch",
                  on_click=go_to, args=("message",))


st.set_page_config(page_title="For You", page_icon="💌")
st.session_state.setdefault("page", "message")
html(CSS)

with st.container(key="card"):
    qr_page() if st.session_state.page == "qr" else message_page()
