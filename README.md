<div align="center">

# 🚦 TRAFFICVISION AI
### Traffic Sign Recognition System

**An AI-powered traffic sign image classification project built with Python, TensorFlow/Keras, and Streamlit.**

<p>
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TensorFlow-Keras-orange?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow">
  <img src="https://img.shields.io/badge/Interface-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Domain-Computer%20Vision-purple?style=for-the-badge" alt="Computer Vision">
</p>

<p>
  <img src="https://img.shields.io/badge/Dataset-GTSRB-00599C?style=flat-square" alt="GTSRB">
  <img src="https://img.shields.io/badge/Model-CNN-success?style=flat-square" alt="CNN">
  <img src="https://img.shields.io/badge/Platform-Web%20App-informational?style=flat-square" alt="Web App">
  <img src="https://img.shields.io/badge/Project-Academic%20Mini%20Project-lightgrey?style=flat-square" alt="Academic Project">
</p>

**[Overview](#-overview) · [Features](#-key-features) · [Installation](#-installation) · [Usage](#-how-to-use) · [Model](#-model--evaluation) · [Limitations](#-limitations)**

</div>

---

<div align="center">
  <img src="https://profile-readme-generator.com/assets/snake.svg" alt="Snake animation" />
</div>

## 📌 Overview

TrafficVision AI is a computer-vision mini project that classifies traffic-sign images using a Convolutional Neural Network (CNN). Users can upload a traffic-sign image through a Streamlit web interface and view the predicted class and confidence information.

The project uses the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset and TensorFlow/Keras for model development.

> **Project scope:** This implementation performs image classification. It does not currently detect multiple signs in a scene or draw bounding boxes.

## ✨ Key Features

- 🖼️ **Image Recognition** — upload a traffic-sign image for classification.
- 🧠 **CNN Model** — deep-learning model built with TensorFlow/Keras.
- 📊 **Prediction Confidence** — view confidence information with the predicted class.
- 🧪 **Trust Lab Experiments** — calibration and robustness-analysis workflow.
- ⚖️ **ACCEPT / ABSTAIN** — confidence-based decision behaviour.
- 🌐 **Streamlit Interface** — simple browser-based application.
- 📚 **Model Information** — view information about the model.
- 👥 **About Team** — project and team information page.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow / Keras | Deep-learning model |
| CNN | Traffic-sign image classification |
| Streamlit | Web application interface |
| GTSRB | Traffic-sign image dataset |

## 🧠 Model & Evaluation

The project uses a Convolutional Neural Network (CNN) to classify traffic-sign images into the supported GTSRB classes.

### Calibration experiment

The project experiment notes report the following temperature-scaling results:

| Metric | Reported result |
|---|---:|
| Temperature (T) | `0.4884` |
| Validation ECE before calibration | `0.0072` |
| Validation ECE after calibration | `0.0010` |

Temperature scaling reduced the reported validation Expected Calibration Error (ECE) from `0.0072` to `0.0010`.

**Evaluation note:** The reported validation split was created from training data. Similar or near-duplicate images of the same physical sign may occur across the split, so the result may be optimistic. A track-wise or source-group-wise split and a fresh evaluation are recommended.

## 🧪 Trust Lab

The Trust Lab workflow explores model confidence and performance under image degradation.

- **Temperature scaling:** adjusts confidence scores for calibration.
- **ECE:** measures the gap between confidence and observed accuracy.
- **ACCEPT / ABSTAIN:** supports withholding a prediction when it does not meet the configured confidence condition.
- **Corruption testing:** examines predictions on altered images.
- **Degradation curves:** show how performance changes as corruption severity increases.

Refer to the experiment scripts and outputs in the repository for the exact corruption settings and results.

## 📂 Application Pages

The Streamlit application includes these pages:

| Page / File | Purpose |
|---|---|
| `app.py` | Main application entry point |
| `ui.py` | User-interface components |
| `predict.py` | Prediction workflow |
| `sign_labels.py` | Traffic-sign label mapping |
| `pages/1_Image_Recognition.py` | Image upload and recognition |
| `pages/2_Model_Information.py` | Model information |
| `pages/3_About_Team.py` | Project/team information |

## 📁 Project Structure

```text
traffic-sign-recognition2/
│
├── app.py
├── ui.py
├── predict.py
├── sign_labels.py
│
├── pages/
│   ├── 1_Image_Recognition.py
│   ├── 2_Model_Information.py
│   └── 3_About_Team.py
│
├── requirements.txt
├── README.md
│
└── [model weights, dataset and experiment assets, if included]
```

This is a high-level structure. Keep only files and folders that actually exist in your GitHub repository; add any additional training scripts, notebooks, datasets, or model files after checking the repository.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/manoj22-jd/traffic-sign-recognition2.git
cd traffic-sign-recognition2
```

### 2. Create a virtual environment

For Windows PowerShell:

```powershell
py -3.12 -m venv venv
```

### 3. Activate the environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, use Command Prompt:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

If `requirements.txt` is present in the repository:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## ▶️ Run the Application

From the project root directory, with the virtual environment activated:

```powershell
streamlit run app.py
```

Open the local URL printed in your terminal by Streamlit.

## 🖥️ How to Use

1. Launch the Streamlit application.
2. Open the **Image Recognition** page.
3. Upload a supported traffic-sign image.
4. Wait for the model to process the image.
5. Review the predicted class and confidence information.

For better results, use a clear image similar to the images represented in the training dataset.

## ⚠️ Limitations

- This is an image-classification project, not an object-detection system.
- It does not currently provide bounding boxes or multi-sign localization.
- The model uses GTSRB, which contains German traffic-sign classes; it should not be presented as an Indian traffic-sign model.
- The described application supports image upload/classification; webcam-based real-time recognition is not part of the current scope.
- Blur, lighting, viewing angle, occlusion, and out-of-dataset signs can affect predictions.
- The reported validation metrics may be optimistic because of the validation-split limitation described above.

## 🚀 Future Improvements

- Create a track-wise or source-group-wise validation split and retrain the model.
- Evaluate on a clearly separated test set.
- Add object detection if localization and multiple-sign detection are required.
- Train and evaluate on an appropriate Indian traffic-sign dataset before claiming Indian-road support.
- Add webcam/video inference after implementing and testing it.
- Expand robustness testing for lighting, blur, weather, and occlusion.
- Document reproducible training and evaluation steps.

## 🎓 Academic Project Details

| Field | Details |
|---|---|
| Project Title | Traffic Sign Recognition AI |
| Domain | Computer Vision & Intelligent Transportation |
| Primary Tools | Python, TensorFlow/Keras |
| Interface | Streamlit |
| Dataset | German Traffic Sign Recognition Benchmark (GTSRB) |
| Model | Convolutional Neural Network (CNN) |

### Project Team

Update these placeholders with your actual information.

- **Student Name:** Your Name
- **USN / Roll Number:** Your USN / Roll Number
- **Department:** Your Department
- **College:** Your College
- **Project Guide:** Guide Name
- **Academic Year:** Academic Year

## 🙏 Acknowledgement

This project uses the German Traffic Sign Recognition Benchmark (GTSRB). Please follow the dataset's terms of use and cite the dataset appropriately in your project report and presentation.

---

<div align="center">

**TRAFFICVISION AI**  
*Computer Vision • Deep Learning • Traffic Sign Classification*

</div>
