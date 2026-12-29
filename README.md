# Dynamic Cab Pricing Predictor

A Streamlit prototype for a machine-learning project focused on cab fare estimation using ride details such as trip distance, provider, pickup/drop-off locations, ride category, and surge multiplier.

> **Current status:** The Streamlit interface is implemented, but the trained model pipeline is not connected yet. Clicking **Estimate cab fare** currently confirms that the inputs were captured; it does **not** return a real predicted fare. This limitation is stated in the app so the prototype is not mistaken for a working prediction service.

## Features in the current prototype

- Streamlit interface for entering ride details
- Trip distance, cab provider, pickup and drop-off locations
- Surge multiplier and ride category inputs
- Clear notice that model inference is not yet enabled

## Tech stack

- Python
- Streamlit
- Pandas and NumPy
- scikit-learn
- Joblib
- Matplotlib

## Run locally

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/Vikram05-prog/dynamic-cab-pricing.git
cd dynamic-cab-pricing
python -m venv .venv
```

Activate the environment:

- **Windows:** `.venv\\Scripts\\activate`
- **macOS/Linux:** `source .venv/bin/activate`

Install dependencies and start Streamlit:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Next steps

1. Finish training and evaluating the fare-prediction model.
2. Save the fitted preprocessing-and-model pipeline with Joblib.
3. Connect the saved pipeline to the Streamlit app.
4. Ensure inference uses the same feature names, types, and preprocessing as training.
5. Add a test that checks a valid input produces a numeric prediction.
6. Document measured MAE, RMSE, and R² from a held-out test set; do not report metrics until reproduced.

## Project status

This repository currently contains the UI prototype and dependency list. It should be described as an **in-progress project**, not an end-to-end working predictor, until model inference is connected and tested.

---

Built by [Vikram Ghoshal](https://github.com/Vikram05-prog).