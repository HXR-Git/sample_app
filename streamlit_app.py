import streamlit as st
from sqlalchemy import create_engine, text

st.title("🚀 Streamlit + Railway PostgreSQL Test")

# Get the database URL from secrets
db_url = st.secrets["db_url"]

# Create SQLAlchemy engine
engine = create_engine(db_url)

# Test DB connection and table creation
with engine.begin() as conn:
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS messages (
            id SERIAL PRIMARY KEY,
            name TEXT,
            message TEXT
        );
    """))

# Simple UI
name = st.text_input("Your name")
message = st.text_area("Your message")

if st.button("Send"):
    if name and message:
        with engine.begin() as conn:
            conn.execute(
                text("INSERT INTO messages (name, message) VALUES (:name, :message)"),
                {"name": name, "message": message}
            )
        st.success("Message sent!")
    else:
        st.warning("Please enter both name and message.")

# Display all messages
st.subheader("All Messages")
with engine.connect() as conn:
    rows = conn.execute(text("SELECT * FROM messages ORDER BY id DESC")).fetchall()

for row in rows:
    st.write(f"**{row.name}**: {row.message}")
