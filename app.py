import gradio as gr
import tensorflow as tf
import numpy as np

model = tf.keras.models.load_model("pneumonia_model.keras")

def classify(image):
    if image is None:
        raise gr.Error("Please upload an image.")

    image = image.convert("L").resize((128, 128))
    image = np.array(image, dtype="float32") / 255.0
    p = float(model.predict(image.reshape(1,128,128,1), verbose=0)[0][0])
    return {"Normal": 1-p, "Pneumonia": p}

gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil", label="Upload Chest X-Ray"),
    outputs=gr.Label(num_top_classes=2),
    title="Pneumonia Classification System",
    description="For academic and research use only. Not a medical diagnostic tool.",
    submit_btn="Classify Image",
    clear_btn="Reset"
).launch()
