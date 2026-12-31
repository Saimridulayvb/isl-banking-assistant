
# Banking Interaction Workflows
## AI-Powered Indian Sign Language Banking Assistant

## 1. Overview

The application supports five simulated banking assistance workflows.

These workflows demonstrate communication between an ISL user and banking personnel through two-way communication.

The application will not access real bank accounts or execute financial transactions.

## 2. Workflow 1: Account Balance Enquiry

### Scenario
An ISL user wants to enquire about their account balance.

### ISL to Text

1. User performs supported ISL signs.
2. Webcam captures the signs.
3. Recognition model predicts the sign sequence.
4. The system converts the recognised signs into text.
5. Speech output communicates the recognised message.

Example recognised message:
"I want to check my account balance."

### Text to ISL

1. Banking employee enters a response.
2. NLP identifies the account enquiry response.
3. Dialogue manager checks the response.
4. Supported concepts are mapped to ISL clips.
5. Corresponding ISL videos are displayed.

Example response:
"Please visit the account enquiry counter."

## 3. Workflow 2: Cash Deposit Enquiry

### Scenario
An ISL user wants information about depositing money.

### ISL to Text

Example recognised message:
"I want to deposit money."

### Text to ISL

Example response:
"Please fill in the deposit form."

The system identifies the deposit-related intent and retrieves validated ISL clips for supported concepts.

## 4. Workflow 3: Cash Withdrawal Enquiry

### Scenario
An ISL user wants information about withdrawing money.

### ISL to Text

Example recognised message:
"I want to withdraw cash."

### Text to ISL

Example response:
"Please visit the cash withdrawal counter."

The dialogue manager can request clarification when the user's message is incomplete.

## 5. Workflow 4: Loan Enquiry

### Scenario
An ISL user wants information about bank loans.

### ISL to Text

Example recognised message:
"I want information about a loan."

### Text to ISL

Example response:
"Please speak to the loan officer."

The NLP module identifies loan-related intent and maps supported vocabulary to ISL clips.

## 6. Workflow 5: Debit Card Assistance

### Scenario
An ISL user needs help with a debit card.

### ISL to Text

Example recognised message:
"I need help with my debit card."

### Text to ISL

Example response:
"Please visit the card assistance counter."

The system identifies the card assistance intent and displays the corresponding validated ISL video clips.

## 7. Common Processing Pipeline

### ISL to Text and Speech

Webcam
-> OpenCV
-> MediaPipe
-> Landmark Preprocessing
-> Recognition Model
-> Confidence Evaluation
-> Text Output
-> Speech Output

### Text to ISL Video

Employee Text
-> Banking NLP
-> Intent and Entity Extraction
-> Dialogue Manager
-> Vocabulary Mapping
-> Validated ISL Video Retrieval
-> Video Output

## 8. Error Handling

The system will handle the following situations:

1. Low-confidence recognition: Request the user to repeat the sign.
2. Unsupported vocabulary: Display an unsupported-concept message.
3. Missing information: Ask a clarification question.
4. Missing video clip: Inform the employee that the corresponding ISL video is unavailable.
5. Webcam failure: Display a camera access error.

## 9. Security and Safety

- No real banking transactions will be executed.
- No PIN or OTP information will be collected.
- No banking credentials will be stored.
- Monetary values used in demonstrations will be simulated.
- The system will clearly distinguish simulated responses from actual bank information.

## 10. Expected Outcome

The five workflows will demonstrate how the application can support common banking communication scenarios using selected ISL signs, text, speech and validated video clips.
