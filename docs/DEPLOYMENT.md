# Deployment

## Local
Install Python 3.11, create a virtual environment, install requirements.txt and run python -m streamlit run app.py.

For private single-user persistence only, set ROAD_DB_PATH to a writable local SQLite file outside the repository before starting. The database is shared by every visitor; no authentication is implemented. Back up and protect the database. Leave it disabled for any public deployment.

## Streamlit Community Cloud
Sign in to Streamlit Community Cloud with GitHub, choose the public Review-road repository and main branch, select app.py and deploy. Use Python 3.11 if available. Leave ROAD_DB_PATH and ROAD_MODEL_PATH unset for a safe sample-data demo. The base app does not require a model. Do not publish secrets or private road images. Hosting is subject to the provider's terms and resource limits.

Optional AI deployment needs trusted model weights, compatible runtime dependencies, sufficient memory, and model license review. The maintainer has deployed a [public sample-data demo](https://revive-road-ai.streamlit.app/). AI weights and private storage are not part of this deployment. Public multi-user storage, authentication and production security require separate development.
