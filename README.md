# SIGHT — Smart Intersection Guidance & Handling Technology

Open weights for real-time toy-scale traffic detection: a custom-trained YOLOv8n
that detects 1:64 scale model cars (and, in the X models, a toy ambulance) from a
single overhead camera, built to drive a two-road smart traffic light controller.

Trained from scratch on a self-collected, self-labelled dataset — no stock model
detects these toy cars (COCO-SSD scores 0 on them).

## Models

| Model | Input | Size | Classes | mAP50 | Role |
|---|---|---|---|---|---|
| **P-TURBO** ⭐ | 416px | 3.4 MB (INT8) / 12.7 MB | car | 0.982 | Recommended — fastest, best merging separation |
| **P-MAX** | 960px | 13.0 MB | car | 0.970 | Highest recall (0.993) |
| **X-MAX** | 960px | 13.0 MB | car, ambulance | 0.751* | Only model with the ambulance class |
| **X-TURBO** | 416px | 3.4 MB (INT8) / 12.7 MB | car, ambulance | 0.715* | ⚠️ Not recommended — hallucinates on clutter |
| legacy v2 | 640px | 12.8 MB | car | 0.988 | Earlier single-model release (SIGHT 2.0) |

\* X metrics are measured on a much harder validation set (dense external
shelf/scene photos) and are **not** comparable to the P numbers.

**P** = trained only on our own data (382 images). **X** = our data + 137
external images (515 total). **TURBO** = small input + INT8 quantization for
speed. **MAX** = large input for accuracy.

## Honest benchmarks

Full table: [BENCHMARKS.md](BENCHMARKS.md). Headlines, measured on 71 frames of
cars parked touching/overlapping (the hard case — detectors merge them into one):

- Merging, exact car count: **P-TURBO 74.6%** > P-MAX 71.8% > X-MAX 63.4% >> X-TURBO 16.9%
- Hallucinations on empty scenes: 0 false boxes for P-TURBO / P-MAX / X-MAX in
  the lab test — but in real-room testing the **X models hallucinate noticeably
  more** (their external training photos are cluttered shelves, which loosened
  the decision boundary). The P models stay clean.
- Ambulance spot-check (4 held-out toy ambulances): X-MAX 4/4, X-TURBO 1/4.

**Verdict: use P-TURBO for the demo. Use X-MAX only if you need the ambulance
class.** More data did not win — matching data did.

## Download the weights

The ONNX weights live in this repo under [`weights/`](weights/), split into
`.partNN` chunks (upload-size limits). Reassemble them with one command:

```bash
cd weights
bash join_weights.sh   # concatenates the parts and md5-verifies every model
```

Per-model training metrics sit in the same folder as `*-metrics.json`.

## Usage

Standard YOLOv8 ONNX output. Feed a letterboxed image at the model's native
input size (416 / 640 / 960), decode `[1, 4+nc, N]` with NMS at your confidence
threshold (0.35–0.5 works well). Class 0 = `car`; X models add class 1 =
`ambulance`. Runs in the browser with ONNX Runtime Web (WASM) — a live tester
ships with the project.

## Training

- Architecture: YOLOv8n (Ultralytics), fine-tuned from COCO pretrained weights.
- P dataset: 382 images from our own footage of 1:64 Hot Wheels F1 cars
  (Haas, Williams, Mercedes-AMG, Red Bull, Alpine liveries), including a
  dedicated close-cars set for the merging problem. Train/val 306/76.
- X dataset: P data + 137 external images (toy ambulances + toy cars).
  Sources and per-image licences: [SOURCES.md](SOURCES.md).
- Training scripts: [training/](training/). TURBO models are INT8-quantized
  builds of the 416px trainings.

## The system

SIGHT is the vision half of a smart traffic light: per-road car counts feed a
priority controller — emergency (ambulance) override first, then density-based
green time `clamp(count × 3s, 5s, 20s)`, with anti-starvation (max 2 consecutive
greens per road) — driving physical LEDs via Arduino over Web Serial.

## Licence

AGPL-3.0 — see [LICENSE](LICENSE). (YOLOv8/Ultralytics is AGPL-3.0; the dataset
and these trained weights are the author's own work, released under the same
terms.)

Built by **HPkings**.
