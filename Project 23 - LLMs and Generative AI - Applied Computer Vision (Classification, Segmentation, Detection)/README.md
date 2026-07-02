# Applied Deep Learning — Image Classification, Segmentation, and Object Detection

**Term:** Term 5 · **Subject:** LLMs and Generative AI

## Situation / Objective
A four-part computer vision assignment covering the range of applied deep learning tasks beyond simple classification: transfer learning, fine-tuning, image segmentation, and object detection.

## Task
- **Part A/B:** Train a 15-class image classifier (805 images, 40 train / rest test per class) using pretrained ResNet18, DenseNet121, and VGG19 as feature extractors, then fine-tune VGG19 and compare.
- **Part C:** Train a UNet for nuclei segmentation, then fine-tune a ResNet-18 backbone for the same task.
- **Part D:** Fine-tune a Faster R-CNN for object detection.

## Actions
- Set up a reproducible Colab/GPU environment and verified the required per-class train/test split for the classification task.
- Trained ResNet18, DenseNet121, and VGG19 as fixed feature extractors and evaluated per-class precision/recall on the held-out test set.
- Fine-tuned VGG19 (unfrozen last conv block, lower backbone LR / higher classifier LR) and compared its performance against the feature-extraction runs.
- Built a UNet segmentation pipeline (dataset/dataloader setup, training loop) for nuclei segmentation, then fine-tuned a ResNet-18 backbone on the same task.
- Set up and fine-tuned a Faster R-CNN model for object detection, including the full training/evaluation utility setup.

## Results / Summary
A per-class precision/recall comparison across three pretrained CNN backbones for classification, a fine-tuned VGG19 variant showing the effect of partial unfreezing, a working UNet/ResNet-18 nuclei segmentation model, and a fine-tuned Faster R-CNN object detector — covering four distinct computer vision task types in one assignment.

## Repository contents
- `Final Submission/cnn_transfer_learning_15class_classification.ipynb` — ResNet18/DenseNet121/VGG19 feature-extraction comparison (Part A).
- `Final Submission/vgg19_finetuning_15class_classification.ipynb` — VGG19 fine-tuning (Part B).
- `Final Submission/unet_resnet18_nuclei_segmentation.ipynb` — UNet training and ResNet-18 fine-tuning for nuclei segmentation (Part C).
- `Final Submission/faster_rcnn_object_detection.ipynb` — Faster R-CNN fine-tuning for object detection (Part D).

> **Note:** The image datasets themselves were not included per the no-data-sources policy for this repo.
