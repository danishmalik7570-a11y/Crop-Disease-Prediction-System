import os
import json
import numpy as np
from django.shortcuts import render
from django.conf import settings
from django.core.files.storage import FileSystemStorage

_model = None
_class_names = None

def _get_model_and_classes():
    global _model, _class_names
    if _model is not None and _class_names is not None:
        return _model, _class_names

    import tensorflow as tf
    from huggingface_hub import hf_hub_download

    model_path = os.path.join(settings.BASE_DIR, 'model', 'crop_model.keras')
    class_path = os.path.join(settings.BASE_DIR, 'model', 'class_names.json')

    if not os.path.exists(model_path) or not os.path.exists(class_path):
        os.makedirs(os.path.join(settings.BASE_DIR, 'model'), exist_ok=True)
        print("Downloading model from Hugging Face...")
        model_path = hf_hub_download(
            repo_id=settings.HF_MODEL_REPO,
            filename="crop_model.keras",
            local_dir=os.path.join(settings.BASE_DIR, 'model'),
            token=settings.HF_TOKEN
        )
        class_path = hf_hub_download(
            repo_id=settings.HF_MODEL_REPO,
            filename="class_names.json",
            local_dir=os.path.join(settings.BASE_DIR, 'model'),
            token=settings.HF_TOKEN
        )
        print("Model downloaded!")

    _model = tf.keras.models.load_model(model_path)
    with open(class_path, 'r') as f:
        _class_names = json.load(f)

    return _model, _class_names


def predict_disease(image_path):
    from PIL import Image

    model, class_names = _get_model_and_classes()

    if model is None:
        return 'Unknown', 'Model Error', 0.0

    # Image preprocessing — bilkul Colab jaise
    img = Image.open(image_path).convert('RGB')
    img = img.resize((224, 224))
    img_array = np.array(img, dtype=np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    predicted_index = np.argmax(predictions[0])
    confidence = round(float(predictions[0][predicted_index]) * 100, 2)
    predicted_class = class_names[predicted_index]

    parts = predicted_class.split('___')
    plant = parts[0].replace('_', ' ')
    disease = parts[1].replace('_', ' ') if len(parts) > 1 else 'Unknown'

    return plant, disease, confidence


def home(request):
    context = {}
    if request.method == 'POST' and request.FILES.get('image'):
        try:
            image = request.FILES['image']
            fs = FileSystemStorage()
            filename = fs.save(image.name, image)
            image_url = fs.url(filename)
            image_path = fs.path(filename)

            plant, disease, confidence = predict_disease(image_path)

            context = {
                'image_url': image_url,
                'plant': plant,
                'disease': disease,
                'confidence': confidence,
                'is_healthy': 'healthy' in disease.lower(),
            }
        except Exception as e:
            context = {
                'error': f'Error: {str(e)}',
                'prediction_error': True
            }

    return render(request, 'prediction/home.html', context)