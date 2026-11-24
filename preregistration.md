
# Research Analysis Preregistration

## 1. Research Topic
Drug Detection and Medicine Information System

## 2. Research Question
How accurately can an image-based drug detection
system identify medicine names from uploaded
medicine images compared with verified labels?

## 3. Research Hypotheses

H0 (Null Hypothesis):
The medicine identification accuracy is less
than or equal to the predefined target accuracy.

H1 (Alternative Hypothesis):
The medicine identification accuracy is greater
than the predefined target accuracy.

Target accuracy: 80% (provisional; justify and
finalize before examining test outcomes).

Significance level: 0.05.

## 4. Exclusion Rules
- Duplicate images will be excluded.
- Corrupted images will be excluded.
- Images without verified labels will be excluded.
- Images that cannot be visually assessed will
  be excluded using predefined criteria.
- Incorrect model predictions will not be excluded.

## 5. Data Transformations
- Resize images to consistent dimensions.
- Convert images into RGB format.
- Normalize pixel values.
- Check for duplicate images.
- Apply augmentation only to training images.

## 6. Statistical Analysis
- Calculate classification accuracy.
- Calculate precision.
- Calculate recall.
- Calculate F1-score.
- Generate a confusion matrix.
- Calculate a 95% confidence interval.
- Perform a one-sided binomial test against
  the predefined accuracy threshold.

## 7. Effect Sizes
- Overall accuracy.
- Cohen's kappa.
- Precision.
- Recall.
- F1-score.

## 8. Robustness Checks
- Evaluate different lighting conditions.
- Evaluate different image backgrounds.
- Evaluate slightly blurred images.
- Compare performance across medicine categories.
- Test on previously unseen images.

## 9. Dataset Splitting
Proposed split:
- 70% Training data
- 15% Validation data
- 15% Testing data

Use a fixed random seed and prevent duplicate
or near-duplicate images from crossing splits.

## 10. Reproducibility
- Record Python version.
- Record library versions.
- Save random seeds.
- Maintain the original dataset unchanged.
- Record all preprocessing decisions.
- Save analysis code and evaluation results.

## 11. Research Safety
The system is intended for informational
research and medicine image identification.
It will not prescribe medicines or recommend
dosages for patients.
## Preregistration Amendment – 22 November 2026

The initial research scope considered medicine-name identification from medicine images. The current implementation uses a synthetic dataset because no verified real-world image dataset has been selected.

The revised pilot experiment focuses on six synthetic visual categories: box, bottle, strip, round tablet, oval tablet and capsule.

The dataset contains 30 generated images, divided into training, validation and testing subsets using a fixed random seed.

The current experiment evaluates image generation, loading, preprocessing, dataset organization and synthetic-category classification.

Results from this pilot must not be interpreted as evidence of real-world medicine identification accuracy or medical reliability.

Any future use of real-world medicine images will require a separately documented study scope, suitable dataset permissions and an updated preregistration before evaluating model outcomes.
# Preregistration Amendment

**Amendment Date:** 24 November 2026

## 1. Reason for Amendment

The initial research plan focused on identifying medicine names from uploaded medicine images. However, a verified real-world medicine image dataset was not available for the current experiment.

Therefore, the experimental scope was revised to use artificially generated images for testing the image-processing and classification pipeline.

## 2. Revised Research Objective

To develop and evaluate a reproducible image-classification prototype that classifies synthetic medicine packaging and tablet/capsule illustrations into predefined visual categories.

## 3. Dataset Description

The synthetic dataset contains 30 artificially generated images across six categories:

**Packaging:**
- Box
- Bottle
- Strip

**Tablet and Capsule Illustrations:**
- Round Tablet
- Oval Tablet
- Capsule

## 4. Dataset Division

- Training: 18 images
- Validation: 6 images
- Testing: 6 images

A fixed random seed of 42 is used for reproducible dataset splitting.

## 5. Image Preprocessing

The following operations are applied:

- Image loading
- RGB colour conversion
- Resizing to 224 × 224 pixels
- Pixel normalization between 0 and 1
- Numerical class-label encoding

## 6. Classification Algorithm

A Support Vector Machine (SVM) with a linear kernel is used as the baseline classification algorithm.

## 7. Evaluation Metrics

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

## 8. Research Limitations

The experiment uses artificially generated illustrations rather than actual medicine images. Therefore, its findings apply only to the synthetic visual categories. The results cannot establish real-world medicine identification accuracy or medical reliability.

## 9. Research Integrity

This amendment documents the change in experimental scope. The original research plan is retained for transparency, and all experimental results will be reported according to the revised methodology.