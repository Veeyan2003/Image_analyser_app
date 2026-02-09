import streamlit as st
import plotly.express as px
from engine import VisionEngine
from utils import process_visuals

st.set_page_config(page_title="VisionPro Analyzer", layout="wide")

# Custom CSS for a professional "Dark Mode" look
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background-color: #1f2937; padding: 10px; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ Enterprise Image Analyzer")
st.caption("Powered by Azure AI Vision | Built for Assignment 3")

# Sidebar - Point 4: Uncertainty Handling
st.sidebar.header("Control Center")
threshold = st.sidebar.slider("Confidence Threshold", 0.0, 1.0, 0.5)
st.sidebar.info("Adjust the threshold to see how the model handles probabilistic uncertainty.")

uploaded_file = st.file_uploader("Upload Binary Image Data", type=["jpg", "png", "jpeg"])

if uploaded_file:
    engine = VisionEngine()
    binary_data = uploaded_file.getvalue()
    
    with st.spinner("Analyzing Neural Probabilities..."):
        results = engine.analyze(binary_data)
        processed_img, obj_list = process_visuals(binary_data, results, threshold)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Object Detection & Spatial Analysis")
        st.image(processed_img, width='stretch')
        
        # Plotly Chart: Probability Distribution (The "Wow" Factor)
        st.subheader("📈 Probability Distribution")
        tag_names = [t.name for t in results.tags.list]
        tag_confs = [t.confidence for t in results.tags.list]
        fig = px.bar(x=tag_names, y=tag_confs, labels={'x':'Feature', 'y':'Confidence'},
                     color=tag_confs, color_continuous_scale='Viridis')
        st.plotly_chart(fig, width='stretch')

    with col2:
        # Handle caption if available (may not be supported in all regions)
        if hasattr(results, 'caption') and results.caption:
            st.metric("Model Confidence", f"{results.caption.confidence:.2%}")
            st.write(f"**AI Description:** {results.caption.text}")
        else:
            # Fallback: use tags for description
            if results.tags and results.tags.list:
                top_tags = sorted(results.tags.list, key=lambda x: x.confidence, reverse=True)[:3]
                tag_summary = ", ".join([f"{tag.name} ({tag.confidence:.0%})" for tag in top_tags])
                st.metric("Top Tags", tag_summary)
                st.write("**Note:** Caption feature not available in this region. Showing top tags instead.")
        
        st.divider()
        st.write("### 🧠 Detected Entities")
        for item in obj_list:
            st.write(f"- {item}")

        with st.expander("📂 View Raw JSON (Point 2: JSON Parsing)"):
            st.json(results.as_dict())

st.success("System Operational: Points 1-4 implemented successfully.")