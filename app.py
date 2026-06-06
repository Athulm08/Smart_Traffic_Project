import streamlit as st
import pandas as pd
import data_manager
import model_engine

st.set_page_config(
    page_title="Smart Traffic AI",
    page_icon="🚦",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #1f2937 100%);
}
.main-title {
    text-align: center;
    font-size: 3rem;
    font-weight: 800;
    color: white;
    margin-bottom: 0.2rem;
}
.sub-title {
    text-align: center;
    color: #cbd5e1;
    font-size: 1.05rem;
    margin-bottom: 1.5rem;
}
.card {
    border-radius: 20px;
    padding: 1.25rem 1.4rem;
    color: white;
    box-shadow: 0 12px 30px rgba(0,0,0,0.25);
    border: 1px solid rgba(255,255,255,0.12);
    min-height: 160px;
}
.red-card {
    background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%);
}
.yellow-card {
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
}
.green-card {
    background: linear-gradient(135deg, #22c55e 0%, #15803d 100%);
}
.card h3 {
    margin: 0 0 0.35rem 0;
    font-size: 1.35rem;
}
.card p {
    margin: 0.25rem 0;
    font-size: 0.98rem;
    line-height: 1.45;
}
.badge-row {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin: 0.75rem 0 0.25rem 0;
}
.badge {
    display: inline-block;
    padding: 0.35rem 0.7rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 700;
    background: rgba(255,255,255,0.18);
    border: 1px solid rgba(255,255,255,0.18);
}
.result-panel {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 18px;
    padding: 1.2rem;
    color: white;
}
.stButton button {
    background: linear-gradient(135deg, #38bdf8 0%, #6366f1 100%);
    color: white;
    border: none;
    border-radius: 999px;
    padding: 0.9rem 1.4rem;
    font-weight: 700;
    box-shadow: 0 10px 24px rgba(59,130,246,0.28);
}
.stButton button:hover {
    transform: translateY(-1px);
}
.stat-box {
    background: rgba(15, 23, 42, 0.72);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 16px;
    padding: 1rem;
    color: white;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def initialize_system():
    df_raw = data_manager.generate_data()
    df_clean, d_map, w_map, t_map = data_manager.preprocess_for_ai(df_raw)
    model, acc = model_engine.train_model(df_clean)
    return model, d_map, w_map, t_map, acc

model, day_map, weather_map, target_map, accuracy = initialize_system()

st.markdown("<div class='main-title'>🚦 Smart Traffic Prediction System</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>AI-powered congestion forecast with a clean, colorful dashboard</div>", unsafe_allow_html=True)

top1, top2, top3 = st.columns(3)
with top1:
    st.markdown("""
    <div class="card red-card">
        <h3>🔴 High Traffic</h3>
        <div class="badge-row">
            <span class="badge">Delay 30–50 min</span>
            <span class="badge">Avoid Route</span>
        </div>
        <p>Heavy congestion, slow movement, and long waiting time are expected.</p>
    </div>
    """, unsafe_allow_html=True)

with top2:
    st.markdown("""
    <div class="card yellow-card">
        <h3>🟡 Medium Traffic</h3>
        <div class="badge-row">
            <span class="badge">Delay 10–20 min</span>
            <span class="badge">Moderate Flow</span>
        </div>
        <p>Traffic is moving, but you may face some slowdown and brief delays.</p>
    </div>
    """, unsafe_allow_html=True)

with top3:
    st.markdown("""
    <div class="card green-card">
        <h3>🟢 Low Traffic</h3>
        <div class="badge-row">
            <span class="badge">Clear Roads</span>
            <span class="badge">Fast Route</span>
        </div>
        <p>Traffic is smooth with minimal delay. Best time to travel.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🔧 Input Panel")
    hour = st.slider("Select Hour of Day", 0, 23, 12)
    day = st.selectbox("Type of Day", list(day_map.keys()))
    weather = st.selectbox("Weather Condition", list(weather_map.keys()))

st.markdown("## 📊 Traffic Analysis")

col_a, col_b, col_c = st.columns([1, 2, 1])
with col_b:
    predict_button = st.button("✨ Generate Prediction", use_container_width=True)

if predict_button:
    d_num = day_map[day]
    w_num = weather_map[weather]
    features = pd.DataFrame([[hour, d_num, w_num]], columns=["Hour", "Day", "Weather"])
    prediction_num = model.predict(features)[0]
    reverse_map = {v: k for k, v in target_map.items()}
    result = reverse_map[prediction_num]

    if result == "High":
        st.markdown("""
        <div class="result-panel">
            <h2>🔴 High Congestion Predicted</h2>
            <p>Traffic is expected to be heavy. Consider delaying your trip or taking an alternate route.</p>
        </div>
        """, unsafe_allow_html=True)
    elif result == "Medium":
        st.markdown("""
        <div class="result-panel">
            <h2>🟡 Medium Congestion Predicted</h2>
            <p>Traffic is moderate. Expect some delays, but the route is still usable.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="result-panel">
            <h2>🟢 Low Congestion Predicted</h2>
            <p>Traffic is light and the road is clear. Good time to travel.</p>
        </div>
        """, unsafe_allow_html=True)

    with st.expander("📋 View Input Details"):
        st.write(f"Hour: {hour}:00")
        st.write(f"Day Type: {day}")
        st.write(f"Weather: {weather}")
        st.write(f"Prediction: {result}")

st.markdown("---")
st.markdown(
    f"<div class='stat-box'><h4>🎯 Model Training Accuracy</h4><h2>{accuracy*100:.2f}%</h2></div>",
    unsafe_allow_html=True
)