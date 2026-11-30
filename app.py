import streamlit as st
import pandas as pd
from PIL import Image
from bengalwatch.text_triage import analyze_report
from bengalwatch.image_model import predict_image

st.set_page_config(page_title="BengalWatch AI", page_icon="🌊", layout="wide")
st.title("🌊 BengalWatch AI — Disaster Intelligence")
st.caption("Prototype for triaging community flood and cyclone reports. Human verification is essential.")
if "incidents" not in st.session_state: st.session_state.incidents = []
tab1, tab2, tab3 = st.tabs(["Report triage", "Image assessment", "Incident map"])
with tab1:
 st.subheader("Bengali / English report analysis")
 report = st.text_area("Paste a community report", placeholder="Example: বাঁধ ভেঙে গ্রামে জল ঢুকেছে, মানুষ আটক্‌ে আছে...")
 location = st.text_input("Location / village / block")
 lat = st.number_input("Latitude (optional)", min_value=-90.0, max_value=90.0, value=0.0, format="%.6f")
 lon = st.number_input("Longitude (optional)", min_value=-180.0, max_value=180.0, value=0.0, format="%.6f")
    if st.button("Analyze and add incident", disabled=not report.strip()):
 result = analyze_report(report)
 item = {"report": report, "location": location, "priority": result["priority"], "categories": ", ".join(result["categories"]), "latitude": lat if lat else None, "longitude": lon if lon else None}
 st.session_state.incidents.append(item)
 st.write(result)
with tab2:
 st.subheader("Optional locally trained image classifier")
 image_file = st.file_uploader("Upload a damage image", type=["jpg","jpeg","png"])
    if image_file:
 image = Image.open(image_file).convert("RGB"); st.image(image, caption="Uploaded image", use_container_width=True)
        if st.button("Classify image"):
            try: st.write(predict_image(image))
            except Exception as exc: st.warning(str(exc))
with tab3:
 st.subheader("Incident overview")
    if st.session_state.incidents:
 frame = pd.DataFrame(st.session_state.incidents); st.dataframe(frame, use_container_width=True)
 mapped = frame.dropna(subset=["latitude","longitude"])
        if not mapped.empty: st.map(mapped.rename(columns={"latitude":"lat","longitude":"lon"})[["lat","lon"]])
 st.download_button("Download incident CSV", frame.to_csv(index=False), "bengalwatch_incidents.csv", "text/csv")
    else: st.info("No incidents added in this session. Add a report in the first tab.")
st.warning("This is a research prototype, not an official warning, verified damage assessment, or emergency response service.")
