# 🛩️ Real-Time Drone Detection using YOLOv12

![Drone Detection Banner](https://github.com/<MinaNabil>/Drone-Detection-YOLOv12/blob/main/Screenshots/banner.png?raw=true)

## 📖 Overview
This project demonstrates a **real-time drone detection system** built using the latest **YOLOv12** model from Ultralytics.  
It can detect and track drones from both **live feeds** and **recorded videos**, providing accurate bounding boxes and confidence scores.

---

## 🚀 Features
- Real-time drone detection using YOLOv12  
- Custom-trained model for enhanced drone recognition  
- Adjustable confidence and IoU thresholds  
- Supports CPU and GPU (CUDA) inference  
- Automatic video output saving  

---

## 📁 Project Structure
```bash
Drone-Detection-YOLOv12/
├── Dron Detection YOLO V12.ipynb     # Main notebook for training/testing
├── droneapp.py                       # YOLOv12 inference script
├── Screenshots/                      # Result screenshots
├── Test_Videos/                      # Input video samples
├── README.md                         # Documentation
└── requirements.txt                  # Dependencies
```

---

## ⚙️ How to Run
1. **Clone the repository**
   ```bash
   git clone https://github.com/YourUsername/Drone-Detection-YOLOv12.git
   cd Drone-Detection-YOLOv12
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run inference on a video**
   ```bash
   python droneapp.py
   ```

4. **View results**
   The processed video will be saved in your `output_project` folder.

---

## 🧠 Model Info
- **Architecture:** YOLOv12  
- **Framework:** Ultralytics  
- **Training Dataset:** Custom drone dataset  
- **Use Case:** Drone detection in surveillance, defense, and airspace monitoring.


---


---

## 👨‍💻 Author
**Mina Nabil**  
💼 AI & Computer Vision Engineer  
📧 [https://www.kaggle.com/minanabil11111212]

---

## 🌟 Acknowledgements
- [Ultralytics YOLOv12](https://github.com/ultralytics/ultralytics)
- [PyTorch](https://pytorch.org)
