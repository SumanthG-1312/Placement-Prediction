import pickle
import re
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="PLACED! | The Career Gazette",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =============== CLASSIC EDITORIAL STYLING ===============

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');

:root {
    --bg: #F7F4EE;
    --surface: #FFFFFF;
    --surface-soft: #F0EBE1;
    --navy: #132238;
    --navy-light: #243B55;
    --gold: #C59B43;
    --gold-soft: #EFE5CE;
    --green: #1B4332;
    --green-bg: #EBF5EF;
    --burgundy: #7F1D1D;
    --burgundy-bg: #FDF2F2;
    --ink: #1F2421;
    --muted: #626B66;
    --border: #DFD8C8;
}

.stApp {
    background-color: var(--bg);
    color: var(--ink);
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.block-container {
    max-width: 1140px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    font-family: 'Playfair Display', serif !important;
    color: var(--navy) !important;
    letter-spacing: -0.3px;
}

/* Masthead / Hero */
.masthead {
    background: linear-gradient(135deg, #132238 0%, #1C314F 100%);
    color: #F7F4EE;
    padding: 38px 42px;
    border-radius: 12px;
    border-bottom: 4px solid var(--gold);
    box-shadow: 0 14px 35px rgba(19, 34, 56, 0.14);
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.masthead-kicker {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 10px;
}

.masthead h1 {
    color: #F7F4EE !important;
    font-size: clamp(38px, 6vw, 64px);
    font-weight: 800;
    margin: 0 0 8px 0;
    line-height: 1.05;
}

.masthead-sub {
    color: #D9D4C7;
    font-size: 16px;
    max-width: 680px;
    line-height: 1.6;
    margin: 0;
}

.masthead-tag {
    display: inline-block;
    margin-top: 18px;
    padding: 6px 14px;
    border: 1px solid rgba(197, 155, 67, 0.55);
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    color: #F5E6C4;
    background: rgba(197, 155, 67, 0.12);
}

/* Classic Cards */
.classic-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 24px;
    box-shadow: 0 4px 16px rgba(19, 34, 56, 0.04);
    margin-bottom: 18px;
}

.rule-item {
    display: flex;
    gap: 12px;
    padding: 10px 0;
    border-bottom: 1px solid #EFECE4;
    font-size: 14px;
    color: var(--ink);
}

.rule-item:last-child {
    border-bottom: none;
}

.rule-num {
    font-family: 'Playfair Display', serif;
    font-weight: 700;
    color: var(--gold);
    font-size: 16px;
    min-width: 24px;
}

/* Verdict Banners */
.verdict-placed {
    background: var(--green-bg);
    border: 1px solid #A7D7BE;
    border-left: 6px solid var(--green);
    border-radius: 10px;
    padding: 26px 28px;
    margin: 18px 0;
    animation: fadeUp 0.45s ease;
}

.verdict-placed h2 {
    color: var(--green) !important;
    margin: 6px 0 8px 0;
    font-size: clamp(28px, 4vw, 40px);
}

.verdict-not-placed {
    background: var(--burgundy-bg);
    border: 1px solid #F2B8B5;
    border-left: 6px solid var(--burgundy);
    border-radius: 10px;
    padding: 26px 28px;
    margin: 18px 0;
    animation: fadeUp 0.45s ease;
}

.verdict-not-placed h2 {
    color: var(--burgundy) !important;
    margin: 6px 0 8px 0;
    font-size: clamp(28px, 4vw, 40px);
}

.verdict-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    font-weight: 600;
    color: var(--muted);
}

.verdict-quote {
    margin-top: 12px;
    padding-top: 12px;
    border-top: 1px dashed rgba(0, 0, 0, 0.14);
    font-style: italic;
    font-size: 14px;
    color: var(--navy);
}

/* Mascot Badge */
.crest-box {
    background: var(--surface-soft);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px;
    text-align: center;
    margin-bottom: 18px;
}

.crest-emblem {
    width: 74px;
    height: 74px;
    margin: 0 auto 12px auto;
    border-radius: 50%;
    background: var(--navy);
    border: 3px solid var(--gold);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 32px;
    box-shadow: 0 8px 20px rgba(19, 34, 56, 0.15);
}

.crest-note {
    font-size: 13px;
    font-weight: 600;
    color: var(--navy);
    line-height: 1.5;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    border-bottom: 2px solid var(--border);
    padding-bottom: 2px;
}

.stTabs [data-baseweb="tab"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 600;
    color: var(--muted);
    padding: 10px 20px;
    border-radius: 8px 8px 0 0;
}

.stTabs [aria-selected="true"] {
    color: var(--navy) !important;
    background-color: var(--surface) !important;
    border-bottom: 3px solid var(--gold) !important;
}

/* Buttons */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
    background-color: var(--navy) !important;
    color: #F7F4EE !important;
    border: 1px solid var(--navy) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 0.55rem 1.1rem !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {
    background-color: #1F3554 !important;
    border-color: var(--gold) !important;
    box-shadow: 0 6px 16px rgba(19, 34, 56, 0.18) !important;
    transform: translateY(-1px);
}

/* Metrics */
[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 18px;
    box-shadow: 0 2px 10px rgba(19, 34, 56, 0.03);
}

[data-testid="stMetricLabel"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 11px !important;
    letter-spacing: 1px;
    color: var(--muted) !important;
}

[data-testid="stMetricValue"] {
    font-family: 'Playfair Display', serif !important;
    color: var(--navy) !important;
}

/* Footer */
.footer {
    border-top: 1px solid var(--border);
    margin-top: 42px;
    padding-top: 22px;
    text-align: center;
    color: var(--muted);
    font-size: 12px;
    line-height: 1.8;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 640px) {
    .masthead { padding: 24px; }
}
</style>
""",
    unsafe_allow_html=True,
)


# =============== MODEL LOADING ===============

@st.cache_resource
def load_model():
    path = Path(__file__).parent / "model1.pkl"
    with open(path, "rb") as f:
        return pickle.load(f)


try:
    model = load_model()
except Exception as e:
    st.error(f"Could not load `model1.pkl`: {e}")
    st.stop()


# =============== FEATURE DETECTION ===============

def normalize(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


features = getattr(model, "feature_names_in_", None)

if features is not None:
    features = list(features)
    lookup = {normalize(x): x for x in features}
    iq_col = next((lookup[x] for x in ["iq", "iqscore"] if x in lookup), None)
    cgpa_col = next((lookup[x] for x in ["cgpa", "gpa"] if x in lookup), None)
else:
    count = getattr(model, "n_features_in_", None)
    if count == 2:
        features = ["IQ", "CGPA"]
        iq_col = "IQ"
        cgpa_col = "CGPA"
    else:
        features, iq_col, cgpa_col = [], None, None

if iq_col is None or cgpa_col is None or len(features) != 2:
    st.error("Unable to identify IQ and CGPA features from `model1.pkl`.")
    st.write("Detected features:", features)
    st.stop()


# =============== HELPERS ===============

def get_status(prediction):
    value = str(prediction).strip().lower()
    if value in {"1", "true", "yes", "placed", "selected"}:
        return "placed"
    if value in {"0", "false", "no", "not placed", "not_placed", "notplaced", "unplaced"}:
        return "not_placed"
    return "unknown"


def build_input_df(iq_val, cgpa_val):
    """Build DataFrame with exact column order expected by the trained model."""
    row = {iq_col: float(iq_val), cgpa_col: float(cgpa_val)}
    return pd.DataFrame([row])[features]


def get_placed_prob(df):
    """Return probability of the 'placed' class if predict_proba is supported."""
    if not hasattr(model, "predict_proba"):
        return None
    probs = model.predict_proba(df)
    classes = list(model.classes_)
    placed_idx = next(
        (i for i, c in enumerate(classes) if get_status(c) == "placed"),
        len(classes) - 1,
    )
    return probs[:, placed_idx]


def make_gauge(prob_pct):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=prob_pct,
            number={"suffix": "%", "font": {"family": "Playfair Display", "size": 42, "color": "#132238"}},
            title={"text": "Placement Likelihood", "font": {"family": "Plus Jakarta Sans", "size": 14, "color": "#626B66"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#DFD8C8"},
                "bar": {"color": "#1B4332" if prob_pct >= 50 else "#7F1D1D", "thickness": 0.28},
                "bgcolor": "#F7F4EE",
                "borderwidth": 1,
                "bordercolor": "#DFD8C8",
                "steps": [
                    {"range": [0, 40], "color": "#FBEAEA"},
                    {"range": [40, 65], "color": "#F7EFE0"},
                    {"range": [65, 100], "color": "#E6F4EC"},
                ],
                "threshold": {
                    "line": {"color": "#C59B43", "width": 3},
                    "thickness": 0.8,
                    "value": 50,
                },
            },
        )
    )
    fig.update_layout(
        height=270,
        margin=dict(l=20, r=20, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"family": "Plus Jakarta Sans"},
    )
    return fig


def make_decision_map(user_iq, user_cgpa):
    """2D probability/decision contour map showing where the student stands."""
    iq_range = np.linspace(40, 200, 45)
    cgpa_range = np.linspace(3.0, 10.0, 45)
    grid_iq, grid_cgpa = np.meshgrid(iq_range, cgpa_range)

    grid_df = pd.DataFrame({
        iq_col: grid_iq.ravel(),
        cgpa_col: grid_cgpa.ravel(),
    })[features]

    probs = get_placed_prob(grid_df)
    if probs is not None:
        z = (probs * 100).reshape(grid_iq.shape)
        colorbar_title = "Placed %"
    else:
        preds = [100 if get_status(p) == "placed" else 0 for p in model.predict(grid_df)]
        z = np.array(preds).reshape(grid_iq.shape)
        colorbar_title = "Zone"

    fig = go.Figure()
    fig.add_trace(
        go.Contour(
            x=iq_range,
            y=cgpa_range,
            z=z,
            colorscale=[
                [0.0, "#F4D6D6"],
                [0.5, "#F7F0DF"],
                [1.0, "#B7DFC9"],
            ],
            contours=dict(showlines=True, coloring="heatmap"),
            colorbar=dict(title=colorbar_title, thickness=12),
            hovertemplate="IQ: %{x:.0f}<br>CGPA: %{y:.2f}<br>Chance: %{z:.1f}%<extra></extra>",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[user_iq],
            y=[user_cgpa],
            mode="markers+text",
            name="You",
            text=["  You Are Here"],
            textposition="middle right",
            textfont=dict(family="Plus Jakarta Sans", size=12, color="#132238"),
            marker=dict(
                size=16,
                symbol="star",
                color="#C59B43",
                line=dict(color="#132238", width=2),
            ),
        )
    )

    fig.update_layout(
        title=dict(
            text="Where You Stand on the Placement Map",
            font=dict(family="Playfair Display", size=18, color="#132238"),
        ),
        xaxis_title="IQ Score",
        yaxis_title="CGPA",
        height=340,
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Plus Jakarta Sans", color="#1F2421"),
        showlegend=False,
    )
    return fig


# =============== SESSION STATE FOR PRESETS ===============

if "iq_val" not in st.session_state:
    st.session_state.iq_val = 115.0
if "cgpa_val" not in st.session_state:
    st.session_state.cgpa_val = 7.6


def apply_preset(iq_v, cgpa_v):
    st.session_state.iq_val = float(iq_v)
    st.session_state.cgpa_val = float(cgpa_v)


# =============== MASTHEAD ===============

st.markdown(
    """
<div class="masthead">
    <div class="masthead-kicker">THE CAREER KAAND GAZETTE • EST. 2026</div>
    <h1>PLACED!</h1>
    <p class="masthead-sub">
        Degree toh le li—ab placement ka hisaab bhi dekh lo. A classic, no-nonsense
        machine learning forecast built on your <b>IQ</b> and <b>CGPA</b>.
    </p>
    <div class="masthead-tag">LESS MOTIVATION • MORE PREDICTION</div>
</div>
""",
    unsafe_allow_html=True,
)


# =============== NAVIGATION TABS ===============

tab_single, tab_batch, tab_about = st.tabs(
    ["🎓 Individual Forecast", "📊 Class Batch Analysis", "📜 About the Model"]
)


# =============== TAB 1: SINGLE PREDICTION ===============

with tab_single:
    left, right = st.columns([1.35, 0.65], gap="large")

    with left:
        st.markdown("### Chalo, Reality Check Karte Hain")
        st.caption("Adjust your metrics below or pick a classic campus persona to test.")

        # Quick-Fill Presets
        p1, p2, p3 = st.columns(3)
        p1.button(
            "🏆 Sharma Ji's Beta",
            use_container_width=True,
            on_click=apply_preset,
            args=(135, 9.2),
        )
        p2.button(
            "⚖️ Borderline Survivor",
            use_container_width=True,
            on_click=apply_preset,
            args=(105, 6.8),
        )
        p3.button(
            "🧠 Chaotic Genius",
            use_container_width=True,
            on_click=apply_preset,
            args=(155, 5.4),
        )

        st.write("")

        with st.form("student_form", border=True):
            c1, c2 = st.columns(2)
            with c1:
                iq = st.slider(
                    "🧠 IQ Score",
                    min_value=40.0,
                    max_value=220.0,
                    step=1.0,
                    key="iq_val",
                    help="Dimaag kitna chalta hai? Google allowed nahi hai.",
                )
            with c2:
                cgpa = st.slider(
                    "📚 CGPA",
                    min_value=0.0,
                    max_value=10.0,
                    step=0.1,
                    key="cgpa_val",
                    help="Sach sach batao. Backlogs chhupane se model nahi maanega.",
                )

            submit = st.form_submit_button(
                "Reveal My Placement Verdict →",
                use_container_width=True,
            )

    with right:
        st.markdown(
            """
        <div class="crest-box">
            <div class="crest-emblem">🎓</div>
            <div class="crest-note">
                “Bhai, jhooth mat bolna. Calculator aur algorithm dono judge kar rahe hain.”
            </div>
        </div>
        <div class="classic-card">
            <h4 style="margin-top:0;">Placement Ke Niyam</h4>
            <div class="rule-item">
                <span class="rule-num">01</span>
                <span>CGPA fake mat karna—yeh LinkedIn bio nahi hai.</span>
            </div>
            <div class="rule-item">
                <span class="rule-num">02</span>
                <span>IQ honestly daalo, warna model bhi confused ho jayega.</span>
            </div>
            <div class="rule-item">
                <span class="rule-num">03</span>
                <span>Result dekh ke laptop band mat karna.</span>
            </div>
            <div class="rule-item">
                <span class="rule-num">04</span>
                <span>ML forecast hai bhai, Bhagwan ka aadesh nahi.</span>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    if submit:
        input_df = build_input_df(iq, cgpa)

        try:
            prediction = model.predict(input_df)[0]
            status = get_status(prediction)
            placed_prob = get_placed_prob(input_df)
            prob_pct = float(placed_prob[0] * 100) if placed_prob is not None else None

            if status == "placed":
                st.balloons()
                st.markdown(
                    """
                <div class="verdict-placed">
                    <div class="verdict-label">OFFICIAL VERDICT • OFFER LETTER LOADING</div>
                    <h2>Oye Hoye! Placed!</h2>
                    <p style="margin:0; font-size:15px;">
                        HR ne finally haan bol diya! Ab LinkedIn pe <em>"Thrilled to announce..."</em> draft kar lo.
                    </p>
                    <div class="verdict-quote">🎉 Mascot says: "Party kab de raha hai bhai?!"</div>
                </div>
                """,
                    unsafe_allow_html=True,
                )
            elif status == "not_placed":
                st.markdown(
                    """
                <div class="verdict-not-placed">
                    <div class="verdict-label">OFFICIAL VERDICT • TIME TO LOCK IN</div>
                    <h2>Abhi Nahi, Bhai!</h2>
                    <p style="margin:0; font-size:15px;">
                        Koi nahi—rejection is just redirection (apparently). DSA aur projects pe thoda aur focus karo.
                    </p>
                    <div class="verdict-quote">📄 Mascot says: "Netflix mat kholna. Resume khol!"</div>
                </div>
                """,
                    unsafe_allow_html=True,
                )
            else:
                st.info(f"Model Output: **{prediction}**")

            # Visual Breakdown Row
            v1, v2 = st.columns([0.9, 1.3], gap="large")
            with v1:
                if prob_pct is not None:
                    st.plotly_chart(make_gauge(prob_pct), use_container_width=True)
                else:
                    st.metric("Predicted Class", str(prediction))
                    st.metric("Input IQ", f"{iq:.0f}")
                    st.metric("Input CGPA", f"{cgpa:.1f}")

            with v2:
                st.plotly_chart(make_decision_map(iq, cgpa), use_container_width=True)

        except Exception as e:
            st.error(f"Prediction failed: {e}")


# =============== TAB 2: BATCH PREDICTION ===============

with tab_batch:
    st.markdown("### Poori Class Ka Postmortem")
    st.caption("Upload a CSV with your class records to forecast everyone at once.")

    # Downloadable Sample Template
    sample_df = pd.DataFrame(
        {
            iq_col: [120, 95, 140, 108, 130],
            cgpa_col: [8.4, 5.9, 9.1, 6.7, 7.8],
        }
    )[features]

    st.download_button(
        "⬇ Download Sample CSV Template",
        sample_df.to_csv(index=False).encode("utf-8"),
        "sample_students.csv",
        "text/csv",
    )

    uploaded = st.file_uploader("Upload Class CSV", type=["csv"])

    if uploaded:
        try:
            data = pd.read_csv(uploaded)
            st.markdown("#### Preview Uploaded Records")
            st.dataframe(data.head(10), use_container_width=True)

            # Match columns flexibly if casing differs slightly
            col_map = {normalize(c): c for c in data.columns}
            resolved_cols = []
            missing = []
            for f in features:
                if f in data.columns:
                    resolved_cols.append(f)
                elif normalize(f) in col_map:
                    resolved_cols.append(col_map[normalize(f)])
                else:
                    missing.append(f)

            if missing:
                st.error(f"Missing required columns in CSV: {missing}")
            elif st.button("Run Batch Prediction for Class", use_container_width=True):
                model_input = data[resolved_cols].copy()
                model_input.columns = features

                predictions = model.predict(model_input)
                result = data.copy()
                result["Placement_Status"] = [
                    "Placed" if get_status(p) == "placed" else "Not Placed"
                    for p in predictions
                ]

                probs = get_placed_prob(model_input)
                if probs is not None:
                    result["Placed_Probability_%"] = np.round(probs * 100, 1)

                placed_count = (result["Placement_Status"] == "Placed").sum()
                not_placed_count = len(result) - placed_count
                rate = (placed_count / len(result) * 100) if len(result) else 0

                m1, m2, m3, m4 = st.columns(4)
                m1.metric("TOTAL STUDENTS", len(result))
                m2.metric("PLACED", int(placed_count))
                m3.metric("NOT PLACED", int(not_placed_count))
                m4.metric("PLACEMENT RATE", f"{rate:.1f}%")

                st.write("")

                # Class Scatter Plot
                fig_batch = go.Figure()
                for label, color in [("Placed", "#1B4332"), ("Not Placed", "#7F1D1D")]:
                    subset = result[result["Placement_Status"] == label]
                    fig_batch.add_trace(
                        go.Scatter(
                            x=subset[resolved_cols[features.index(iq_col)]],
                            y=subset[resolved_cols[features.index(cgpa_col)]],
                            mode="markers",
                            name=label,
                            marker=dict(size=11, color=color, opacity=0.85, line=dict(width=1, color="#FFFFFF")),
                        )
                    )
                fig_batch.update_layout(
                    title=dict(
                        text="Class Distribution: IQ vs. CGPA",
                        font=dict(family="Playfair Display", size=18, color="#132238"),
                    ),
                    xaxis_title="IQ Score",
                    yaxis_title="CGPA",
                    height=360,
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="#FFFFFF",
                    font=dict(family="Plus Jakarta Sans", color="#1F2421"),
                )
                st.plotly_chart(fig_batch, use_container_width=True)

                st.dataframe(result, use_container_width=True)

                st.download_button(
                    "⬇ Download Complete Results CSV",
                    result.to_csv(index=False).encode("utf-8"),
                    "placement_results.csv",
                    "text/csv",
                    use_container_width=True,
                )

        except Exception as e:
            st.error(f"Error processing CSV: {e}")


# =============== TAB 3: ABOUT MODEL ===============

with tab_about:
    st.markdown("### Algorithm Ke Peeche Ka Sach")
    st.caption("Technical overview of `model1.pkl` and its limitations.")

    c1, c2, c3 = st.columns(3)
    c1.metric("MODEL CLASS", type(model).__name__)
    c2.metric("INPUT FEATURES", len(features))
    c3.metric(
        "PROBABILITY SUPPORT",
        "Yes" if hasattr(model, "predict_proba") else "No",
    )

    st.write("")

    col_a, col_b = st.columns(2, gap="large")
    with col_a:
        st.markdown(
            f"""
        <div class="classic-card">
            <h4 style="margin-top:0;">Model Specification</h4>
            <p><b>File:</b> <code>model1.pkl</code></p>
            <p><b>Expected Features:</b> <code>{", ".join(features)}</code></p>
            <p><b>Classes:</b> <code>{list(model.classes_) if hasattr(model, "classes_") else "Not exposed"}</code></p>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col_b:
        st.markdown(
            """
        <div class="classic-card">
            <h4 style="margin-top:0;">Model Ki Aukaat (Reality Check)</h4>
            <p>• Predictions rely strictly on <b>IQ</b> and <b>CGPA</b>.</p>
            <p>• It cannot see your projects, internships, communication skills, or interview day luck.</p>
            <p>• Treat this as an entertaining statistical baseline—not career destiny.</p>
        </div>
        """,
            unsafe_allow_html=True,
        )


# =============== FOOTER ===============

st.markdown(
    """
<div class="footer">
    <b>PLACED! © 2026</b> • Built with Machine Learning &amp; Thoda Sarcasm<br>
    Predictions are not job offers. Bhagwan pe bharosa rakho, par resume bhi update karo.
</div>
""",
    unsafe_allow_html=True,
)