# Fake Job Offer Detector

A small Machine Learning project that checks whether a job offer looks **real or fake**.
Paste the text of a job posting into a web page and get a "fake chance" in percent, with red flags and reasons.

## Why this project
Many students and job seekers get fake job offers on WhatsApp, e-mail and websites that ask for a "registration fee" or for bank details.
This project shows how Machine Learning can help to spot such offers.

## How to run (3 steps)
1. Install the libraries (Python 3.9 or newer):
   `pip install -r requirements.txt`
2. Train the model (about 1 minute). A trained model is already included in the folder `model/`, so you can skip this step:
   `python train_model.py`
3. Start the web application:
   `streamlit run app.py`
   Then open http://localhost:8501 in your browser.

To run the tests: `python test_project.py`

## Files
| File | Purpose |
|---|---|
| `data/fake_job_postings.csv` | The dataset: 17,880 job postings, 866 of them fake |
| `train_model.py` | Loads the data, trains and tests the model, saves it |
| `red_flags.py` | Simple rules that find well-known scam signs |
| `app.py` | The Streamlit web application |
| `model/model.pkl` | The trained model |
| `model/metrics.json` | The test results of the model |
| `test_project.py` | Tests for the model, the rules and the application |
| `requirements.txt` | List of Python libraries |

## How it works (simple)
1. **Data:** 17,880 job postings. Each one is marked real (0) or fake (1). Only about 5 in 100 are fake.
2. **Text to numbers (TF-IDF):** a computer cannot read words, so every posting is turned into numbers that show which words and phrases are important in it.
3. **Learning (Logistic Regression):** the model looks at the numbers of thousands of postings and learns which words point to "fake" (for example *data entry, earn, wages*) and which point to "real" (for example *software, team, clients*).
4. **Checking a new text:** the model gives a fake chance from 0% to 100%. At 50% or more the text is called "likely fake".
5. **Red flag rules:** extra rules look for scam signs such as a fee, WhatsApp-only contact, Aadhaar or bank details, "no interview needed" or a free e-mail address.

## Results (on 3,576 postings that the model never saw during training)
- Overall accuracy: **99.1%**
- Fake postings caught (recall): **89%** (154 of 173)
- When the model says "fake", it is right (precision): **92%** (154 of 168)
- Real postings wrongly marked as fake: 14 of 3,403

Accuracy alone is misleading here: a model that says "real" for everything would already be 95% correct, because most postings are real.
That is why recall and precision are shown.

## Limitations (please read)
- The dataset has English postings from 2012-2014 (mostly from the USA). The model can miss new scam styles, for example Indian WhatsApp scams. The red flag rules are added to help with this.
- A result is an estimate and not a final judgement. Always check the company on its official website, and never pay money to get a job.
- The words shown as "suspicious" are what the model learned from the data; one word alone does not prove that a job is fake.

## Dataset
Employment Scam Aegean Dataset (EMSCAD), University of the Aegean, as published on Kaggle ("Real / Fake Job Posting Prediction" by Shivam Bansal). It is used here for learning purposes.
