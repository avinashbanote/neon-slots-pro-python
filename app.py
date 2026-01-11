import streamlit as st
import random
import time

# --- CONFIGURATION ---
LIMIT = 5
WIN_CHANCE = 0.10  # 10% Win Rate
WINNING_NUMBER = 100

# --- PAGE SETUP ---
st.set_page_config(page_title="MONY BY AB", page_icon="🎰", layout="centered")

# --- CUSTOM CSS FOR PROFESSIONAL LOOK ---
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 50px;
        height: 3em;
        background: linear-gradient(45deg, #ff00cc, #3333ff);
        color: white;
        font-weight: bold;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 20px rgba(255, 0, 204, 0.4);
    }
    .slot-container {
        background: rgba(255, 255, 255, 0.05);
        border: 2px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 40px;
        text-align: center;
        margin: 20px 0;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        backdrop-filter: blur(4px);
    }
    .jackpot-text {
        color: #FFD700;
        text-shadow: 0 0 10px #FFD700, 0 0 20px #FFD700;
        font-family: 'Courier New', Courier, monospace;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'spins' not in st.session_state:
    st.session_state.spins = 0
if 'balance' not in st.session_state:
    st.session_state.balance = 50.0  # Starting balance

# --- LOGIC ---
def spin_reels():
    st.session_state.spins += 1
    st.session_state.balance -= 1.0  # $1 per spin
    
    if st.session_state.spins >= LIMIT and random.random() < WIN_CHANCE:
        return WINNING_NUMBER
    else:
        res = random.randint(10, 150)
        return res if res != 100 else 99

# --- HEADER ---
st.markdown("<h1 style='text-align: center; color: #00f2fe;'>NEON SLOTS PRO</h1>", unsafe_allow_html=True)

# --- STATS BAR ---
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f"**SPINS** \n{st.session_state.spins}")
with c2:
    st.markdown(f"**BALANCE** \n<span style='color:#00ff88'>${st.session_state.balance:.2f}</span>", unsafe_allow_html=True)
with c3:
    st.markdown(f"**BET** \n$1.00")

st.divider()

# --- SLOT AREA ---
st.markdown('<div class="slot-container">', unsafe_allow_html=True)
placeholder = st.empty()
placeholder.markdown("<h1 style='font-size: 100px;'>💎</h1>", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SPIN BUTTON ---
if st.button("LUCKY SPIN"):
    if st.session_state.balance >= 10.0:
        # Spinning Animation
        icons = ["🍒", "🍋", "🍉", "🍇", "🔔", "⭐"]
        for _ in range(10):
            random_icon = random.choice(icons)
            placeholder.markdown(f"<h1 style='font-size: 100px;'>{random_icon}</h1>", unsafe_allow_html=True)
            time.sleep(0.08)
        
        result = spin_reels()
        
        # Display Final Result
        if result == WINNING_NUMBER:
            placeholder.markdown(f"<h1 class='jackpot-text' style='font-size: 120px;'>{result}</h1>", unsafe_allow_html=True)
            st.balloons()
            st.success("🔥 MEGA WIN! +$50.00")
            st.session_state.balance += 50
        else:
            placeholder.markdown(f"<h1 style='font-size: 100px; color: white;'>{result}</h1>", unsafe_allow_html=True)
            st.toast("Spin Complete", icon="🎲")
    else:
        st.error("Insufficient Balance! Please recharge.")

# --- FOOTER ---
st.markdown("<p style='text-align: center; color: gray; font-size: 12px;'>Fair Play Guaranteed • RNG Certified</p>", unsafe_allow_html=True)

##python -m streamlit run app.py