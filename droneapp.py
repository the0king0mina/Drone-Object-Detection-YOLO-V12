from ultralytics import YOLO
import os
import shutil

# --- CONFIG ---
model_path = r"C:\Users\MINA\runs\detect\train5\weights\best.pt"
input_video = r"C:\Users\MINA\Downloads\South Korean drone swarm technology 🇰🇷.mp4"
output_project = r"C:\Users\MINA\Downloads\yolo_inference_outputs"
output_name = "drone_swarm_result"   # final saved video will include this name
conf_thresh = 0.25
iou_thresh = 0.45
device = "cpu"   # change to "cuda:0" if you have GPU + proper torch/cuDNN

# --- PREPARE ---
os.makedirs(output_project, exist_ok=True)

# Load model
model = YOLO(model_path)  # you can add device=device if needed: YOLO(model_path, device=device)

results = model.predict(
    source=input_video,
    save=True,            # save video with boxes
    show=False,           # set True to open preview window (needs GUI)
    conf=conf_thresh,
    iou=iou_thresh,
    project=output_project,
    name=output_name,
    device=device
)

print("Ultralytics results object:", type(results))
try:
    print("Saved outputs to:", results.save_dir)
except Exception:
    try:
        print("Saved outputs to:", results[0].save_dir)
    except Exception:
        print("Could not read results.save_dir. Check the project folder:", output_project)

expected_folder = os.path.join(output_project, output_name)
print("Expected output folder:", expected_folder)

found = []
for root, _, files in os.walk(expected_folder):
    for f in files:
        if f.lower().endswith((".mp4", ".avi", ".mkv")):
            found.append(os.path.join(root, f))

if found:
    print("Saved video(s):")
    for p in found:
        print("  ", p)
else:
    print("No output video (.mp4/.avi) found yet. Check the folder after inference finishes:", expected_folder)
