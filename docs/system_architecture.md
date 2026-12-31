
# System Architecture
## AI-Powered Indian Sign Language Banking Assistant

## 1. Architecture Overview

The system follows a modular, bidirectional architecture with two primary communication pathways:

- ISL to Text and Speech
- Text to ISL Video

Both pathways are integrated through a Streamlit-based web application.

## 2. High-Level Architecture Diagram

```mermaid
flowchart TD
    A[Streamlit Web Application]

    A --> B[ISL to Text and Speech]
    A --> C[Text to ISL Video]

    B --> D[Webcam Input]
    D --> E[OpenCV Frame Capture]
    E --> F[MediaPipe Hand Landmarks]
    F --> G[Landmark Preprocessing]
    G --> H[Sequence Recognition Model]
    H --> I[Confidence Evaluation]
    I --> J[Recognised Text]
    J --> K[Text-to-Speech]

    C --> L[Employee Text Input]
    L --> M[Banking NLP]
    M --> N[Intent and Entity Extraction]
    N --> O[Dialogue Manager]
    O --> P[ISL Vocabulary Mapping]
    P --> Q[Validated ISL Video Retrieval]
    Q --> R[ISL Video Output]
```

## 3. Module Description

### 3.1 Web Application Module

Technology: Streamlit

Responsibilities:
- Provide the user interface.
- Capture webcam input.
- Accept employee text input.
- Display recognised text.
- Display ISL video clips.
- Provide speech output.

### 3.2 Computer Vision Module

Technologies: OpenCV and MediaPipe

Responsibilities:
- Capture video frames.
- Process webcam frames.
- Extract hand landmarks.
- Represent hand movements as numerical coordinates.

Expected landmark structure:
- 2 hand slots
- 21 landmarks per hand
- 3 coordinates per landmark (x, y, z)

### 3.3 Preprocessing Module

Responsibilities:
- Load landmark sequences.
- Handle missing or invalid frames.
- Standardise sequence lengths.
- Prepare data for model training and inference.

### 3.4 ISL Recognition Module

Candidate models:
- LSTM
- GRU

Responsibilities:
- Learn temporal patterns from landmark sequences.
- Predict the corresponding sign class.
- Produce class probabilities for confidence evaluation.

### 3.5 Confidence Evaluation Module

Responsibilities:
- Evaluate prediction confidence.
- Accept sufficiently confident predictions.
- Reject uncertain predictions.
- Request repetition or clarification when necessary.

The confidence threshold will be selected through validation experiments.

### 3.6 Banking NLP Module

Responsibilities:
- Process employee text.
- Identify banking-related intents.
- Extract relevant entities such as amounts and account enquiry terms.
- Convert messages into supported ISL vocabulary units.

### 3.7 Dialogue Management Module

Responsibilities:
- Maintain the current interaction context.
- Identify missing information.
- Request clarification.
- Coordinate banking assistance responses.

### 3.8 Text-to-ISL Video Module

Responsibilities:
- Map supported text concepts to validated ISL video clips.
- Retrieve corresponding videos.
- Display videos in the application.

Unknown concepts should trigger a clear unsupported-vocabulary response rather than an invented sign.

## 4. Communication Workflow

### Direction A: ISL to Text and Speech

1. User performs an ISL sign.
2. Webcam captures the movement.
3. OpenCV processes video frames.
4. MediaPipe extracts hand landmarks.
5. Preprocessing prepares the sequence.
6. Recognition model predicts a sign.
7. Confidence module evaluates the prediction.
8. Recognised text is displayed.
9. Text-to-Speech generates audio.

### Direction B: Text to ISL Video

1. Banking employee enters text.
2. Banking NLP identifies the intent and relevant concepts.
3. Dialogue manager checks whether clarification is required.
4. Text is mapped to supported ISL vocabulary.
5. Corresponding validated video clips are retrieved.
6. Videos are displayed to the ISL user.

## 5. Data Flow

### Training Data Flow

HDF5 Dataset
-> Landmark Extraction
-> Data Validation
-> Preprocessing
-> Train / Validation Split
-> Model Training
-> Model Evaluation
-> Saved Recognition Model

### Inference Data Flow

Webcam
-> MediaPipe
-> Preprocessing
-> Trained Model
-> Confidence Evaluation
-> Text Output

## 6. Technology Stack

| Layer | Technology |
|---|---|
| Programming | Python 3.11 |
| Web Interface | Streamlit |
| Video Processing | OpenCV |
| Landmark Detection | MediaPipe |
| Data Processing | NumPy, Pandas |
| Baseline Model | Scikit-learn |
| Sequence Model | LSTM / GRU |
| Deep Learning | To be finalised |
| Speech | Text-to-Speech |
| Version Control | Git and GitHub |

## 7. Security and Limitations

- No real banking transactions will be performed.
- No PINs or OTPs will be collected.
- Sensitive banking credentials will not be stored.
- Unsupported signs will not be presented as verified translations.
- Recognition results may vary across signers and recording conditions.
- The prototype will support a limited, validated vocabulary.

## 8. Expected Outcome

A modular web application capable of supporting bidirectional communication between ISL users and banking personnel using selected banking-related signs.
