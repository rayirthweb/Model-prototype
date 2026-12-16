# EuroVoc Legal Text Classifier

Streamlit Community Cloud deployment copy. The model files are intentionally hosted separately on Hugging Face because the main weights file is about 713 MB and exceeds GitHub's normal per-file upload limit.

## Deploy

1. Publish this folder as a GitHub repository.
2. Create a public Hugging Face model repository and upload the model files from `mbert_mtm_classifier_updated`.
3. In Streamlit Community Cloud, deploy `app.py` from the GitHub repository.
4. Add `MODEL_REPO_ID` in the app secrets/environment with the public model repository ID, such as `account/model-name`.

The public model repository makes its files downloadable. This app runs on CPU; first load can take a few minutes and free-host resource availability may vary.

