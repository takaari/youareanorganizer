import streamlit as st
import random

st.set_page_config(page_title="幹事決めアプリ", layout="centered")

st.title("🍻 幹事決めアプリ")

# -------------------------
# ① 人数入力
# -------------------------
num_people = st.number_input(
    "人数を入力してください（最大6人）",
    min_value=1,
    max_value=6,
    step=1
)

# -------------------------
# ② メンバー名入力
# -------------------------
st.subheader("メンバー名を入力")

names = []
for i in range(num_people):
    name = st.text_input(f"{i+1}人目の名前", key=f"name_{i}")
    if name:
        names.append(name)

# -------------------------
# ③ ランダム選出
# -------------------------
if st.button("🎲 幹事を決める"):
    if len(names) != num_people:
        st.warning("全員分の名前を入力してください")
    else:
        organizer = random.choice(names)

        # -------------------------
        # ④ 結果表示
        # -------------------------
        st.success(f"🎉 幹事は **{organizer}** さんです！")
