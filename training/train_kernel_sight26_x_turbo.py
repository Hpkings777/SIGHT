# SIGHT 2.6 X-TURBO: YOLOv8n on X dataset (515 imgs, car+ambulance).
import glob, json, os, shutil, subprocess, sys, traceback, zipfile
WORK = "/kaggle/working"
DATA = "/tmp/data"
ZIP_URL = "https://muse.ai/files/1383180081536526/1826074338658652/2xylvup8plxuv2d5crzotkro/yolo_dataset_x.zip"
IMGSZ = 416
BATCH = 32

def main():
    subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                    "ultralytics"], check=False)
    import urllib.request
    src = "/tmp/yolo_dataset_x.zip"
    urllib.request.urlretrieve(ZIP_URL, src)
    with zipfile.ZipFile(src) as z:
        z.extractall(DATA)
    cands = glob.glob(os.path.join(DATA, "**", "data.yaml"), recursive=True)
    assert cands, "data.yaml not found in X zip"
    yaml_path = cands[0]
    root = os.path.dirname(yaml_path)
    text = open(yaml_path).read()
    if "path:" not in text:
        text = f"path: {root}\n" + text
    open(yaml_path, "w").write(text)
    print("dataset ready:", os.listdir(DATA))
    import torch
    print("torch", torch.__version__, "cuda", torch.cuda.is_available(),
          torch.cuda.get_device_name(0) if torch.cuda.is_available() else "-")
    from ultralytics import YOLO
    model_name = "yolov8n.pt"
    try:
        model = YOLO(model_name)
    except Exception as e:
        print("yolov8n unavailable, falling back to yolo11n:", e)
        model_name = "yolo11n.pt"
        model = YOLO(model_name)
    results = model.train(
        data=yaml_path, epochs=100, patience=20, imgsz=IMGSZ, batch=BATCH,
        device=0, project="/tmp/runs", name="train", verbose=True)
    best = "/tmp/runs/train/weights/best.pt"
    assert os.path.exists(best), "best.pt missing after training"
    shutil.copy(best, os.path.join(WORK, "best.pt"))
    m = YOLO(best)
    onnx_path = m.export(format="onnx", imgsz=IMGSZ, opset=12)
    shutil.copy(onnx_path, os.path.join(WORK, "best.onnx"))
    metrics = {}
    try:
        metrics = {k: float(v) for k, v in results.results_dict.items()}
    except Exception as e:
        metrics = {"error": str(e)}
    metrics["model"] = model_name
    metrics["imgsz"] = IMGSZ
    metrics["variant"] = "X-TURBO"
    with open(os.path.join(WORK, "metrics.json"), "w") as fh:
        json.dump(metrics, fh, indent=2)
    print("FINAL_METRICS", json.dumps(metrics, indent=2))
    print("DONE")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        err = traceback.format_exc()
        print(err)
        with open(os.path.join(WORK, "error.txt"), "w") as fh:
            fh.write(err)
        raise
