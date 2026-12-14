---
name: computer-vision-pipelines
description: "Use when building or reviewing computer vision pipelines for image and video classification, detection, or segmentation: data, labeling, training, evaluation, deployment, and privacy. Use para construir ou revisar pipelines de visão computacional para classificação, detecção ou segmentação de imagens e vídeo: dados, rotulagem, treino, avaliação, implantação e privacidade."
---

# Computer vision pipelines

This skill covers **models that interpret images and video**. See [document-extraction-and-validation](../document-extraction-and-validation/SKILL.md) for document fields, [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) for label quality, [machine-learning-development](../machine-learning-development/SKILL.md) for the model lifecycle, [image-production-and-editing](../image-production-and-editing/SKILL.md) for image editing, and [video-privacy-and-redaction](../video-privacy-and-redaction/SKILL.md) for protecting people in video.

## Part 1 — Reading and planning

1. Define the task (classification, object detection, segmentation, counting, or measurement), the decision it supports, error costs, latency, target hardware, and required accuracy. Check whether a simple rule, existing service, or pretrained model can solve it before training a custom model.
2. Inventory real capture conditions, including lighting, angle, resolution, camera, noise, variations across sites and times, rare classes, and personal data such as faces and license plates. Establish a lawful basis and obtain consent as applicable. Minimize retained data.
3. Plan annotation guidelines, examples, and annotator agreement using [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md). Select labels suited to the task, such as boxes, masks, or classes.
4. Prevent evaluation leakage by splitting by scene, site, or day. Select per-class metrics such as precision, recall, detection mAP, or segmentation IoU. Include challenging examples and adverse conditions.

In **read-only mode**, deliver findings about the existing pipeline using `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Fine-tune a pretrained model on your data. Use augmentations that reflect real changes in lighting, rotation, or blur and preserve label meaning.
2. Evaluate by class and capture condition. Inspect image-level errors, correct labels and data, and run the held-out evaluation at the end. Measure performance for a subgroup and in environments outside training.
3. Optimize quantization, input size, and batching for the target runtime. Measure accuracy and latency together and test on physical devices with the actual camera.
4. Version the deployed model and preprocessing. Use configurable confidence thresholds, a human review path for uncertain cases, and rollback to the previous version.
5. Protect privacy by processing at the edge when practical, blurring or discarding unnecessary faces and plates, defining retention, and controlling access to images.
6. Monitor prediction and confidence distributions, changes in cameras or lighting, and samples reviewed by people. Schedule retraining.

## Deliverables

Deliver the task and metrics, data and capture conditions, evaluation by class and condition, versioned model and preprocessing, thresholds and review flow, privacy and monitoring plans, and limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To detect missing hard hats on construction sites, fine-tune a detector with images from multiple sites and time periods. Split by site, measure recall in low light, blur faces unrelated to detection, and route low-confidence cases for human review.

## Related skills

- [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) for annotation guidance and agreement.
- [machine-learning-development](../machine-learning-development/SKILL.md) for training, deployment, and monitoring.
- [video-privacy-and-redaction](../video-privacy-and-redaction/SKILL.md) for protecting people in images and video.

In a partial installation, apply the equivalent minimum checks and record any pending work.
