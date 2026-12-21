# Traffic Sign Recognition System (Trust Lab)

**VTU 5th Semester CSE Mini Project**



## Abstract

A CNN's confidence score is not automatically reliable, and a wrong prediction with high confidence is a safety risk. This project presents a "Trust Lab" built with Python, TensorFlow/Keras, and Streamlit. Using the GTSRB dataset, a CNN achieved **95.76% accuracy** (n=12,630). To calibrate confidence, Temperature Scaling was implemented (T = 0.4884; T < 1 shows the raw model was slightly under-confident), reducing validation the Expected Calibration Error (ECE) from 0.0072 to 0.0010. An abstention mechanism allows the model to output an "ABSTAIN" decision when confidence falls below a threshold (0.9990). A corruption engine generates degradation curves to honestly visualize limitations against fog, glare, blur, rain, occlusion, and JPEG compression.



## Methodology

- **Dataset:** GTSRB (43 classes).

- **Preprocessing:** Resized to 32x32, RGB, normalized to [0, 1].

- **Model:** Keras CNN. Test accuracy: 95.76%. Macro F1: 0.940.

- **Calibration:** Temperature Scaling (T=0.4884) fit on a 20% validation split.

- **Abstention:** Threshold chosen to accept the top 95% most confident predictions.

- **Robustness:** 6 deterministic corruptions at severity levels 0-5 on a 500-image sample.



## Honest Limitations (Trust Lab Rules)

- **Data Leakage:** 8 of 12,630 test images were found to be byte-identical to train images.

- **Calibration Split:** Calibration was performed on a split derived from the training data, making it slightly optimistic.

- **Corruption Domain:** Corruptions were applied to the 32x32 model inputs, not original high-res images.



## Known issue: validation split

Calibration split: validation images came from a random split of the training data, so near-identical frames of the same sign can be on both sides. Calibration results are optimistic; a track-wise split is future work.
