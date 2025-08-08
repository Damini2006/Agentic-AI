import streamlit as st

st.set_page_config(page_title="K-Pop Showcase", layout="wide")

st.markdown(
    """
    <style>
    .big-title {
        font-size: 48px;
        font-weight: bold;
        text-align: center;
        color: #FF69B4;
    }
    .sub {
        text-align: center;
        font-size: 20px;
        margin-bottom: 40px;
        color: #888;
    }
    .member-card {
        background-color: #fef1f6;
        padding: 20px;
        border-radius: 20px;
        box-shadow: 0px 5px 15px rgba(0,0,0,0.1);
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown("<div class='big-title'>💖 TXT (Tomorrow X Together)</div>", unsafe_allow_html=True)
st.markdown("<div class='sub'>Explore the members, their details, and cute fandom merch!</div>", unsafe_allow_html=True)

# Member Info
members = [
    {"name": "Yeonjun", "role": "Rapper, Dancer", "dob": "September 13, 1999"},
    {"name": "Soobin", "role": "Leader, Vocalist", "dob": "December 5, 2000"},
    {"name": "Beomgyu", "role": "Vocalist, Visual", "dob": "March 13, 2001"},
    {"name": "Taehyun", "role": "Vocalist", "dob": "February 5, 2002"},
    {"name": "Huening Kai", "role": "Vocalist, Maknae", "dob": "August 14, 2002"}
]

st.subheader("👑 Members")
cols = st.columns(5)
for col, member in zip(cols, members):
    with col:
        st.markdown(f"""
        <div class="member-card">
            <h3>{member['name']}</h3>
            <p><strong>Position:</strong> {member['role']}</p>
            <p><strong>DOB:</strong> {member['dob']}</p>
        </div>
        """, unsafe_allow_html=True)

# Merch Section
st.subheader("🛍️ Official Merch (Mock Showcase)")

merch = [
    {"item": "TXT Lightstick", "price": "₹4,499", "desc": "Official glowing lightstick."},
    {"item": "MOA Hoodie", "price": "₹2,199", "desc": "Warm pastel hoodie for MOAs."},
    {"item": "Photocard Set", "price": "₹899", "desc": "10-pack TXT member photocards."},
    {"item": "Mini Poster Set", "price": "₹499", "desc": "Decorate your room with TXT posters!"}
]

for m in merch:
    st.markdown(f"""
    <div class="member-card" style='margin: 15px;'>
        <h4>{m['item']}</h4>
        <p>{m['desc']}</p>
        <p><strong>Price:</strong> {m['price']}</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("💡 *This is a fan-made mockup for educational purposes.*", unsafe_allow_html=True)
