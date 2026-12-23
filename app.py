import base64
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# Page Configuration
st.set_page_config(
    page_title="Happy Birthday Surprise 🎂",
    page_icon="🎉",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS with Shaded Maroon Background Wallpaper
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Alex+Brush&family=Great+Vibes&family=Poppins:wght@300;400;600;700&display=swap');

    /* Hide Streamlit Default Header/Footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Shaded Maroon Gradient Background */
    .stApp {
        background:
            radial-gradient(circle at 18% 22%, rgba(165, 38, 62, 0.55) 0%, rgba(165, 38, 62, 0) 45%),
            radial-gradient(circle at 85% 28%, rgba(120, 18, 36, 0.65) 0%, rgba(120, 18, 36, 0) 50%),
            linear-gradient(145deg, #2b070e 0%, #5c111e 48%, #22050b 100%);
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        font-family: 'Poppins', sans-serif;
    }

    /* Top-Right Creator Badge Box */
    .creator-badge {
        position: fixed;
        top: 18px;
        right: 24px;
        z-index: 9999;
        background: linear-gradient(135deg, rgba(16, 37, 66, 0.92), rgba(39, 73, 109, 0.92));
        color: #f7ebd2;
        border: 1.5px solid #d4af37;
        border-radius: 999px;
        padding: 8px 18px;
        font-family: 'Poppins', sans-serif;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.4px;
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.45), inset 0 0 12px rgba(212, 175, 55, 0.2);
        backdrop-filter: blur(8px);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }

    .creator-badge:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 26px rgba(212, 175, 55, 0.35);
    }

    .creator-badge span {
        color: #f6ca7d;
    }

    /* Step Badge Styling */
    .step-badge {
        display: inline-block;
        background: #102542;
        color: #f6ca7d;
        padding: 6px 20px;
        border-radius: 50px;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 2px;
        margin-bottom: 14px;
        border: 1px solid #d4af37;
        box-shadow: 0 4px 12px rgba(16, 37, 66, 0.35);
    }

    /* Main Card - Warm Champagne Gold Contrast */
    .glass-card {
        background: linear-gradient(145deg, rgba(255, 248, 235, 0.95), rgba(245, 230, 200, 0.95));
        border: 2.5px solid #d4af37;
        border-radius: 28px;
        padding: 38px 28px;
        text-align: center;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45), inset 0 0 25px rgba(212, 175, 55, 0.18);
        animation: fadeIn 0.7s ease-in-out;
        margin-bottom: 15px;
    }

    /* Full-Image Showcase Frame (Step 3) */
    .image-showcase {
        width: 100%;
        border-radius: 24px;
        overflow: hidden;
        border: 2.5px solid #d4af37;
        box-shadow: 0 18px 42px rgba(0, 0, 0, 0.55);
        animation: fadeIn 0.7s ease-in-out;
        margin-bottom: 18px;
    }

    .image-showcase img {
        display: block;
        width: 100%;
        height: auto;
    }

    /* Special Thanks Card - Matching Champagne Gold Inner Background */
    .shaded-thanks-card {
        background: linear-gradient(145deg, rgba(255, 248, 235, 0.95), rgba(245, 230, 200, 0.95));
        border: 2.5px solid #d4af37;
        border-radius: 28px;
        padding: 38px 28px;
        text-align: center;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45), inset 0 0 25px rgba(212, 175, 55, 0.18);
        animation: fadeIn 0.7s ease-in-out;
        margin-bottom: 15px;
    }

    .shaded-heading {
        font-family: 'Great Vibes', cursive;
        font-size: 3.4rem;
        color: #102542 !important;
        font-weight: 700;
        margin: 0 0 16px 0;
        line-height: 1.2;
        text-shadow: 1px 1px 2px rgba(212, 175, 55, 0.35);
    }

    .shaded-body-text {
        color: #1f3652;
        font-size: 1.05rem;
        font-weight: 500;
        line-height: 1.75;
        margin-bottom: 12px;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(15px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .script-heading {
        font-family: 'Great Vibes', cursive;
        font-size: 3.6rem;
        color: #102542 !important;
        font-weight: 700;
        margin: 0px 0 5px 0;
        line-height: 1.2;
        text-shadow: 1px 1px 2px rgba(212, 175, 55, 0.35);
    }

    .name-heading {
        font-family: 'Alex Brush', 'Great Vibes', cursive;
        font-size: 3.5rem;
        color: #102542 !important;
        font-weight: 400;
        letter-spacing: 1.5px;
        margin: -6px 0 2px 0;
        line-height: 1.15;
        text-shadow: 1px 1px 3px rgba(212, 175, 55, 0.45);
    }

    .sub-heading {
        font-family: 'Great Vibes', cursive;
        font-size: 2.3rem;
        color: #8a5a00 !important;
        font-weight: 600;
        margin-bottom: 15px;
    }

    .body-text {
        color: #1f3652;
        font-size: 1.05rem;
        font-weight: 500;
        line-height: 1.7;
        margin-bottom: 10px;
    }

    /* Vintage Antique Card (Final Step) */
    .antique-card {
        background: linear-gradient(145deg, #f7ebd2, #e5cfa3);
        border: 4px double #102542;
        border-radius: 18px;
        padding: 35px 25px;
        color: #102542;
        box-shadow: inset 0 0 30px rgba(138, 90, 0, 0.2), 0 15px 30px rgba(0,0,0,0.45);
        text-align: center;
        position: relative;
    }

    /* Custom Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, #1b365d 0%, #27496d 100%);
        color: #fff8e7 !important;
        border: 1.5px solid #d4af37;
        border-radius: 50px;
        padding: 12px 28px;
        font-weight: 600;
        font-size: 1rem;
        box-shadow: 0 6px 15px rgba(0, 0, 0, 0.35);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 22px rgba(212, 175, 55, 0.45);
        border-color: #fff8eb;
    }
    </style>

    <div class="creator-badge">✨ Created By <span>Elahi Shahid</span></div>
    """,
    unsafe_allow_html=True,
)

Name = "Areeba"
TOTAL_STEPS = 5
IMAGE_PATH = Path(__file__).parent / "image.png"

# Initialize Session State
if "step" not in st.session_state:
    st.session_state.step = 1
if "candle_blown" not in st.session_state:
    st.session_state.candle_blown = False

# Top Progress Indicator (Out of 5 steps)
st.progress(st.session_state.step / TOTAL_STEPS)

# ==========================================
# STEP 1: WELCOME SCREEN
# ==========================================
if st.session_state.step == 1:
    st.markdown(
        f"""
        <div class="glass-card">
            <span class="step-badge">WELCOME 🎉</span>
            <div class="script-heading">Happy Birthday to You 🎂</div>
            <div class="name-heading">{Name} 💖</div>
            <div class="sub-heading">On Ur 17th Birthday ✨</div>
            <p class="body-text">
                Today isn't just an ordinary day—the world became a little brighter on this exact date.<br>
                I made a small digital surprise just to put a smile on your face. 😊
            </p>
            <p style="color: #8a5a00; font-weight: 600; font-size: 0.92rem;">Are you ready to unlock your birthday surprise? 🔑</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Start Your Surprise 🚀", use_container_width=True):
            st.session_state.step = 2
            st.rerun()

# ==========================================
# STEP 2: REAL FLYING HEARTS CATCHING GAME
# ==========================================
elif st.session_state.step == 2:
    st.markdown(
        """
        <div class="glass-card" style="padding: 25px 20px; margin-bottom: 10px;">
            <span class="step-badge">🎮 MINI GAME 💖</span>
            <div class="script-heading" style="font-size: 2.8rem;">Catch 5 Flying Hearts 💕</div>
            <p class="body-text" style="margin-bottom: 0;">
                Click on all <b>5 flying hearts</b> moving inside the box below to unlock your birthday wish! ✨
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    flying_game_html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&display=swap');
        body {
            margin: 0;
            padding: 0;
            overflow: hidden;
            font-family: 'Poppins', sans-serif;
            background: transparent;
        }
        #game-arena {
            position: relative;
            width: 100%;
            height: 330px;
            background: linear-gradient(145deg, rgba(255, 248, 235, 0.85), rgba(245, 230, 200, 0.85));
            border: 2px solid #d4af37;
            border-radius: 24px;
            box-shadow: inset 0 0 25px rgba(16, 37, 66, 0.5);
            overflow: hidden;
            user-select: none;
        }
        #score-board {
            position: absolute;
            top: 15px;
            left: 50%;
            transform: translateX(-50%);
            background: #102542;
            color: #f6ca7d;
            padding: 6px 22px;
            border-radius: 30px;
            font-size: 16px;
            font-weight: 700;
            border: 1.5px solid #d4af37;
            z-index: 10;
            box-shadow: 0 4px 12px rgba(0,0,0,0.35);
        }
        .flying-heart {
            position: absolute;
            font-size: 46px;
            cursor: pointer;
            transition: transform 0.1s ease;
            filter: drop-shadow(0 0 10px rgba(255, 105, 180, 0.85));
            z-index: 5;
        }
        .flying-heart:hover {
            transform: scale(1.25);
        }
        .pop-effect {
            position: absolute;
            color: #8a5a00;
            font-weight: bold;
            font-size: 18px;
            pointer-events: none;
            animation: floatFade 0.8s forwards;
        }
        @keyframes floatFade {
            0% { opacity: 1; transform: translateY(0) scale(1); }
            100% { opacity: 0; transform: translateY(-40px) scale(1.4); }
        }
        #win-banner {
            display: none;
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            text-align: center;
            color: #102542;
            width: 85%;
        }
        #win-banner h2 {
            color: #8a5a00;
            margin-bottom: 8px;
            font-size: 26px;
        }
        #win-banner p {
            font-size: 15px;
            color: #1f3652;
        }
    </style>
    </head>
    <body>
        <div id="game-arena">
            <div id="score-board">Caught: <span id="count">0</span> / 5 💖</div>
            <div id="win-banner">
                <h2>🎉 Amazing! You Caught All 5 Hearts! 💕</h2>
                <p>Click the <b>"Next Step ✨"</b> button below to continue!</p>
            </div>
        </div>

        <script>
            const arena = document.getElementById('game-arena');
            const countSpan = document.getElementById('count');
            const winBanner = document.getElementById('win-banner');
            let caught = 0;
            const totalHearts = 5;
            const heartIcons = ['❤️', '💖', '💕', '💗', '💓'];
            const hearts = [];

            for (let i = 0; i < totalHearts; i++) {
                const el = document.createElement('div');
                el.className = 'flying-heart';
                el.innerText = heartIcons[i % heartIcons.length];
                arena.appendChild(el);

                const obj = {
                    el: el,
                    x: Math.random() * (arena.clientWidth - 70) + 15,
                    y: Math.random() * (arena.clientHeight - 90) + 50,
                    vx: (Math.random() * 2.5 + 1.5) * (Math.random() < 0.5 ? 1 : -1),
                    vy: (Math.random() * 2.5 + 1.5) * (Math.random() < 0.5 ? 1 : -1),
                    active: true
                };

                el.addEventListener('click', function(e) {
                    if (!obj.active) return;
                    obj.active = false;
                    el.style.display = 'none';
                    caught++;
                    countSpan.innerText = caught;

                    const pop = document.createElement('div');
                    pop.className = 'pop-effect';
                    pop.innerText = 'Caught! ✨';
                    pop.style.left = obj.x + 'px';
                    pop.style.top = obj.y + 'px';
                    arena.appendChild(pop);
                    setTimeout(() => pop.remove(), 800);

                    if (caught === totalHearts) {
                        winBanner.style.display = 'block';
                    }
                });

                hearts.push(obj);
            }

            function animate() {
                const width = arena.clientWidth;
                const height = arena.clientHeight;

                hearts.forEach(h => {
                    if (!h.active) return;
                    h.x += h.vx;
                    h.y += h.vy;

                    if (h.x <= 10 || h.x >= width - 55) h.vx *= -1;
                    if (h.y <= 45 || h.y >= height - 55) h.vy *= -1;

                    h.el.style.left = h.x + 'px';
                    h.el.style.top = h.y + 'px';
                });

                requestAnimationFrame(animate);
            }
            animate();
        </script>
    </body>
    </html>
    """

    components.html(flying_game_html, height=345)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Next Step ✨", use_container_width=True):
            st.session_state.step = 3
            st.rerun()

# ==========================================
# STEP 3: BIRTHDAY ILLUSTRATION PAGE (IMAGE ONLY)
# ==========================================
elif st.session_state.step == 3:
    if IMAGE_PATH.exists():
        img_b64 = base64.b64encode(IMAGE_PATH.read_bytes()).decode("utf-8")
        st.markdown(
            f"""
            <div class="image-showcase">
                <img src="data:image/png;base64,{img_b64}" alt="Happy 17th Birthday My Love" />
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.warning("Image file `image.png` app ke folder mein nahi mili.")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Next Step: Special Thanks 💌", use_container_width=True):
            st.session_state.step = 4
            st.rerun()

# ==========================================
# STEP 4: SPECIAL THANKS
# ==========================================
elif st.session_state.step == 4:
    st.markdown(
        """
        <div class="shaded-thanks-card">
            <span class="step-badge">💌 SPECIAL THANKS 🌸</span>
            <div class="shaded-heading">Special Thanks ✨</div>
            <p class="shaded-body-text">
                Happy birthday to the girl who makes my whole world feel softer and brighter. ✨
            </p>
            <p class="shaded-body-text">
                Every laugh we share, every late talk, and every quiet moment with you is my favorite memory. 🥰
            </p>
            <p class="shaded-body-text">
                I’m so proud of the girl you are and endlessly grateful to walk beside you. ✨
            </p>
            <p class="shaded-body-text">
                May this year give you back all the love, warmth, and patience you give everyone else. 🌷
            </p>
            <p class="shaded-body-text" style="margin-bottom: 0;">
                Today is all about you—and I can’t wait to keep loving you. 💖
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Read Final Keepsake Card 📜", use_container_width=True):
            st.session_state.step = 5
            st.rerun()

# ==========================================
# STEP 5: ANTIQUE KEEPSAKE CARD & PRAYER
# ==========================================
elif st.session_state.step == 5:
    st.markdown(
        """
        <div class="antique-card">
            <p style="letter-spacing: 3px; font-size: 0.85rem; font-weight: 700; color: #102542;">📜 KEEPSAKE BIRTHDAY CARD 💌</p>
            <h1 style="font-family: 'Great Vibes', cursive; font-size: 3.5rem; color: #102542; margin: 5px 0;">Happy 17th Birthday </h1>
            <p style="font-size: 0.95rem; font-weight: 600; color: #1f3652; letter-spacing: 1px; margin: 0 0 4px 0;">From 29/12/2009 -To-  29/12/2026</p>
            <p style="font-size: 0.95rem; font-weight: 500; color: #1f3652; margin: 0 0 12px 0;">A Beautiful Journey of Life ✨</p>
            <p style="font-style: italic; color: #8a5a00; font-weight: 600; margin-bottom: 20px;">~ With love, just for you ~ 💕</p>
            <hr style="border: 0; height: 1.5px; background: #d4af37; margin: 20px auto; width: 70%;">
            <p style="font-size: 1.05rem; line-height: 1.8; max-width: 550px; margin: 0 auto;">
                "May Allah bless your life with endless happiness, good health, peace, and success. 
                May every dream in your heart come true, and may your days always be filled with love and beautiful moments. 
                You are a precious blessing, and I pray that this new chapter brings you countless reasons to smile."
            </p>
            <hr style="border: 0; height: 1.5px; background: #d4af37; margin: 25px auto; width: 40%;">
            <p style="font-weight: 700; color: #102542;">🤲 Ameen · Stay Happy Always ✨</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Replay Surprise", use_container_width=True):
            st.session_state.step = 1
            st.session_state.candle_blown = False
            st.rerun()
