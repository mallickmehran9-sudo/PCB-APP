# PCB-APP
# PCB Defect Detector

A web app that detects manufacturing defects in bare PCB images using YOLOv8.

**Live app:** https://pcb-app-delbd3iydta3pa2mo6gqjm.streamlit.app/

## Defects detected
Missing hole, mouse bite, open circuit, short, spur, spurious copper

## How it works
1. Upload a PCB photo.
2. The YOLOv8 model finds possible defects.
3. The app draws boxes with the defect name and confidence score.

## Tech used
Python, YOLOv8 (Ultralytics), Streamlit, Google Colab

## Dataset
PKU PCB Defect Dataset (Kaggle: akhatova/pcb-defects)

## Results (test set)
| Precision | Recall | mAP50 |
|-----------|--------|-------|
| 0.864 | 0.948 | 0.967 |

Tested on 60 images of one unseen PCB (303 defects). mAP50-95: 0.524.
Weak point: precision for "short" is only 0.295 (many false alarms).

## Limitations
- Trained on clean dataset images, so phone photos may give poor results.
- It can report false defects.
- Only visible bare-PCB defects are covered.
