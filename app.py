import streamlit as st
from datetime import datetime
import uuid

st.set_page_config(page_title="Simple Social", layout="wide")

# ---------------- SESSION STATE ----------------
if "user" not in st.session_state:
    st.session_state.user = None

if "users" not in st.session_state:
    st.session_state.users = {}  # email -> password

if "posts" not in st.session_state:
    st.session_state.posts = [
        {
            "id": str(uuid.uuid4()),
            "email": "jogisanjay36@gmail.com",
            "caption": "Hello there from the Developer😄 This feed may be temporary, but you're officially our favorite visitor ✨",
            "url": "assets/Sanjay.jpeg",
            "file_type": "image",
            "created_at": datetime.now().strftime("%d-%m-%Y"),
        },
        {
            "id": str(uuid.uuid4()),
            "email": "memes@social.com",
            "caption": "Me after salary credit",
            "url": "assets/meme.jpeg",
            "file_type": "image",
            "created_at": "11-02-2026",
        },
        {
            "id": str(uuid.uuid4()),
            "email": "natasha@social.com",
            "caption": "Transformation after i started following a balanced diet ✨ Must checkout: https://krishnajogi.netlify.app/",
            "url": "assets/after.png",
            "file_type": "image",
            "created_at": "02-01-2026",
        },
        {
            "id": str(uuid.uuid4()),
            "email": "natasha@social.com",
            "caption": "Wondering if should start following balanced diet 🖼️",
            "url": "assets/before.png",
            "file_type": "image",
            "created_at": "30-10-2025",
        }
    ]

if "upload_key" not in st.session_state:
    st.session_state.upload_key = 0

if "upload_success" not in st.session_state:
    st.session_state.upload_success = False


# ---------------- LOGIN / REGISTER ----------------
def login_page():
    st.title("🚀 Welcome to Simple Social")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)

    # ---------- LOGIN ----------
    with col1:
        if st.button("Login", type="primary", use_container_width=True):

            if email in st.session_state.users and st.session_state.users[email] == password:
                st.session_state.user = {"email": email}
                st.success("✅ Login successful")
                st.rerun()
            else:
                st.error("Invalid credentials")

    # ---------- REGISTER ----------
    with col2:
        if st.button("Sign Up", use_container_width=True):

            if not email or not password:
                st.error("Enter email & password")
            elif email in st.session_state.users:
                st.error("User already exists")
            else:
                st.session_state.users[email] = password
                st.success("✅ Account created! Please login.")


# ---------------- UPLOAD ----------------
def upload_page():
    st.title("📸 Share Something")

    if st.session_state.upload_success:
        st.success("✅ Upload complete!")
        st.session_state.upload_success = False

    uploaded_file = st.file_uploader(
        "Choose media",
        type=["png", "jpg", "jpeg", "mp4", "mov", "avi", "webm"],
        key=f"file_{st.session_state.upload_key}",
    )

    caption = st.text_area(
        "Caption",
        placeholder="What's on your mind?",
        key=f"caption_{st.session_state.upload_key}",
    )

    if uploaded_file and st.button("Share", type="primary"):

        file_type = "video" if uploaded_file.type.startswith("video") else "image"

        new_post = {
            "id": str(uuid.uuid4()),
            "email": st.session_state.user["email"],
            "caption": caption,
            "file_type": file_type,
            "created_at": str(datetime.now()),
            "bytes": uploaded_file.getvalue(),
        }

        st.session_state.posts.insert(0, new_post)

        st.session_state.upload_success = True
        st.session_state.upload_key += 1

        st.rerun()


# ---------------- FEED ----------------
def feed_page():
    st.title("🏠 Feed")

    if not st.session_state.posts:
        st.info("No posts yet. Be the first!")
        return

    for post in st.session_state.posts:
        st.markdown("---")

        col1, col2 = st.columns([4, 1])

        with col1:
            st.markdown(f"**{post['email']}**")
            st.caption(post["created_at"][:10])

        with col2:
            if post["email"] == st.session_state.user["email"]:
                if st.button("🗑️", key=f"delete_{post['id']}"):
                    st.session_state.posts = [
                        p for p in st.session_state.posts if p["id"] != post["id"]
                    ]
                    st.success("Post deleted")
                    st.rerun()

        if post.get("caption"):
            st.markdown(post["caption"])

        if post["file_type"] == "image":
            if "bytes" in post:
                st.image(post["bytes"], width=350)
            else:
                st.image(post["url"], width=350)
        else:
            st.video(post["bytes"], width=350)


# ---------------- ROUTER ----------------
if st.session_state.user is None:
    login_page()
else:
    st.sidebar.title(f"👋 {st.session_state.user['email']}")

    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.rerun()

    page = st.sidebar.radio("Navigate", ["🏠 Feed", "📸 Upload"])

    if page == "🏠 Feed":
        feed_page()
    else:
        upload_page()
