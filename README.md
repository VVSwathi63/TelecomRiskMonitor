#  BiModal Telecom Risk Monitor Using YOLO-v8

An AI-powered system for monitoring telecom tower safety using **Computer Vision + NLP**.

---

##  Overview

The **BiModal Telecom Risk Monitor** is designed to assist telecom technicians and operators in identifying potential risks in tower infrastructure.

The system combines:
-  **Image Analysis** (YOLO + ResNet)
-  **Technician Log Analysis** (BERT-based NLP)

to generate a unified risk assessment for telecom towers.

---

##  Features

-  **Image-Based Inspection**
  - Detects equipment and structural issues
  - Identifies corrosion levels
  - Generates image risk score

-  **NLP Log Analysis**
  - Classifies logs into:
    - Risk Category
    - Severity
    - Urgency
    - Safety Hazard
  - Computes threat score using rule-based logic

-  **Unified Risk Dashboard**
  - Combines image + log scores
  - Displays overall risk level
  - Provides actionable insights

- 🗄 **MongoDB Integration**
  - Stores tower ID, location, and logs
  - Maintains historical inspection data

---

##  Tech Stack

- **Frontend:** Streamlit  
- **Backend:** Python  
- **Database:** MongoDB  
- **Computer Vision:** YOLOv8, ResNet  
- **NLP:** DistilBERT, Scikit-learn  
- **Libraries:** PyTorch, Transformers, Joblib, Pandas  

---


