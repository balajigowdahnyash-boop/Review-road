# Review-road (REVIVE ROAD)

An open-source Python prototype for exploring road condition monitoring and maintenance prioritization using an accessible dashboard.

## Project status

Early-stage demonstration. The current Streamlit application uses four sample road records. It does not yet perform live computer-vision detection, receive IoT data, or send reports to authorities. No measured model accuracy or real-world adoption is claimed.

## Features

- Road health dashboard, bar chart and condition table.
- Summary metrics for road health and sample pothole counts.
- Sample maintenance priorities and waterlogging information.
- Road issue reporting form with input validation. Reports are displayed temporarily, not stored or transmitted.

## Getting started

Install Python 3 and Git. From a terminal:

```bash
git clone https://github.com/balajigowdahnyash-boop/Review-road.git
cd Review-road
python -m venv .venv
```

Activate the environment: Windows PowerShell: `.venv\Scripts\Activate.ps1`; Linux/macOS: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. No API keys are required for the demo.

## Technology and structure

- Python, Streamlit and pandas
- `app.py`: dashboard and issue reporting interface
- `requirements.txt`: dependencies
- `LICENSE`: Apache License 2.0

## Roadmap (planned, not implemented)

- Import and validate real road survey datasets.
- Integrate and evaluate computer-vision pothole detection on appropriately licensed datasets.
- Investigate duplicate detection reduction and calibrated measurements.
- Add persistent inspection records and export tools.
- Establish reproducible tests and seek feedback from actual users.

## Contributions

Bug reports, documentation improvements and reproducible feature proposals are welcome through [GitHub Issues](https://github.com/balajigowdahnyash-boop/Review-road/issues). Avoid sharing credentials, personal details or identifiable imagery without permission.

## Responsible use

This prototype is not a certified road inspection or emergency reporting system. Sample scores and priorities are illustrative, not engineering assessments. Do not use its output alone to make public safety decisions.

## License

[Apache License 2.0](LICENSE). Third-party datasets and models may have separate licenses.
