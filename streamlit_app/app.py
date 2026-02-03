import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import base64
import os

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="IU Automated Admission System",
    layout="wide"
)

# =========================
# THEME & LOGO SETUP
# =========================

def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except FileNotFoundError:
        return None

# Load Logo (Ensure LOGO-IU.png exists in the same folder)
logo_file = "LOGO-IU.png"
logo_base64 = get_base64_of_bin_file(logo_file)
logo_html = f'<img src="data:image/png;base64,{logo_base64}" class="nav-logo">' if logo_base64 else '<div class="nav-logo-text">IQRA UNIVERSITY</div>'

# --- Custom CSS for Official IU Theme ---
st.markdown(f"""
    <style>
    /* Import Professional Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    body {{
        font-family: 'Poppins', sans-serif;
        background-color: #F8F9FA;
        color: #333;
        margin: 0;
        padding: 0;
    }}

    /* Hide Default Streamlit Elements */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    /* Push Main Content Down */
    .block-container {{
        padding-top: 100px !important;
        padding-bottom: 5rem;
    }}

    /* --- OFFICIAL FIXED NAVBAR --- */
    .navbar {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        background-color: #002D72; /* IU Navy Blue */
        padding: 15px 40px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        border-bottom: 4px solid #FFC72C; /* IU Yellow */
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        z-index: 9999;
        box-sizing: border-box;
    }}

    .nav-left {{ display: flex; align-items: center; }}
    
    .nav-logo {{
        height: 45px;
        margin-right: 20px;
    }}

    .nav-title {{
        color: white;
        font-size: 20px;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
    }}

    .nav-links {{ display: flex; gap: 25px; }}

    .nav-link {{
        color: rgba(255,255,255,0.85);
        text-decoration: none;
        font-size: 14px;
        font-weight: 500;
        transition: color 0.3s;
        cursor: pointer;
    }}
    .nav-link:hover {{ color: #FFC72C; }}

    /* --- UI ELEMENTS --- */
    h1, h2, h3 {{
        color: #002D72 !important;
        font-weight: 700;
    }}

    /* Upload Boxes */
    div[data-testid="stFileUploader"] {{
        border: 1px dashed #002D72;
        border-radius: 8px;
        background: white;
        padding: 15px;
        transition: box-shadow 0.3s;
    }}
    div[data-testid="stFileUploader"]:hover {{
        box-shadow: 0 4px 10px rgba(0, 45, 114, 0.1);
    }}

    /* Buttons */
    .stButton > button {{
        background-color: #002D72 !important;
        color: white !important;
        border-radius: 6px;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
        transition: background-color 0.3s;
    }}
    .stButton > button:hover {{
        background-color: #0040a0 !important;
    }}

    /* Metrics & Success/Warning Boxes */
    div[data-testid="stMetricValue"] {{
        color: #002D72 !important;
    }}
    
    .stSuccess {{
        border-left: 5px solid #28a745;
    }}
    .stWarning {{
        border-left: 5px solid #ffc107;
    }}
    
    /* Mobile Responsive */
    @media (max-width: 768px) {{
        .nav-links {{ display: none; }}
        .navbar {{ padding: 15px 20px; }}
        .nav-title {{ font-size: 16px; }}
    }}
    </style>

    <div class="navbar">
        <div class="nav-left">
            {logo_html}
            <div class="nav-title">IQRA UNIVERSITY</div>
        </div>
        <div class="nav-links">
            <span class="nav-link">DASHBOARD</span>
            <span class="nav-link">ADMISSIONS</span>
            <span class="nav-link">REPORTS</span>
            <span class="nav-link">LOGOUT</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# =========================
# MAIN CONTENT
# =========================

st.title("Automated Admission Screening System")
st.markdown("**AI-powered document understanding, verification, and admission decision support**")

st.divider()

# =========================
# UPLOAD SECTION
# =========================
st.subheader("Upload Required Documents")

col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

with col1:
    application_form = st.file_uploader(
        "Application Form",
        type=["pdf", "jpg", "jpeg", "png"]
    )

with col2:
    transcript = st.file_uploader(
        "Degree / Marksheet",
        type=["pdf", "jpg", "jpeg", "png"]
    )

with col3:
    identity_doc = st.file_uploader(
        "CNIC / Passport",
        type=["pdf", "jpg", "jpeg", "png"]
    )

# =========================
# RUN PIPELINE
# =========================
if all([application_form, transcript, identity_doc]):
    
    st.divider()
    
    if st.button("Run Admission Analysis", type="primary"):
        with st.spinner("Running AI admission pipeline..."):
            
            # --- MOCK DATA LOADING (Replace with real pipeline) ---
            # In a real scenario, you would trigger your processing function here.
            # We will simulate the dataframe loading as per your original code structure.
            
            try:
                # Adjust path if needed or use sample data for demo
                df = pd.read_csv("../outputs/final_reports/admission_decision_results.csv")
                row = df.iloc[0]  # Demo: first applicant
                
                # Success Message
                st.success("Analysis completed successfully")
                st.divider()

                # =========================
                # RESULTS DASHBOARD
                # =========================
                st.header("Admission Evaluation Results")

                # ---- Verification ----
                st.subheader("Document Verification")
                col_ver, col_eng = st.columns(2)
                
                with col_ver:
                    status = "Verified" if row.is_verified else "Issue Detected"
                    st.metric("Verification Status", status)
                
                with col_eng:
                    st.metric("English Level", row.english_level)

                # ---- Academic ----
                st.subheader("Academic Profiling")
                col_acad, col_prog = st.columns(2)
                
                with col_acad:
                    st.metric(
                        "Academic Strength Index",
                        round(row.academic_strength_index, 2)
                    )
                
                with col_prog:
                    if pd.notna(row.recommended_program):
                        st.info(f"Recommended: {row.recommended_program}")
                        st.markdown(f"*{row.reason}*")
                    else:
                        st.warning("No automatic recommendation — human review required")

                # ---- Multi-Agent Decision ----
                st.subheader("Multi-Agent Decision Verdict")

                verdict_map = {
                    "Approved": ("success", "✅"),
                    "Review Required": ("warning", "⚠️"),
                    "High Risk": ("error", "❌")
                }
                
                # Default fallback
                v_type, v_icon = verdict_map.get(row.final_verdict, ("info", "ℹ️"))
                
                if v_type == "success":
                    st.success(f"{v_icon} {row.final_verdict}")
                elif v_type == "warning":
                    st.warning(f"{v_icon} {row.final_verdict}")
                else:
                    st.error(f"{v_icon} {row.final_verdict}")
                    
                st.markdown(f"**Explanation:** {row.decision_explanation}")

                # ---- Confidence Visualization ----
                st.subheader("Confidence Overview")

                fig, ax = plt.subplots(figsize=(8, 3))
                # IU Colors
                ax.barh(
                    ["Final Decision Score"],
                    [row.final_score],
                    color="#002D72"
                )
                ax.set_xlim(0, 1)
                ax.set_xlabel("Confidence Level")
                ax.grid(axis="x", linestyle="--", alpha=0.6)
                st.pyplot(fig)

                # ---- Download Report ----
                st.divider()
                st.subheader("Final Admission Report")

                report_path = f"../outputs/final_reports/text_reports/{row.applicant_id}_admission_report.txt"
                if os.path.exists(report_path):
                    with open(report_path, "r", encoding="utf-8") as f:
                        st.download_button(
                            "Download Admission Report",
                            f.read(),
                            file_name=f"{row.applicant_id}_Admission_Report.txt"
                        )
                else:
                    st.info("Report file not found on server.")

            except Exception as e:
                st.error(f"Error loading results: {e}")
                st.info("Ensure the '../outputs/final_reports/admission_decision_results.csv' file exists.")

else:
    st.info("Please upload all three documents (Application Form, Transcript, CNIC) to proceed.")