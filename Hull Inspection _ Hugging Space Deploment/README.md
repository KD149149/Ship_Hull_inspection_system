---
title: Hull Inspection System
emoji: 🚢
colorFrom: gray
colorTo: red
sdk: streamlit
sdk_version: "1.32.0"
python_version: "3.10"
app_file: app.py
pinned: false
---

# 🚢 Hull Inspection System
### Real-Time Crack & Corrosion Detection powered by OpenCV + Streamlit

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red)
![OpenCV](https://img.shields.io/badge/OpenCV-4.9%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📌 Project Description

The **Hull Inspection System** is a lightweight, real-time computer vision application that detects structural defects — **cracks** and **corrosion** — on ship hull surfaces using a laptop camera or uploaded media.

### How It Works

| Step | Technique | Purpose |
|------|-----------|---------|
| 1 | **Grayscale conversion** | Simplify color data |
| 2 | **Gaussian Blur** | Suppress sensor noise |
| 3 | **Adaptive Thresholding** | Isolate dark corrosion patches |
| 4 | **Canny Edge Detection** | Detect linear crack features |
| 5 | **Contour Extraction** | Find distinct defect regions |
| 6 | **Aspect-ratio classification** | Crack (elongated) vs Corrosion (blobby) |

### Defect Visualization
- 🔴 **Red bounding box** → Crack detected
- 🟠 **Orange bounding box** → Corrosion detected
- Live KPI dashboard: crack count, corrosion count, severity, defect area %, FPS

### Severity Scale
| Level | Condition |
|-------|-----------|
| ✅ CLEAR | 0 defects |
| ⚠️ MODERATE | 1–3 defects |
| 🚨 CRITICAL | 4+ defects |

---

## 🖥️ Run Locally

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/Hull_inspection_system
cd Hull_inspection_system
pip install -r requirements.txt
streamlit run app.py
```

App opens at **http://localhost:8501**

### Input Modes
| Mode | Description |
|------|-------------|
| 📷 Webcam (Live) | Real-time laptop camera feed |
| 🖼️ Upload Image | Analyse a single photo |
| 🎬 Upload Video | Frame-by-frame video analysis |

---

## ☁️ Deploy on Hugging Face Spaces

1. Create a Space at [huggingface.co/new-space](https://huggingface.co/new-space) → SDK: **Streamlit**
2. Upload `app.py`, `requirements.txt`, `README.md`
3. HF auto-installs and launches — live at `https://huggingface.co/spaces/YOUR_USERNAME/Hull_inspection_system`

### ⚠️ Webcam on HF Spaces

`cv2.VideoCapture(0)` does **not** work on Spaces (no physical camera on the server).
Use **Upload Image** or **Upload Video** mode instead — both work perfectly.

For browser snapshot support, add `st.camera_input()` to app.py:

```python
img_file = st.camera_input("Snapshot")
if img_file:
    pil_img = Image.open(img_file).convert("RGB")
    frame = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    annotated, stats = detect_defects(frame, params)
    st.image(cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB))
```

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web UI |
| `opencv-python-headless` | Image processing (headless = no display server needed) |
| `numpy` | Array operations |
| `Pillow` | Image I/O |

---

## 📁 Structure

```
Hull_inspection_system/
├── app.py
├── requirements.txt
└── README.md
```

---

*MIT License — Built with OpenCV + Streamlit. No GPU required.*

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
