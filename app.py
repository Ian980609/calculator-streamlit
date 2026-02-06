import streamlit as st

st.set_page_config(page_title="成績計算機", layout="centered")
st.title("📊 成績計算機（勾選制）")

subjects = {
    "國文": 4, "英文": 4, "數學": 4,
    "物理": 2, "化學": 2, "地科":2, "生物":2,
    "公民":2, "地理":2, "歷史":2, "體育":2,
    "音樂":2, "健護":2, "自然探究":2, "國學常識":2
}

selected = st.multiselect(
    "請勾選要計算的科目",
    subjects.keys()
)

scores = {}
total_weight = 0
weighted_sum = 0

for sub in selected:
    score = st.number_input(f"{sub} 成績", 0, 100, step=1)
    scores[sub] = score
    weighted_sum += score * subjects[sub]
    total_weight += subjects[sub]

if st.button("計算"):
    if total_weight == 0:
        st.warning("請先勾選科目")
    else:
        avg = weighted_sum / total_weight
        st.success(f"✅ 加權總分：{weighted_sum}")
        st.success(f"📈 加權平均：{avg:.2f}")
