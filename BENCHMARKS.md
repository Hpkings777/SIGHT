# SIGHT 2.6 — Benchmark (2026-12-05)
All detection tests: confidence 0.25, NMS IoU 0.45, decoder identical to the tester app
(onnxruntime-web 1.20.1, letterbox preprocess). Latency measured in Node/WASM on this VM —
absolute numbers are far slower than native/phone inference; use them as RELATIVE comparisons.

## Training metrics (each model's own val split)
P models validated on v3-ours val (76 imgs, our data only). X models validated on the mixed
X val (96 imgs = 76 ours + 20 external; much harder: dense shelf displays, tiny museum cars).

| Model | File shipped | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---|---|---|---|
| P-TURBO (416, INT8) | best_int8.onnx (3.4MB) | 0.9821 | 0.8489 | 0.9431 | 0.9706 |
| P-MAX (960, FP32) | best.onnx (12.7MB) | 0.9703 | 0.8493 | 0.9371 | 0.9926 |
| X-TURBO (416, INT8) | best_int8.onnx (3.4MB) | 0.7146 | 0.5569 | 0.7672 | 0.7374 |
| X-MAX (960, FP32) | best.onnx (12.7MB) | 0.7514 | 0.6231 | 0.9055 | 0.7280 |

## Merging test — close-cars video frames with 2+ cars (71 frames, ground-truth counts)
Score = % of frames where detected car count exactly equals the true count.
| Model | Exact | Score |
|---|---|---|
| P-TURBO | 53/71 | **74.6%** |
| P-MAX | 51/71 | 71.8% |
| X-MAX | 45/71 | 63.4% |
| X-TURBO | 12/71 | 16.9% |

## Hallucination test — 3 verified car-free frames
| Model | False boxes | Per frame |
|---|---|---|
| P-TURBO | 0 | 0 |
| P-MAX | 0 | 0 |
| X-MAX | 0 | 0 |
| X-TURBO | 4 | 1.33 |

## Ambulance spot-check — 4 held-out toy ambulances (never trained on), X models only
| Model | Detected as ambulance | Best confidences |
|---|---|---|
| X-MAX | **4/4** | 91% / 79% / 42% / 28% |
| X-TURBO | 1/4 | 65% (others read as car or missed) |

## Latency (Node onnxruntime-web WASM, this VM, mean of 30 frames)
| Model | ms/frame | ~FPS | vs slowest |
|---|---|---|---|
| X-TURBO | 228 | 4.4 | 7.7x faster |
| P-TURBO | 304 | 3.3 | 5.8x faster |
| X-MAX | 1325 | 0.8 | 1.3x |
| P-MAX | 1758 | 0.6 | 1.0x |

## Verdict
- **P-TURBO is the best all-rounder for the actual demo**: top merging score, zero hallucinations,
  joint-best mAP, 3.4MB, ~6x faster than P-MAX. The 416px fear was unfounded on our data.
- P-MAX has the best recall (0.9926) — safest if missing a car is worse than a slow frame.
- X-MAX is the only model that reliably knows an ambulance (4/4 held-out) with zero hallucinations —
  the right pick once the ambulance matters more than raw car counting.
- X-TURBO is the weak one: external data at 416px hurt our-domain counting (16.9% merging) and it
  hallucinates on empty frames (1.33/frame). Not recommended for the demo.
- Caveat: merging ground truth came from visual-grounding counts; a few frames may be off by one
  car at the edges — the ranking is computed identically for all four models, so it is fair.
