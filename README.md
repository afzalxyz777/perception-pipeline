# Robotics Perception Pipeline

A local perception pipeline that processes visual input and evolves into an object-detection and tracking
system, then integrates with ROS 2. Runs on a MacBook Air M1 (8 GB); no cloud GPU dependency.

> Status: in development (Raw-Dogg Sprint, Dec 2026). Sections below get filled as stages are completed.

## Stages
| Stage | Goals | Status |
|---|---|---|
| 1. Image ingestion | Load images; inspect dimensions, channels, dtypes; preprocess; handle invalid inputs; reproducible outputs | todo |
| 2. Deep learning | Images → tensors; model preprocessing; load & run a pretrained model; interpret outputs | todo |
| 3. Object detection | Bounding boxes & confidence; IoU & NMS; evaluate against ground truth | todo |
| 4. Video perception | Continuous video; per-frame detection; tracking; identity persistence | todo |
| 5. Performance evaluation | FPS & latency; bottlenecks; FP/FN analysis; quantitative report | todo |
| 6. Robotics integration | ROS 2 camera publisher + perception subscriber; publish detections; coordinate frames | todo |

## Layout
```
src/perception/   pipeline code (modules per stage)
tests/            test cases
configs/          experiment / model configs
data/             raw + sample inputs (large data not committed)
experiments/      experiment scripts & notes
results/          metrics/ and failure-cases/
docs/             architecture diagram, design notes
scripts/          CLI entry points
ros2_ws/          ROS 2 workspace (stage 6)
```

## Setup
_TODO: reproducible install + run instructions._

## Results
_TODO: FPS, latency, detection metrics, failure-case examples._

## Limitations
_TODO: state honestly (hardware limits, simulation vs. real robot, etc.)._

## Evidence checklist
- [ ] Clean repo · [ ] Reproducible instructions · [ ] Architecture diagram · [ ] Working demo
- [ ] Test cases · [ ] Quantitative results · [ ] Failure-case examples · [ ] Technical README
