# SYNTHETIC IMAGE-BASED MEDICINE PACKAGING AND TABLET SHAPE CLASSIFICATION

## 1. Abstract

This research presents a reproducible image-classification prototype designed to classify synthetic medicine packaging and tablet/capsule illustrations into predefined visual categories. The system uses artificially generated images representing boxes, bottles, strips, round tablets, oval tablets and capsules. Image preprocessing techniques such as RGB conversion, resizing and pixel normalization are applied to prepare the images for classification. A Support Vector Machine (SVM) algorithm is used as a baseline classification model. The dataset is divided into training, validation and testing subsets using a fixed random seed to support reproducibility. Model performance is evaluated using accuracy, precision, recall, F1-score and a confusion matrix. Automated tests are also performed to verify image generation, loading, preprocessing and dataset organization. The experiment demonstrates the implementation of a reproducible image-processing and classification workflow. Since the dataset consists of synthetic illustrations, the results are limited to the artificial image categories and cannot establish the identification accuracy of real medicines.

## 2. Introduction

Image classification is an important application of machine learning and computer vision. It involves analysing digital images and assigning them to predefined categories. This research explores a synthetic image-classification workflow for medicine-package and tablet/capsule-shaped illustrations. The prototype demonstrates how images can be generated, processed, organized and classified using Python-based machine-learning techniques.

## 3. Problem Statement

Developing a reliable image-classification workflow requires proper image preprocessing, dataset organization, model training and evaluation. This project addresses these software-development requirements using a controlled synthetic dataset representing different packaging and tablet/capsule shapes.

## 4. Research Question

How effectively can an image-processing prototype classify synthetic medicine packaging and tablet/capsule illustrations into predefined visual categories?

## 5. Research Objectives

- Generate a synthetic image dataset.
- Organize images into predefined visual categories.
- Apply image preprocessing techniques.
- Develop a baseline SVM classification model.
- Evaluate model performance using standard metrics.
- Establish a reproducible experimental workflow.

## 6. Research Methodology

The research follows a structured experimental workflow:

1. Synthetic image generation.
2. Dataset organization.
3. Image preprocessing.
4. Dataset splitting.
5. Model development.
6. Model evaluation.
7. Results analysis.
8. Reproducibility verification.

## 7. Dataset Description

The experiment uses 30 artificially generated images across six visual categories.

**Packaging categories:**
- Box
- Bottle
- Strip

**Tablet/capsule illustration categories:**
- Round tablet
- Oval tablet
- Capsule

**Dataset division:**
- Training: 18 images
- Validation: 6 images
- Testing: 6 images

The dataset is generated using Python and Pillow.

## 8. Image Preprocessing

The following preprocessing operations are applied:

- Image loading.
- Conversion from BGR to RGB where OpenCV is used.
- Image resizing.
- Pixel normalization between 0 and 1.
- Numerical encoding of class labels.

The preprocessing pipeline produces images with a target size of 224 × 224 pixels and three colour channels.

## 9. Algorithm Used

**Support Vector Machine (SVM)**

SVM is a supervised machine-learning algorithm used for classification. In this project, resized image pixel values are used as input features. A linear SVM classifier is trained using the training subset.

## 10. Experimental Results

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

**Actual experimental values must be inserted from `reports/results/metrics.json`.**

## 11. Results and Discussion

The evaluation results are used to understand how the baseline model classifies the six synthetic visual categories. The confusion matrix helps identify categories that are incorrectly classified. The findings are interpreted within the limitations of the synthetic dataset.

## 12. Limitations

- The dataset contains only 30 synthetic images.
- The images are artificially generated.
- The dataset does not represent real medicine products.
- The experiment does not verify medicine names or ingredients.
- The results cannot be generalized to real-world medicine identification.
- The small dataset is insufficient for establishing reliable model generalization.

## 13. Conclusion

This research successfully demonstrates a reproducible synthetic image-classification workflow using Python, image preprocessing techniques and a baseline SVM model. It covers synthetic dataset generation, data organization, preprocessing, training, evaluation and automated testing. The experiment provides a foundation for further research using appropriately licensed and verified image datasets.

## 14. Future Scope

- Expand the synthetic dataset with more visual variations.
- Explore additional image-classification algorithms.
- Investigate OCR using fictional package labels.
- Study larger, appropriately licensed image datasets in future research.
- Evaluate the system using independently collected and verified data if suitable permissions and research safeguards are available.

## 15. References

Add the research papers, books and technical documentation actually consulted during this project. Include complete author names, publication titles, year and DOI or official URL where available.