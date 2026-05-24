
import streamlit as st
import google.generativeai as genai
import os
import time
from datetime import datetime

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Financial AI Assistant",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown(
    """
    <style>

    .main {
        background-color: #0f172a;
        color: white;
    }

    .title-text {
        font-size: 42px;
        font-weight: 700;
        color: white;
    }

    .subtitle-text {
        color: #cbd5e1;
        font-size: 18px;
    }

    .finance-card {
        background-color: #111827;
        padding: 18px;
        border-radius: 14px;
        border: 1px solid #374151;
        margin-bottom: 12px;
    }

    .stChatMessage {
        border-radius: 12px;
        padding: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ==================================================
# GEMINI CONFIG
# ==================================================

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-2.0-flash",
    generation_config={
        "temperature": 0.7,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 1024,
    }
)

# ==================================================
# SESSION MEMORY
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.title("Financial AI Assistant")

    st.write(
        """
        Chatbot AI edukasi keuangan pribadi untuk:
        
        - Budgeting
        - Investasi dasar
        - Dana darurat
        - Financial planning
        - Pengelolaan hutang
        """
    )

    st.divider()

    response_style = st.selectbox(
        "Response Style",
        [
            "Professional",
            "Simple Explanation",
            "Friendly"
        ]
    )

    st.divider()

    st.subheader("Contoh Pertanyaan")

    st.markdown("- Cara mengatur gaji bulanan")
    st.markdown("- Apa investasi terbaik untuk pemula?")
    st.markdown("- Cara membuat dana darurat")
    st.markdown("- Strategi budgeting mahasiswa")

    st.divider()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ==================================================
# HEADER
# ==================================================

st.markdown(
    """
    <div class='title-text'>
        Financial AI Assistant
    </div>

    <div class='subtitle-text'>
        AI chatbot edukasi dan konsultasi dasar keuangan pribadi
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

# ==================================================
# FEATURE CARD
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class='finance-card'>
        <h4>Budget Planning</h4>
        <p>Membantu mengatur pemasukan dan pengeluaran.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class='finance-card'>
        <h4>Investment Basics</h4>
        <p>Edukasi investasi sederhana untuk pemula.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class='finance-card'>
        <h4>Debt Management</h4>
        <p>Strategi mengelola hutang dan cash flow.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# ==================================================
# CHAT HISTORY
# ==================================================

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==================================================
# SYSTEM PROMPT
# ==================================================

system_prompt = f"""
Kamu adalah AI Financial Assistant profesional.

Tugas kamu:
- Memberikan edukasi keuangan pribadi
- Menjawab dengan jelas dan sistematis
- Tidak memberikan saran investasi berisiko tinggi
- Fokus pada edukasi dan financial planning

Style jawaban:
{response_style}

Jika pengguna bertanya tentang investasi berisiko tinggi,
berikan disclaimer bahwa keputusan investasi tetap
menjadi tanggung jawab pengguna.
"""

# ==================================================
# USER INPUT
# ==================================================

user_input = st.chat_input(
    "Tanyakan sesuatu tentang keuangan..."
)

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        loading = st.empty()

        loading.markdown("Sedang memproses jawaban...")

        try:

            history = ""

            for msg in st.session_state.messages:
                history += f"{msg['role']}: {msg['content']}\n"

            final_prompt = f"""
            {system_prompt}

            Riwayat Percakapan:
            {history}

            User:
            {user_input}
            """

            response = model.generate_content(final_prompt)

            bot_reply = response.text

            loading.empty()

            typed_text = ""
            typing_area = st.empty()

            for char in bot_reply:
                typed_text += char
                typing_area.markdown(typed_text)
                time.sleep(0.002)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": bot_reply
                }
            )

        except Exception as e:
            st.error(f"Terjadi error: {e}")

# ==================================================
# FOOTER
# ==================================================

st.divider()

year = datetime.now().year

st.caption(
    f"Financial AI Assistant © {year}"
)
