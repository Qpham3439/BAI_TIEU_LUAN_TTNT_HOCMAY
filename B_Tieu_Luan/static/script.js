const input = document.getElementById("fileInput");
const preview = document.getElementById("preview");
const form = document.querySelector("form");

// preview ảnh
input.addEventListener("change", function () {

    const file = this.files[0];

    if (file) {
        preview.src = URL.createObjectURL(file);
    }

});

// kiểm tra khi submit
form.addEventListener("submit", function (e) {

    if (input.files.length === 0) {

        e.preventDefault();

        alert("⚠️ Vui lòng chọn ảnh trước khi dự đoán!");

    }

});