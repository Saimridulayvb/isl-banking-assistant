
# AI-Powered Indian Sign Language Banking Assistant

## 1. Project Overview

The AI-Powered Indian Sign Language Banking Assistant is a web-based application designed to improve communication between Indian Sign Language (ISL) users and banking personnel.

The system supports bidirectional communication:

1. ISL to Text and Speech.
2. Text to ISL Video.

The application focuses on banking-related communication and supports simulated banking assistance workflows.

## 2. Problem Statement

People who communicate using Indian Sign Language may experience communication barriers when accessing banking services.

Existing banking interfaces may not adequately support direct communication through ISL.

This project aims to develop an AI-powered solution that recognises selected ISL signs and translates banking-related text into corresponding ISL video representations.

## 3. Project Objectives

1. Develop an ISL recognition system using hand landmark sequences.
2. Convert recognised ISL signs into readable text.
3. Provide speech output for recognised text.
4. Convert banking-related text into corresponding ISL video clips.
5. Implement banking intent recognition and amount extraction.
6. Develop confidence-based prediction to handle uncertain signs.
7. Implement clarification and dialogue management.
8. Integrate all modules into a web-based application.

## 4. System Architecture

### Direction A: ISL to Text and Speech

Webcam Input
-> OpenCV Frame Capture
-> MediaPipe Hand Landmark Extraction
-> Landmark Preprocessing
-> Sequence Recognition Model
-> Confidence Evaluation
-> Text Conversion
-> Speech Output

### Direction B: Text to ISL Video

Employee Text Input
-> Banking NLP Processing
-> Intent and Entity Extraction
-> Dialogue Management
-> ISL Vocabulary Mapping
-> Validated ISL Video Retrieval
-> Video Display

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Computer Vision | OpenCV |
| Landmark Extraction | MediaPipe |
| Data Processing | NumPy, Pandas |
| Baseline ML | Scikit-learn |
| Sequence Recognition | LSTM / GRU |
| Deep Learning Framework | To be finalised |
| Web Interface | Streamlit |
| Speech Output | Text-to-Speech |
| Dataset | ISL500 / ISL-DATA |
| Version Control | Git and GitHub |

## 6. Five Banking Workflows

1. Account enquiry
2. Deposit enquiry
3. Withdrawal enquiry
4. Loan enquiry
5. Debit card assistance

All banking workflows will be simulated. No real transactions, PINs, OTPs or banking credentials will be processed.

## 7. Core Modules

1. Data Collection Module
2. Data Preprocessing Module
3. MediaPipe Landmark Extraction Module
4. ISL Recognition Module
5. Confidence Evaluation Module
6. Banking NLP Module
7. Dialogue Management Module
8. Text-to-ISL Video Mapping Module
9. Web Application Module

## 8. Expected Outcomes

- Recognition of selected banking-related ISL signs.
- Conversion of recognised signs into text.
- Speech output for recognised text.
- Text-to-ISL video translation using validated video clips.
- Banking intent and amount extraction.
- Confidence-based handling of uncertain predictions.
- A working web-based demonstration.

## 9. Project Scope and Limitations

The initial system will focus on a limited banking vocabulary.

The first target is 50 banking-related concepts, subject to dataset availability and validation.

Recognition performance will depend on the available dataset, recording quality, signer variation and model evaluation.

The system is a research prototype and is not intended to replace professional interpreters or perform real banking transactions.

## 10. Research and Evaluation

The project will evaluate:

- Recognition accuracy
- Precision
- Recall
- Macro F1-score
- Confusion matrix
- Confidence-based rejection
- End-to-end response time
- Performance across available signers

## 11. Final Deliverable

A web-based bidirectional ISL Banking Assistant prototype supporting simulated banking communication workflows.
