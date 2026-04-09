# 🌿 Crop Disease Prediction System

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![Django 5.0+](https://img.shields.io/badge/django-5.0+-092e20.svg)](https://www.djangoproject.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13+-FF6F00.svg)](https://tensorflow.org)
[![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97-Hugging%20Face-yellow.svg)](https://huggingface.co/)

An intelligent web-based solution for early detection of crop diseases using Deep Learning and Django. Empowering farmers with instant, accurate diagnostics.

---

## 🚀 Vision
Our mission is to bridge the gap between advanced AI technology and agriculture, providing a robust, user-friendly tool to minimize crop loss and improve global food security.

## ✨ Key Features
- 📸 **Instant Image Analysis**: Upload leaf images and get results in seconds.
- 🧠 **AI-Powered Diagnostics**: Utilizes state-of-the-art CNN models for high accuracy.
- 🌍 **Cloud-Integrated**: Automatic model deployment and updates via Hugging Face.
- 📱 **Responsive Design**: Fully functional on desktop and mobile browsers.
- 📊 **Confidence Scores**: Detailed analysis with probability metrics for each prediction.

---

## 🛠️ Tech Stack
| Component | Technology |
| :--- | :--- |
| **Backend** | Python 3.11, Django |
| **Deep Learning** | TensorFlow, Keras |
| **Model Hub** | Hugging Face |
| **Image Processing** | Pillow, NumPy |
| **Frontend** | HTML5, CSS3, JavaScript |

---

## 📥 Installation

### 1. Prerequisites
Ensure you have **Python 3.11** installed. TensorFlow is currently most stable on this version.
> [!IMPORTANT]
> TensorFlow does not yet support Python 3.14. Please use Python 3.11.

### 2. Setup Environment
```bash
# Clone the repository
git clone https://github.com/your-username/crop_disease_prediction.git
cd crop_disease_prediction

# Create a virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ⚙️ How to Run & Check

### 🧪 Configuration Check
Verify your environment is ready:
1. **Python Version**: `python --version` (Should be 3.11.x)
2. **Requirements**: `pip list` (Check for Django, TensorFlow, etc.)

### 🚀 Launch Application
```bash
# Apply migrations
python manage.py migrate

# Start the server
python manage.py runserver
```
Visit the app at: [**http://127.0.0.1:8000/**](http://127.0.0.1:8000/)

---

## 🧠 Model Integration
The system is designed for ease of use. On the first run, the deep learning model is fetched directly from **Hugging Face**.
- Update the `HF_MODEL_REPO` in `settings.py` with your repository name.
- Ensure you have a stable internet connection for the initial download.

---

## 🛠️ Troubleshooting
- **Memory Errors**: Ensure your machine has at least 8GB RAM for model inference.
- **Model Loading**: If the download fails, check your Hugging Face credentials/token if the repo is private.
- **Dependency Issues**: Re-install using `pip install --no-cache-dir -r requirements.txt`.

---

## 🤝 Contributing
Contributions are what make the open-source community such an amazing place to learn, inspire, and create.
1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Developed By
**Muhammad Danish**  
*AI Enthusiast & Developer*

---

<p align="center">Made with ❤️ for Sustainable Agriculture</p>

