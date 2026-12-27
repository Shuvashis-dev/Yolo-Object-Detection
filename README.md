# YOLO26n Streamlit Object Detection

A small beginner-friendly Streamlit app using the pretrained `yolo26n.pt` model. It supports:

- Image upload and detection
- Uploaded video detection with streamed annotated frames
- Detection from camera address `0`

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The first run downloads `yolo26n.pt` if it is not already in the project folder.

For camera detection, connect a camera to the computer running Streamlit. The app opens camera address `0`.

## Push to GitHub

Create an empty GitHub repository, then run:

```bash
git init
git add .
git commit -m "Add YOLO26n Streamlit detector"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Do not commit large videos or private images. Record a short demo showing an image upload and an uploaded video, then add the demo link to this README if needed.
