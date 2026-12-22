<div align="center">

# FinCredix

### AI-Powered Loan Origination, Document Intelligence & Approval Prediction

A modern end-to-end Machine Learning and Document Intelligence web application that verifies **Salary Slips, Bank Statements, and PAN Cards** using **EasyOCR** & **PyMuPDF**, computes deterministic **INR risk grades**, and predicts loan approval decisions using a trained **Random Forest Classifier** on **FastAPI**.

<br>

<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
<img src="https://img.shields.io/badge/Scikit--Learn-1.6.1-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img src="https://img.shields.io/badge/EasyOCR-1.7.2-1E3A8A?style=for-the-badge"/>
<img src="https://img.shields.io/badge/PyTorch-CPU-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge"/>

<br><br>

> **FastAPI • EasyOCR • PyMuPDF • Scikit-Learn • Risk Grading • FinCredix UI**

</div>

---
<table>
<tr>

<td width="58%">

# Project Overview

**FinCredix** is an intelligent loan origination and credit-risk prediction web application designed to automate document verification, applicant profiling, and loan eligibility decisions.

The platform guides applicants through a gated 3-document verification workflow (**Salary Slip → Bank Statement → PAN Card**), extracts and validates financial details in **INR**, computes a transparent 4-factor risk grade (`A–G`), and runs a trained **Random Forest Classifier** to deliver an **Approved** or **Rejected** decision with confidence probabilities and key factor explanations on a dedicated result page.

Key Highlights:

- FinCredix Landing Page & Animated Cobalt-Navy Glass UI
- Sequential Document Verification (Salary Slip, Bank Statement, PAN Card)
- EasyOCR + PyMuPDF Extraction & Multi-Page Document Preview
- Standardized Date/Period Dropdowns & INR-Defaulted Calculations
- Deterministic 4-Factor Risk Grading Scorecard (`A–G`)
- Direct Loan Prediction with Dedicated Result Page (`/prediction-result`)
- Render-Ready Python 3.12 & CPU-Only PyTorch Stack

</td>

<td align="center">

<img src="https://media.giphy.com/media/l46Cy1rHbQ92uuLXa/giphy.gif" width="320">

</td>

</tr>
</table>

---

<div align="center">

<img src="https://media.giphy.com/media/QssGEmpkyEOhBCb7e1/giphy.gif" width="180"/>

# Features

Explore the key capabilities of **FinCredix**, engineered for verified document intelligence, accurate credit-risk scoring, and explainable machine learning inference.

</div>

<br>

<table>

<tr>

<td width="50%" valign="top">

### Intelligent Loan Prediction

Predicts loan approval using a trained **Random Forest Classifier** (`scikit-learn==1.6.1`) with approval confidence, rejection risk, and decision-path factor explanations.

</td>

<td width="50%" valign="top">

### Sequential Document Verification

Enforces a server-validated 3-step workflow (**Salary Slip → Bank Statement → PAN Card**) with masked PAN/account handling and session persistence.

</td>

</tr>

<tr>

<td width="50%" valign="top">

### OCR & Document Intelligence

Combines **PyMuPDF**, **OpenCV**, and **EasyOCR** (CPU-only PyTorch) for PDF/image rendering, layout-aware field extraction, classification, and inline validation.

</td>

<td width="50%" valign="top">

### Risk Grading & INR Prefill

Derives applicant age and frequency-aware annual income automatically in **INR**, computing a 0–100 risk score, loan grade (`A–G`), and post-grade interest rate.

</td>

</tr>

<tr>

<td width="50%" valign="top">

### Dedicated Prediction Result Page

Renders the final decision on `/prediction-result` featuring a 3D holographic INR loan card, applicant snapshot, model decision factors, and risk breakdown.

</td>

<td width="50%" valign="top">

### High-Performance FastAPI Backend

Provides REST APIs with **Pydantic** validation, interactive Swagger/ReDoc documentation, and responsive FinCredix animations across desktop and mobile.

</td>

</tr>

</table>

<br>

<div align="center">

### Feature Workflow

```text
FinCredix Landing Page
         │
         ▼
3-Step Document Upload & EasyOCR
         │
         ▼
Field Validation & Manual Review
         │
         ▼
INR Prefill & Loan Inputs
         │
         ▼
Backend Risk Grading (A–G)
         │
         ▼
Random Forest Prediction
         │
         ▼
Prediction Result Page (/prediction-result)
```

</div>


------

<div align="center">

<img src="https://media.giphy.com/media/26tn33aiTi1jkl6H6/giphy.gif" width="180"/>

# Architecture

**FinCredix** follows a modular architecture separating the presentation layer, FastAPI routes, document intelligence pipeline, workflow/risk engine, and ML inference module to ensure maintainability, security, and reliable deployment.

</div>

<br>

```mermaid
flowchart TD

    A[Applicant]

    B[FinCredix Web UI<br/>Landing • Workspace • Result Page]

    C[FastAPI Backend<br/>app.py]

    D[Document Intelligence<br/>PyMuPDF • OpenCV • EasyOCR • Validator]

    E[Workflow & Risk Engine<br/>Session Store • INR Prefill • Grader A–G]

    F[Loan Prediction<br/>LabelEncoders • Random Forest Model]

    G[Approval / Rejection + Confidence]

    H[Premium Result Page<br/>/prediction-result]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

<div align="center">

### System Workflow

```text
Applicant
   │
   ▼
FinCredix Landing & 3-Step Document Verification
   │
   ▼
FastAPI Backend (app.py)
   │
   ▼
EasyOCR + Rule Extraction + Validation
   │
   ▼
INR Prefill + 4-Factor Risk Grading (A–G)
   │
   ▼
Random Forest Classifier (scikit-learn 1.6.1)
   │
   ▼
Approval / Rejection + Factor Explanations
   │
   ▼
Dedicated Result Page (/prediction-result)
```

</div>

<div align="center">

> **The modular architecture cleanly separates document OCR, workflow state management, deterministic risk grading, and ML prediction into dedicated Python packages.**

</div>

---

<div align="center">

<img src="https://media.giphy.com/media/juua9i2c2fA0AIp2iq/giphy.gif" width="180"/>

# Tech Stack

The project is built using a modern technology stack for **Machine Learning**, **Document OCR**, **Backend Services**, and **Frontend Engineering**.

<br>

### Languages & Frameworks

<img src="https://skillicons.dev/icons?i=python,fastapi,html,css,js" />

<br><br>

### Machine Learning & Vision

<img src="https://skillicons.dev/icons?i=sklearn,pytorch,opencv" />

<br><br>

### Tools & Development

<img src="https://skillicons.dev/icons?i=git,github,vscode" />

</div>

<br>

| Category | Technology |
|:---------|:-----------|
| **Programming Language** | Python 3.12 (`.python-version`) |
| **Backend Framework** | FastAPI `0.139.0`, Uvicorn `0.51.0`, Pydantic `2.13.4` |
| **Machine Learning** | Scikit-Learn `1.6.1` (Random Forest Classifier) |
| **OCR & Vision** | EasyOCR `1.7.2`, PyTorch CPU `2.7.1+cpu`, Torchvision CPU `0.22.1+cpu`, OpenCV Headless `4.12.0.88` |
| **PDF & Image Processing** | PyMuPDF `2.3`, Pillow `13.0.0`, ReportLab `5.1.3` |
| **Data Processing** | Pandas `2.3.3`, NumPy `2.2.6`, SciPy `1.16.0` |
| **Model Serialization** | Joblib `1.5.2` |
| **Template & Frontend** | Jinja2 `3.1.6`, HTML5, CSS3, JavaScript |
| **Testing** | Pytest `9.2.0` |
| **Deployment & Tools** | Render (CPU), Git & GitHub, Visual Studio Code |

<div align="center">

### Technology Workflow

```text
Python 3.12
   │
   ▼
FastAPI + Jinja2 UI
   │
   ▼
PyMuPDF + OpenCV + EasyOCR (CPU)
   │
   ▼
Workflow Session + INR Risk Grader
   │
   ▼
Scikit-Learn Random Forest Model
   │
   ▼
Dedicated Result Page (/prediction-result)
```

</div>


---

<div align="center">

<img src="https://media.giphy.com/media/QssGEmpkyEOhBCb7e1/giphy.gif" width="180"/>

# Dataset

The predictive model is trained on financial and credit-risk features from `dataset/train.csv`. Each feature is encoded via fitted `LabelEncoder` artifacts before being passed to the **Random Forest Classifier** (with `cb_person_default_on_file` excluded during training).

</div>

<br>

| Feature | Type | Description |
|:--------|:----:|:------------|
| **Age (`person_age`)** | Numerical | Derived automatically from verified PAN Card Date of Birth |
| **Annual Income (`person_income`)** | Numerical | Derived from verified Salary Slip net salary and payment frequency (INR) |
| **Home Ownership (`person_home_ownership`)** | Categorical | Housing status (`RENT`, `OWN`, `MORTGAGE`, `OTHER`) |
| **Employment Length (`person_emp_length`)** | Numerical | Total years of employment (selected in years) |
| **Loan Intent (`loan_intent`)** | Categorical | Purpose of the loan (`EDUCATION`, `MEDICAL`, `PERSONAL`, `VENTURE`, etc.) |
| **Loan Grade (`loan_grade`)** | Categorical | Assigned backend risk grade (`A–G`) from the 4-factor scorecard |
| **Loan Amount (`loan_amnt`)** | Numerical | Requested loan amount in INR |
| **Interest Rate (`loan_int_rate`)** | Numerical | Post-grade assigned interest rate (`7.49%`–`20.16%`) |
| **Loan-to-Income Ratio (`loan_percent_income`)** | Numerical | Computed automatically on the backend (`loan_amnt / annual_income`) |
| **Credit History Length (`cb_person_cred_hist_length`)** | Numerical | Years of active credit history (selected in years) |

<br>

<div align="center">

### Data Processing Pipeline

```text
   Raw Dataset (dataset/train.csv)
        │
        ▼
 Feature Selection (Exclude Target & Historical Default)
        │
        ▼
 Categorical Encoding (LabelEncoder)
        │
        ▼
 Train / Test Split (80 / 20)
        │
        ▼
 Random Forest Classifier (200 Trees, Threshold 0.42)
        │
        ▼
 Joblib Artifacts (Model/*.pkl)
        │
        ▼
 Loan Approval Prediction + Factor Attribution
```

</div>

<div align="center">

> **Well-structured verification and deterministic risk grading ensure consistent, explainable inputs to the Random Forest model.**

</div>

---

<div align="center">

<img src="https://media.giphy.com/media/coxQHKASG60HrHtvkt/giphy.gif" width="180"/>

# Installation

Follow the steps below to set up **FinCredix** on your local machine (Python **3.12** recommended; matches `.python-version`).

</div>

<br>

### 1. Clone the Repository

```bash
git clone https://github.com/CodexxNinja/AI-Based-Loan-Approval-Prediction.git

cd AI-Based-Loan-Approval-Prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install Dependencies (CPU-Only PyTorch + Pinned ML Stack)

```bash
pip install -r requirements.txt
```

### 5. (Optional) Retrain the Machine Learning Model

Pre-trained artifacts (`Model/loan_model.pkl` and encoders) are included in the repository. To retrain from `dataset/train.csv`:

```bash
python train_model.py
```

### 6. Start the FastAPI Server

**Local Development**

```bash
uvicorn app:app --reload
```

**Production / Render**

```bash
uvicorn app:app --host 0.0.0.0 --port $PORT
```

<div align="center">

### Installation Flow

```text
Clone Repository
        │
        ▼
Create Virtual Environment (Python 3.12)
        │
        ▼
Activate Environment
        │
        ▼
Install Dependencies (pip install -r requirements.txt)
        │
        ▼
Verify Model Artifacts (Model/*.pkl)
        │
        ▼
Run FastAPI Server (uvicorn)
        │
        ▼
Open in Browser 🚀
```

</div>

---


<div align="center">

<img src="https://media.giphy.com/media/f3iwJFOVOwuy7K6FFw/giphy.gif" width="180"/>

# Usage

Run the application locally and access the following resources.

<br>

| Resource | URL |
|:---------|:----|
| **Landing & Workflow UI** | `http://127.0.0.1:8000` |
| **Prediction Result Page** | `http://127.0.0.1:8000/prediction-result` |
| **Swagger UI** | `http://127.0.0.1:8000/docs` |
| **ReDoc** | `http://127.0.0.1:8000/redoc` |

</div>

<br>

<div align="center">

### Application Workflow

```text
Open FinCredix Landing Page
        │
        ▼
Click Get Started
        │
        ▼
Upload & Verify Salary Slip (INR)
        │
        ▼
Upload & Verify Bank Statement
        │
        ▼
Upload & Verify PAN Card
        │
        ▼
Enter Loan Amount & Select Tenure / Intent
        │
        ▼
Click Predict Loan
        │
        ▼
View Decision & Factors (/prediction-result)
```

</div>

---

<div align="center">

<img src="https://media.giphy.com/media/juua9i2c2fA0AIp2iq/giphy.gif" width="180"/>

# API Endpoints

Interact with the **FastAPI** backend through the following endpoints.

<br>

| Method | Endpoint | Description |
|:------:|:--------:|-------------|
| **GET** | `/` | Serves the FinCredix landing page and 3-step verification workspace |
| **GET** | `/prediction-result` | Renders the dedicated prediction result page for the active session |
| **GET** | `/api/workflow/state` | Initializes or restores server-side verification progress |
| **POST** | `/api/workflow/reset` | Resets workflow session and cleans up uploaded artifacts |
| **POST** | `/api/workflow/step/{step_key}/upload` | Runs OCR, classification, extraction, and validation for a step |
| **POST** | `/api/workflow/step/{step_key}/revalidate` | Revalidates manual field edits or document type overrides |
| **POST** | `/api/workflow/step/{step_key}/save` | Locks in a verified step and unlocks the next workflow stage |
| **GET** | `/api/workflow/application/prefill` | Returns INR prefilled applicant & financial profile |
| **POST** | `/api/workflow/application/grade` | Computes live 4-factor risk score, grade (`A–G`), and interest rate |
| **POST** | `/api/workflow/application/predict` | Runs direct ML prediction with factor-level explanations |
| **POST** | `/api/documents/ocr` | Runs standalone OCR extraction on an uploaded PDF/image |
| **POST** | `/api/documents/analyze` | Runs OCR + classification + field extraction + validation |
| **GET** | `/api/documents/preview/{document_id}/page/{page_number}` | Serves rendered PNG previews for uploaded documents |
| **POST** | `/predict` | JSON prediction endpoint (requires verified session) |
| **POST** | `/predict_form` | Form prediction endpoint rendering `result.html` |
| **GET** | `/docs` | Interactive Swagger API Documentation |
| **GET** | `/redoc` | Alternative ReDoc API Documentation |

<br>

### API Workflow

```text
Client
   │
   ▼
POST /api/workflow/step/{step}/upload → revalidate → save
   │
   ▼
POST /api/workflow/application/predict
   │
   ▼
Risk Grader + Random Forest Model
   │
   ▼
Prediction + Confidence + Reason Factors
   │
   ▼
JSON Response & /prediction-result Page
```

</div>


---

<div align="center">

<img src="https://media.giphy.com/media/juua9i2c2fA0AIp2iq/giphy.gif" width="180"/>

# Project Structure

Explore the organized folder hierarchy of **FinCredix**.

</div>

<br>

```text
AI-Based-Loan-Approval-Prediction/
│
├── Model/
│   ├── loan_model.pkl
│   ├── grade_encoder.pkl
│   ├── home_encoder.pkl
│   └── intent_encoder.pkl
│
├── data/
│   └── sample_documents/
│       └── generate_samples.py
│
├── dataset/
│   └── train.csv
│
├── modules/
│   ├── document_processing/
│   │   ├── document_classifier.py
│   │   ├── information_extractor.py
│   │   ├── data_validator.py
│   │   ├── ocr_engine.py
│   │   ├── pdf_processor.py
│   │   ├── image_processor.py
│   │   ├── schemas.py
│   │   └── upload.py
│   │
│   ├── loan_prediction/
│   │   ├── prediction.py
│   │   └── preprocessing.py
│   │
│   └── workflow/
│       ├── grading.py
│       ├── prefill.py
│       └── session_store.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── tests/
│   ├── test_extraction.py
│   ├── test_ocr.py
│   ├── test_validation.py
│   └── test_workflow.py
│
├── .python-version
├── app.py
├── predict.py
├── train_model.py
├── requirements.txt
└── README.md
```
<div align="center">

<img src="https://media.giphy.com/media/QssGEmpkyEOhBCb7e1/giphy.gif" width="180"/>

# Authors

Meet the developers behind **FinCredix**.

<br>

<table>
<tr>

<td align="center" width="50%">

### Varad Paradkar

AIML Engineer

<a href="https://github.com/CodexxNinja">
<img src="https://img.shields.io/badge/GitHub-CodexxNinja-181717?style=for-the-badge&logo=github"/>
</a>

</td>

<td align="center" width="50%">

### Durgesh Padwal

AIML Developer

<a href="https://github.com/Durgesh729">
<img src="https://img.shields.io/badge/GitHub-Durgesh729-181717?style=for-the-badge&logo=github"/>
</a>

</td>

</tr>
</table>

</div>

---
