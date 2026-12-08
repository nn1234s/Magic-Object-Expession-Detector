@st.cache_resource(show_spinner=False)
def get_model():
    return load_local_teachable_machine_model(str(config.MODEL_PATH), str(config.LABELS_PATH))
def normalize(label: str) -> str:
    return LABEL_MAP.get(label.strip(), label.strip())
def prediction_panel(image: Image.Image, source: str):
    st.image(image, caption="Gesture image", use_container_width=True)
    st.markdown(f'<div class="pill">Source: {source.title()}</div>', unsafe_allow_html=True)
    try:
        model,labels = get_model()
        pred = predict_gesture_from_image(model,labels,image)
        pred["label"] = normalize(pred["label"])
        for item in pred["top_predictions"]:
            item["label"] = normalize(item["label"])
        st.sucess(f"Detected gesture: ** {pred['label']}**")
        st.progress(float(pred["confidence"]), text=f"Confidence:{pred['confidence']:.1%}")
        spell = GESTURE_SPELLS.get(pred["label"], "Arcane Pulse")
        c1,c2 = st.columns(2)
        c1.markdown(f'<div class="card"><b>Detected gesture</b><br><br>{pred["label"]} </div>', unsafe_allow_html=True)    

def main():
    render_styles()
    st.markdown(f"""
    <div class="hero"
      )