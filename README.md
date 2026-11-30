# Quantum Tutor Data Studio

A quantum computing and Qiskit Q&A dataset, adapted into friendly Hinglish explanations for first-year engineering students using **Adaption Adaptive Data**, with a Streamlit app to compare raw vs adapted answers.

## What it does
- Starts from a hand-written raw dataset of 64 short quantum computing / Qiskit Q&A pairs (`quantum_qa_raw.csv`).
- Uploads and adapts it with Adaption's Adaptive Data API.
- Shows before vs after answers side by side in a Streamlit app, with summary stats and a download button.

## How Adaption is used
1. `step1.py` uploads the raw CSV with `client.datasets.upload_file`.
2. `step2.py` maps columns (`prompt`, `completion`), asks for a credit estimate with `estimate=True`, then runs `client.datasets.adapt` with a `brand_controls` blueprint: explain in simple, friendly Hinglish for first-year engineering students and keep Qiskit code and technical terms in English.
3. The script waits with `wait_for_completion` and downloads the result with `client.datasets.download` as `adapted.csv`.
4. `app.py` matches adapted rows to the raw rows by question and displays them.

## Results (from this run)
- 64 of 64 rows adapted.
- Average answer length: 22 words raw, 664 words adapted.
- 64 of 64 adapted answers include Qiskit code examples and analogies.

## Known limitations
- Adapted answers are generated text. Some code samples use older Qiskit APIs such as `execute()`, which was removed in Qiskit 1.0. Review code before using it.

- ## Live app
- https://quantum-tutor-data-studio-gdzszvtqx6zeutrdnbot4v.streamlit.app/
- Small dataset (64 rows), built for the CodeDia 2026 timeframe.

## Run it
    pip install -r requirements.txt
    set ADAPTION_API_KEY (only needed to re-run step1/step2)
    python step1.py
    python step2.py DATASET_ID
    python -m streamlit run app.py

The app only needs `quantum_qa_raw.csv` and `adapted.csv`, which are included. Never commit your API key.
