from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()

def add_slide(title, content, notes=""):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    title_tf = slide.shapes.title.text_frame
    title_tf.paragraphs[0].font.bold = True
    title_tf.paragraphs[0].font.color.rgb = RGBColor(0, 51, 102)

    tf = slide.placeholders[1].text_frame
    tf.text = content[0]
    for paragraph in content[1:]:
        p = tf.add_paragraph()
        p.text = paragraph
        p.level = 1
    slide.notes_slide.notes_text_frame.text = notes

# 1. Title Slide (UPDATED WITH YOUR TEAM DETAILS)
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Traffic Sign Recognition System (Trust Lab)"
slide.placeholders[1].text = (
    "An Honest AI for Autonomous Driving\n\n"
    "VTU 5th Semester CSE Mini Project\n\n"
    "Team Members:\n"
    "Hari Krishna (3LA24CS039)\n"
    "Deepak (3LA24CS033)\n"
    "Harshvardhan (3LA24CS040)\n"
    "Manoj (3LA24CS053)\n\n"
    "Guide: Prof. Saba Ayaan, Assistant Professor, CSE\n"
    "Lingaraj Appa Engineering College, Bidar"
)
slide.notes_slide.notes_text_frame.text = "Good morning, respected panel. We are the team from Lingaraj Appa Engineering College presenting our mini-project, the Trust Lab."

# 2. Introduction
add_slide("Introduction", [
    "Traffic sign recognition is a critical component of Advanced Driver Assistance Systems (ADAS).",
    "Convolutional Neural Networks (CNNs) are the standard for image classification.",
    "However, a CNN's confidence score is not automatically reliable.",
    "Our project builds a 'Trust Lab' that calibrates confidence and abstains from guessing when unsure."
], "ADAS systems rely on accurate sign recognition. Standard CNNs are good at this, but they don't know when they are wrong.")

# 3. Problem Statement
add_slide("Problem Statement", [
    "A model can be wrong while still reporting high confidence.",
    "In self-driving cars, a confident lie is a massive safety risk.",
    "We need an AI that knows its own limits.",
    "Solution: Implement Calibration, Abstention, and Robustness testing."
], "If an AI is 99% confident but wrong, a car might accelerate into a wall. We need the AI to say 'I don't know'.")

# 4. Literature Survey
add_slide("Literature Survey", [
    "Standard GTSRB Solutions: High accuracy (98%+) but no confidence calibration.",
    "Temperature Scaling (Guo et al., 2017): A method to calibrate neural network confidence.",
    "Selective Classification: Using abstention mechanisms to reduce error rates in critical systems.",
    "Our project bridges the gap by combining all three into a single web application."
], "Many papers solve the dataset but ignore safety. We looked at Temperature Scaling and Selective Classification to build our Trust Lab.")

# 5. System Architecture
add_slide("System Architecture", [
    "Input: User uploads image via Streamlit UI.",
    "Preprocessing: OpenCV resizes to 32x32 and normalizes.",
    "Model: Keras CNN predicts class probabilities.",
    "Trust Lab Layer: Applies Temperature Scaling and checks Abstention Threshold.",
    "Output: Displays ACCEPT/ABSTAIN badge, Top-3 classes, and Degradation Curves."
], "Here is the flow. The image goes through the CNN, and then the Trust Lab layer decides whether to accept or abstain.")

# 6. Dataset & Preprocessing
add_slide("Dataset & Preprocessing", [
    "Dataset: German Traffic Sign Recognition Benchmark (GTSRB).",
    "Classes: 43 (Speed limits, Stop, Yield, etc.).",
    "Training Images: ~39,000. Test Images: 12,630.",
    "Preprocessing: Resized to 32x32 pixels, RGB, scaled to [0, 1]."
], "We used the standard GTSRB dataset. Preprocessing was kept minimal to test the model's raw robustness.")

# 7. CNN Model Performance
add_slide("CNN Model Performance", [
    "Test Accuracy: 95.76% (Measured on 12,630 images).",
    "Macro F1 Score: 0.940.",
    "Weakest class: Pedestrians (recall 0.483).",
    "Honesty Rule: We do not claim 100% perfection. We report exactly what we measured."
], "Our model is 95.76% accurate. But accuracy isn't enough. Let's look at the Trust Lab features.")

# 8. Feature 1 - Calibration (Temperature Scaling)
add_slide("Feature 1 - Calibration", [
    "Finding: Our raw model was slightly under-confident on validation data (T < 1).",
    "Solution: Temperature Scaling (T = 0.4884).",
    "Expected Calibration Error (ECE) Before: 0.0072",
    "Expected Calibration Error (ECE) After: 0.0010",
    "Result: Validation confidence matches accuracy more closely (optimistic split)."
], "We applied Temperature Scaling to smooth out the probabilities. ECE dropped significantly, making the confidence scores mathematically honest.")

# 9. Feature 2 - Abstention (The Badge)
add_slide("Feature 2 - Abstention", [
    "If calibrated confidence is below a strict threshold, the model REFUSES to guess.",
    "Example: Model predicts 'Deer crossing' with 92.59% confidence.",
    "Because 92% isn't safe enough, it shows a red ABSTAIN badge.",
    "[INSERT DEER SIGN SCREENSHOT HERE]"
], "This is the core of our project. The model is 92% sure, but that's not safe enough for a car. So it abstains.")

# 10. Feature 3 - Robustness (Degradation Curves)
add_slide("Feature 3 - Robustness", [
    "Tested 6 corruptions: Fog, Glare, Blur, Rain, Occlusion, JPEG.",
    "Severity levels: 0 to 5.",
    "Findings: JPEG has minimal impact, but Glare drops accuracy to 28%.",
    "[INSERT DEGRADATION CURVES SCREENSHOT HERE]"
], "We built a corruption engine. As you can see, glare destroys the model's accuracy, proving it needs more training data for bad weather.")

# 11. Evaluation & Results
add_slide("Evaluation & Results", [
    "Built automated evaluation scripts (eval_m1.py).",
    "Detected 8 identical images between Train and Test sets (Data Leakage).",
    "Generated dynamic JSON artifacts for the Streamlit app.",
    "The app reads metrics from the evaluation result files."
], "We didn't just trust our numbers. We wrote scripts to check for data leakage. We found 8 leaked images, which we documented honestly.")

# 12. Honest Limitations
add_slide("Honest Limitations", [
    "Data Leakage: 8 images leaked between splits.",
    "Validation Split: Calibration was fit on a training-derived split (slightly optimistic).",
    "Closed Set: Only knows 43 German signs. Does not know Indian signs.",
    "Corruptions: Applied to 32x32 inputs, not high-res images."
], "Following the Trust Lab rules, we documented every limitation. No AI is perfect, and we don't claim ours is.")

# 13. Future Scope
add_slide("Future Scope", [
    "Train on Indian Traffic Signs (mixed dataset).",
    "Implement live webcam/video detection with real-time abstention.",
    "Expand the corruption engine to include adversarial attacks.",
    "Deploy on edge devices (Raspberry Pi) for real-world testing."
], "In the future, we want to add Indian signs, real-time video, and test it on edge devices like a Raspberry Pi.")

# 14. Conclusion & Thank You
add_slide("Conclusion & Thank You", [
    "Built a robust CNN Traffic Sign classifier (95.76% accuracy).",
    "Implemented calibration of confidence scores.",
    "Implemented abstention to reduce misclassifications among accepted images.",
    "GitHub: github.com/manoj22-jd/traffic-sign-recognition2",
    "Thank You! Questions?"
], "To conclude, we built a system that doesn't just classify—it knows its own limits. Thank you, and we are happy to answer your questions.")

prs.save('Trust_Lab_Presentation.pptx')
print("14-Slide PPT generated successfully! Check the folder.")