from flask import Flask, render_template, request
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

app = Flask(__name__)

model = load_model("dog_cat_model.h5")

@app.route("/", methods=["GET","POST"])
def index():

    result = None
    confidence = None
    img_path = None

    if request.method == "POST":

        file = request.files.get("file")

        if file is None or file.filename == "":
            return render_template("index.html", error="Vui lòng chọn ảnh!")

        img_path = "static/upload.jpg"
        file.save(img_path)

        img = image.load_img(img_path, target_size=(224,224))
        img = image.img_to_array(img)/255.0
        img = np.expand_dims(img, axis=0)

        pred = model.predict(img)[0][0]

        if pred > 0.5:
            result = "Đây là con chó."
            confidence = pred * 100
        else:
            result = "Đây là con mèo."
            confidence = (1 - pred) * 100

    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        img_path=img_path
    )

if __name__ == "__main__":
    app.run(debug=True)