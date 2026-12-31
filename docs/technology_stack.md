
# Technology Stack
## AI-Powered Indian Sign Language Banking Assistant

## 1. Development Environment

| Component | Selected Technology | Verified Version |
|---|---|---|
| Programming Language | Python | 3.11.0 |
| Package Manager | pip | Installed |
| Virtual Environment | venv | Active |
| Version Control | Git | Installed |
| Repository Hosting | GitHub | Configured |

## 2. Core Technologies

| Component | Technology | Purpose |
|---|---|---|
| Web Application | Streamlit | Build the interactive web interface |
| Video Capture | OpenCV | Capture and process webcam frames |
| Hand Landmark Detection | MediaPipe | Extract hand landmarks |
| Numerical Processing | NumPy | Numerical operations |
| Data Management | Pandas | Dataset processing |
| Scientific Computing | SciPy | Signal and numerical processing |
| Deep Learning | PyTorch | Build and train sequence models |
| Baseline Machine Learning | Scikit-learn | Baseline models and evaluation |
| Speech Output | Text-to-Speech | Convert recognised text into speech |
| Video Playback | Streamlit | Display ISL video clips |

## 3. Deep Learning Architecture

PyTorch will be used to implement and experiment with:

- Long Short-Term Memory (LSTM)
- Gated Recurrent Unit (GRU)

These models will process temporal sequences of hand landmarks to recognise selected ISL signs.

The final model will be selected based on validation performance and computational efficiency.

## 4. Computer Vision Pipeline

1. Capture webcam frames using OpenCV.
2. Extract hand landmarks using MediaPipe.
3. Represent detected hands using numerical coordinates.
4. Process and validate landmark sequences.
5. Prepare sequences for recognition model input.

Expected landmark representation:

- 2 hand slots
- 21 landmarks per hand
- 3 coordinates per landmark

## 5. Banking NLP

The banking NLP module will:

- Identify supported banking intents.
- Extract relevant entities such as monetary amounts.
- Map supported concepts to the ISL vocabulary.
- Handle unsupported words and phrases.

A lightweight Python-based NLP approach will be implemented initially. Additional NLP libraries will be introduced only if required.

## 6. Model Evaluation

Scikit-learn will be used to calculate:

- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion Matrix

Additional evaluation will include prediction confidence and inference time.

## 7. Visualization and Analysis

| Library | Purpose |
|---|---|
| Matplotlib | Visualize model results |
| Seaborn | Confusion matrix and statistical plots |
| SciPy | Scientific and numerical operations |

## 8. Verified Environment

The following libraries were successfully imported in the project virtual environment:

| Library | Verified Version |
|---|---|
| PyTorch | 2.16.0+cpu |
| OpenCV | 5.1.0 |
| MediaPipe | 1.5.0 |
| Streamlit | 1.69.0 |
| Scikit-learn | 1.9.1 |
| Pandas | 3.1.2 |
| NumPy | 2.4.6 |
| SciPy | 1.17.1 |
| Matplotlib | 3.11.2 |
| Seaborn | 0.13.2 |
| h5py | 3.16.0 |

## 9. Hardware Considerations

The current PyTorch installation uses CPU execution.

Initial model development and testing will use CPU resources.

GPU acceleration may be considered later depending on model complexity and training performance.

## 10. Technology Selection Rationale

The selected technologies provide:

- Python-based development.
- Hand landmark extraction for sign recognition.
- Temporal sequence modelling.
- Flexible experimentation with deep learning.
- Interactive web application development.
- Model evaluation and visualization.
- Integration of both communication directions.
