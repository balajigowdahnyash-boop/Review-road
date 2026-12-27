# Review-road (REVIVE ROAD)

An open-source Python prototype for exploring road condition monitoring and maintenance prioritization using an accessible dashboard.

**[Open the live REVIVE ROAD demo](https://revive-road-ai.streamlit.app/)**

The hosted sample-data dashboard was deployed by the maintainer on Streamlit Community Cloud. AI inference remains optional and requires a trained model.

## Project status

Early-stage demonstration. The current Streamlit application uses four sample road records by default and accepts user-supplied survey CSV files. Optional image, sampled video and local webcam inference adapters are provided, but require compatible trained pothole ONNX weights (not included). It does not receive IoT data or send reports to authorities. No measured model accuracy or real-world adoption is claimed.

## Features

- Session-local [road issue mapping](docs/MAPPING.md) with manually supplied coordinates, priority filters, optional map display and CSV/GeoJSON export.

- Optional six-second silent [3D road background](docs/BACKGROUND.md), with a static default and reduced-motion support.

- Road health dashboard, bar chart and condition table.
- Summary metrics for road health and sample pothole counts.
- Sample maintenance priorities and waterlogging information.
- Validated CSV upload (maximum 2 MB), with clear distinction between sample and user-supplied data.
- Filter survey records by maintenance priority and export CSV files.
- Estimate repair volume, material and labour costs using manually entered measurements and editable example rates.
- Record road issues in the current browser session, export them as CSV, or clear the session. Reports are not permanently stored or transmitted to authorities.

- PDF export for session reports and a private opt-in SQLite inspection archive.
- Optional ONNX CPU inference for uploaded images, recorded video and camera snapshots, plus a separate local webcam preview.
- Frame-level candidate export and non-maximum suppression. Repeated video sightings are not counted as unique potholes.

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

## AI detection and storage

See [model setup](docs/MODEL.md) for the YOLOv8 ONNX model contract and local webcam instructions. No model weights or measured accuracy are included.

See [deployment guide](docs/DEPLOYMENT.md) for local setup, optional private SQLite storage and Streamlit hosting. Do not enable the shared archive on a public site. The public sample-data demo is hosted on Streamlit Community Cloud.

## Try the public demo locally or deploy it

The included [example road survey](examples/road_survey.csv) contains synthetic data for testing CSV upload, filters and export. The GitHub Actions workflow includes dashboard startup and interactive filter/calculator checks.

For a public demo, deploy the repository on [Streamlit Community Cloud](https://share.streamlit.io/) with branch `main` and entry point `app.py`. Leave private storage and model settings disabled until properly configured. See [deployment instructions](docs/DEPLOYMENT.md). Open the [existing hosted demo](https://revive-road-ai.streamlit.app/) to try the dashboard.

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
- Obtain compatible trained weights and evaluate computer-vision detection on appropriately licensed datasets.
- Investigate duplicate detection reduction and calibrated measurements.
- Add authenticated multi-user storage, backups and additional export formats.
- Verify the latest dashboard integration test results and seek feedback from actual users.

## Contributions

Bug reports, documentation improvements and reproducible feature proposals are welcome through [GitHub Issues](https://github.com/balajigowdahnyash-boop/Review-road/issues). Avoid sharing credentials, personal details or identifiable imagery without permission.

## Responsible use

This prototype is not a certified road inspection or emergency reporting system. Sample scores and priorities are illustrative, not engineering assessments. Do not use its output alone to make public safety decisions.

## License

[Apache License 2.0](LICENSE). Third-party datasets and models may have separate licenses.
