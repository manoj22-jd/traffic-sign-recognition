# Traffic Sign Recognition AI

A CNN-based traffic sign image classification project built with **Python, TensorFlow/Keras, and Streamlit**. The application allows a user to upload a traffic sign image and receive a predicted class with confidence information.

> **Project scope:** This project performs image classification. It does not draw bounding boxes or detect multiple traffic signs in a scene. The current dataset/model scope is the **German Traffic Sign Recognition Benchmark (GTSRB)**, not an Indian traffic-sign dataset.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Dataset](#dataset)
- [Model and Evaluation](#model-and-evaluation)
- [Trust Lab](#trust-lab)
- [Application Pages](#application-pages)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Run the Application](#run-the-application)
- [How to Use](#how-to-use)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Academic Project Information](#academic-project-information)

## Overview

Traffic Sign Recognition AI is an academic mini project that classifies traffic-sign images into the supported GTSRB classes. It uses a Convolutional Neural Network (CNN) implemented with TensorFlow/Keras. A Streamlit interface provides a simple way to upload an image and view the model's prediction.

The project also includes a Trust Lab workflow for examining confidence calibration and model behaviour under image corruption.

## Features

- Upload a traffic-sign image for classification.
- Display the predicted traffic-sign class.
- Display model confidence information.
- Use a CNN model built with TensorFlow/Keras.
- Streamlit-based web interface.
- Model information and project/team information pages.
- Confidence calibration and ACCEPT/ABSTAIN decision support in the Trust Lab workflow.
- Corruption testing and degradation-curve analysis, where the relevant experiment assets and scripts are included in the project.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Machine learning framework | TensorFlow / Keras |
| Model type | Convolutional Neural Network (CNN) |
| User interface | Streamlit |
| Dataset | German Traffic Sign Recognition Benchmark (GTSRB) |

## Dataset

The project uses the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset.

GTSRB contains labelled images of German traffic signs. The model is trained to classify images into the classes represented in the dataset and label mapping used by this project.

**Important:** The model should not be described as an Indian traffic-sign recognition model unless it is retrained and evaluated on an appropriate Indian traffic-sign dataset.

## Model and Evaluation

The classifier is based on a Convolutional Neural Network (CNN). The application preprocesses an uploaded image and passes it to the trained model to obtain class scores and a predicted label.

### Calibration experiment

The project notes report the following temperature-scaling experiment:

| Metric | Reported value |
|---|---:|
| Temperature (T) | 0.4884 |
| Validation ECE before calibration | 0.0072 |
| Validation ECE after calibration | 0.0010 |

Temperature scaling reduced the reported validation Expected Calibration Error (ECE) from **0.0072 to 0.0010** in that experiment.

**Evaluation caveat:** The reported validation split was created from the training data. Similar or near-duplicate images of the same physical sign may therefore appear across the split. This can make validation results optimistic. A track-wise or source-group-wise split, followed by retraining and reevaluation, is a recommended next step.

## Trust Lab

The Trust Lab work focuses on how confidently the model makes predictions and how its behaviour changes when image quality is degraded.

Reported concepts include:

- **Temperature scaling:** adjusts confidence scores to improve calibration.
- **ECE (Expected Calibration Error):** measures the difference between predicted confidence and observed accuracy across confidence groups.
- **ACCEPT / ABSTAIN:** supports withholding a prediction when confidence does not meet the configured acceptance condition.
- **Corruption testing:** examines model behaviour on altered or degraded images.
- **Degradation curves:** summarize performance as corruption severity changes.

Use the experiment outputs and scripts present in the repository for the exact tested corruption types, severity levels, and plots.

## Application Pages

The Streamlit application is organized into these pages:

- **Home:** project landing page.
- **Image Recognition:** upload an image and view the classification result.
- **Model Information:** information about the trained model.
- **About Team:** project/team information.

The project files referenced by the application include:

- `app.py`
- `ui.py`
- `predict.py`
- `sign_labels.py`
- `pages/1_Image_Recognition.py`
- `pages/2_Model_Information.py`
- `pages/3_About_Team.py`

## Project Structure

The following is a high-level structure based on the project files described for this application. Your local repository may contain additional files, datasets, model weights, notebooks, or experiment outputs.

```text
traffic-sign-recognition2/
│
├── app.py
├── ui.py
├── predict.py
├── sign_labels.py
├── pages/
│   ├── 1_Image_Recognition.py
│   ├── 2_Model_Information.py
│   └── 3_About_Team.py
│
├── requirements.txt
├── README.md
└── [model files, dataset files, and experiment assets, if included]
```

Check the actual repository before adding any extra filenames to this tree.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/manoj22-jd/traffic-sign-recognition2.git
cd traffic-sign-recognition2
```

### 2. Create a virtual environment

On Windows PowerShell:

```powershell
py -3.12 -m venv venv
```

### 3. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use Command Prompt instead:

```cmd
venv\Scripts\activate.bat
```

### 4. Install dependencies

If the repository contains `requirements.txt`, run:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If dependency installation fails, check the Python and TensorFlow versions specified by the project before changing package versions.

## Run the Application

From the project root directory, with the virtual environment activated, run:

```powershell
streamlit run app.py
```

Streamlit will print a local URL in the terminal. Open that URL in your browser.

## How to Use

1. Start the Streamlit application.
2. Open the **Image Recognition** page.
3. Upload a supported traffic-sign image.
4. Wait for the model to process the image.
5. Review the predicted class and the confidence information shown by the application.

For meaningful results, use a clear image that resembles the dataset's traffic-sign images.

## Limitations

- The current implementation is an **image classifier**, not a full object-detection system.
- It does not currently provide bounding boxes for traffic signs.
- The model is based on GTSRB and should not be assumed to recognize Indian traffic signs reliably.
- The current application scope is image upload/classification; webcam-based real-time recognition is not included in the described scope.
- Performance can be affected by blur, lighting, angle, occlusion, image quality, and signs that differ from the training dataset.
- The validation results may be optimistic because the reported split may contain related or near-duplicate images across training and validation data.

## Future Improvements

- Evaluate with a track-wise or source-group-wise split to reduce near-duplicate data leakage.
- Retrain and report results using a clearly documented independent test set.
- Add an object-detection model if bounding-box localization or multiple-sign detection is required.
- Collect and evaluate on an appropriate Indian traffic-sign dataset before claiming Indian-road support.
- Add webcam or video inference only after implementing and testing that functionality.
- Improve robustness testing across lighting, blur, weather, occlusion, and other real-world conditions.
- Document exact dataset preparation, training settings, model files, and reproducible evaluation commands.

## Academic Project Information

**Project Title:** Traffic Sign Recognition AI  
**Domain:** Computer Vision and Intelligent Transportation  
**Primary Tools:** Python and TensorFlow  
**Interface:** Streamlit  
**Dataset:** German Traffic Sign Recognition Benchmark (GTSRB)  
**Model:** Convolutional Neural Network (CNN)

### Student / Team Details

Replace the placeholders below with your actual academic details:

- **Student Name:** [Your Name]
- **USN / Roll Number:** [Your USN or Roll Number]
- **Department:** [Department Name]
- **College:** [College Name]
- **Guide:** [Guide Name]
- **Academic Year:** [Academic Year]

## Acknowledgements

This project uses the German Traffic Sign Recognition Benchmark (GTSRB) as its dataset source. Please retain the dataset's original terms of use and cite the dataset appropriately in your academic report and presentation.

---

**Note:** This README describes the project scope and experiment values supplied for this project. Before submission, verify that every listed page, script, dependency, model artifact, and experiment output is present in the GitHub repository and update this document if the repository has changed.
