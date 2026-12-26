# Review-road (REVIVE ROAD)

An open-source Python prototype for exploring road condition monitoring and maintenance prioritization using an accessible dashboard.

## Project status

Early-stage demonstration. The current Streamlit application uses four sample road records by default and accepts user-supplied survey CSV files. It does not yet perform live computer-vision detection, receive IoT data, or send reports to authorities. No measured model accuracy or real-world adoption is claimed.

## Features

- Road health dashboard, bar chart and condition table.
- Summary metrics for road health and sample pothole counts.
- Sample maintenance priorities and waterlogging information.
- Validated CSV upload (maximum 2 MB), with clear distinction between sample and user-supplied data.
- Filter survey records by maintenance priority and export CSV files.
- Estimate repair volume, material and labour costs using manually entered measurements and editable example rates.
- Record road issues in the current browser session, export them as CSV, or clear the session. Reports are not permanently stored or transmitted to authorities.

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
- `survey.py`: CSV schema and field validation
- `inspection.py`: repair cost calculation and spreadsheet-safe CSV export
- `tests/`: standard-library unit tests
- `requirements.txt`: dependencies
- `LICENSE`: Apache License 2.0

## CSV format and tests

Upload a UTF-8 CSV with these exact column names:

```csv
Road,Road Health,Potholes,Waterlogging,Priority
Road A,85,2,No,High
```

Health must be a finite number from 0 to 100, potholes a nonnegative integer, waterlogging Yes or No, and priority Low, Medium, High or Critical. Values are supplied by the uploader, not measured by this software.

Run the validation tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

## Repair estimation

Volume = measured area × depth. Estimated cost = volume × material rate + pothole count × labour rate. Rates are editable illustrative inputs, not verified market prices. The estimator excludes taxes, equipment and other site-specific costs. It does not automatically measure damage or calculate a certified pavement condition index.

## Roadmap (planned, not implemented)

- Collect and evaluate appropriately sourced road survey datasets.
- Integrate and evaluate computer-vision pothole detection on appropriately licensed datasets.
- Investigate duplicate detection reduction and calibrated measurements.
- Add persistent inspection records and investigate additional export formats.
- Establish reproducible tests and seek feedback from actual users.

## Contributions

Bug reports, documentation improvements and reproducible feature proposals are welcome through [GitHub Issues](https://github.com/balajigowdahnyash-boop/Review-road/issues). Avoid sharing credentials, personal details or identifiable imagery without permission.

## Responsible use

This prototype is not a certified road inspection or emergency reporting system. Sample scores and priorities are illustrative, not engineering assessments. Do not use its output alone to make public safety decisions.

## License

[Apache License 2.0](LICENSE). Third-party datasets and models may have separate licenses.
