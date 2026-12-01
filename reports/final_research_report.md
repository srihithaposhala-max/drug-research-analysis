# DRUG DETECTION AND MEDICINE INFORMATION: A DATA SCIENCE RESEARCH ANALYSIS

**Submitted by**: Poshala Srihitha
**Institution**: Nalla narsimha reddy education societys group of institutions
**Department:** Information Technology  
**Project Type:** Data Science Research Capstone  
**Submission Date:** 2/12/2026


# 1. TITLE PAGE

## Drug Detection and Medicine Information: A Data Science Research Analysis

This research project explores the application of data science, image processing, machine learning, statistical analysis, dimensionality reduction, clustering, and time-series forecasting in the context of drug detection and medicine information.

The study focuses on developing and evaluating experimental techniques for distinguishing predefined visual categories using synthetic image data. It also investigates numerical feature analysis and forecasting techniques to understand different aspects of data science applications.

**Research Domain:** Data Science and Machine Learning  
**Primary Language:** Python  
**Classification Algorithm:** Support Vector Machine (SVM)  
**Additional Techniques:** PCA, K-Means Clustering, Statistical Analysis and ARIMA

---

# 2. ABSTRACT AND KEYWORDS

## 2.1 Abstract

The identification and classification of medicines is an important area of research because medicine-related information plays a significant role in public awareness and pharmaceutical studies. Data science and machine learning provide opportunities to explore automated image classification and data analysis techniques.

This research explores image preprocessing, feature analysis, machine learning classification, statistical analysis, dimensionality reduction, clustering, and time-series forecasting within the context of drug detection and medicine information.

A baseline Support Vector Machine (SVM) model is implemented to examine six predefined visual categories: bottle, box, capsule, oval tablet, round tablet, and strip. Synthetic image data is used for the preliminary classification experiment. The study also includes statistical analysis of processing-time data, Principal Component Analysis (PCA), K-Means clustering, and ARIMA-based time-series forecasting.

The classification experiment reports preliminary performance results across the six categories. Additional experiments help examine numerical features, dimensionality reduction, clustering behaviour, and forecasting methods.

The research provides an experimental foundation for further investigation into medicine image classification. However, the use of synthetic images and the limited classification test set mean that the results cannot establish reliable real-world medicine identification. Further evaluation using verified and representative medicine image datasets is required.

## 2.2 Keywords

Drug Detection, Medicine Information, Data Science, Machine Learning, Image Processing, Support Vector Machine, PCA, Clustering, Statistical Analysis, ARIMA.

---

# 3. INTRODUCTION

## 3.1 Background

Medicines are available in different forms, including tablets, capsules, bottles, boxes, and strips. Identifying and understanding medicine-related information is important for pharmaceutical education, general awareness, and research.

Traditional medicine identification often depends on packaging information, labels, and reference databases. However, image processing and machine learning techniques provide an opportunity to study the automated classification of visual categories.

Data science combines data collection, preprocessing, analysis, modelling, and interpretation to discover useful patterns. Machine learning algorithms can learn patterns from data and use them to classify previously unseen samples.

This research explores these concepts through a series of experiments involving image classification, statistical analysis, dimensionality reduction, clustering, and time-series forecasting.

## 3.2 Problem Statement

Identifying visual categories from images and analysing related datasets can involve several challenges, such as variations in image quality, lighting, backgrounds, and feature representation.

Manual examination may also require time and domain knowledge. Machine learning techniques can be investigated as an approach to automate predefined visual classification tasks.

The main research challenge is to examine how image preprocessing and machine learning techniques distinguish predefined visual categories while also studying the behaviour of numerical data through statistical and analytical methods.

## 3.3 Motivation

The motivation behind this research is to explore how data science and artificial intelligence techniques can contribute to medicine-related research.

The study aims to:

- Explore image-based classification techniques.
- Understand how preprocessing affects image data.
- Investigate machine learning classification.
- Analyse numerical datasets using statistical methods.
- Reduce feature dimensions using PCA.
- Explore patterns through clustering.
- Study forecasting using ARIMA.
- Identify opportunities for future research in medicine information systems.

## 3.4 Scope of the Research

The research focuses on experimental analysis rather than a clinically validated medicine identification application.

The scope includes:

- Synthetic image generation and preprocessing.
- Classification of six predefined visual categories.
- Baseline SVM model development.
- Model performance evaluation.
- Statistical analysis of processing-time data.
- PCA and dimensionality reduction.
- K-Means clustering analysis.
- ARIMA time-series forecasting.
- Research documentation and result interpretation.

The study does not establish the safety, composition, dosage, or medical suitability of any medicine.

---

# 4. LITERATURE REVIEW

## 4.1 Introduction

Literature review is an important part of research because it helps understand existing approaches, techniques, findings, and limitations related to a research topic.

In medicine image classification and data science, different techniques have been explored for image preprocessing, feature extraction, classification, and pattern analysis.

## 4.2 Image Processing Techniques

Image processing involves modifying and analysing images to improve their quality and prepare them for further analysis.

Common image processing operations include:

- Image resizing.
- Image normalization.
- Noise reduction.
- Grayscale conversion.
- Feature extraction.
- Image enhancement.

These operations can help prepare image data for machine learning algorithms.

## 4.3 Machine Learning Classification

Machine learning classification techniques are used to assign input samples to predefined categories.

Support Vector Machine (SVM) is a supervised learning algorithm that identifies a decision boundary between different classes.

SVM is commonly studied in classification problems because it can work with numerical feature representations and different kernel functions.

Other classification approaches include:

- Decision Trees.
- Random Forest.
- K-Nearest Neighbours.
- Logistic Regression.
- Convolutional Neural Networks.

## 4.4 Dimensionality Reduction

Dimensionality reduction techniques reduce the number of variables while attempting to preserve important information.

Principal Component Analysis (PCA) transforms numerical features into a smaller set of principal components.

It can help simplify datasets, visualize patterns, and explore relationships between features.

## 4.5 Clustering Techniques

Clustering is an unsupervised learning approach used to group similar observations.

K-Means is a clustering algorithm that divides data into a selected number of clusters based on distances between observations and cluster centres.

The elbow method and silhouette score are commonly used to examine clustering performance and help select an appropriate number of clusters.

## 4.6 Time-Series Forecasting

Time-series forecasting analyses observations collected over time to estimate future values.

ARIMA (AutoRegressive Integrated Moving Average) is a statistical forecasting technique used for time-dependent data.

It combines autoregression, differencing, and moving-average components.

## 4.7 Research Gap

Existing research demonstrates the importance of image processing, machine learning, and statistical analysis in classification and data exploration.

However, experimental results obtained from synthetic datasets may not represent the complexity of real-world medicine images.

This study addresses an initial experimental scope by combining image classification with statistical analysis, PCA, clustering, and time-series forecasting.

Further research is required using larger, verified, and representative medicine image datasets.

## 4.8 Literature Survey References

The following details should be completed using the actual papers reviewed during this research.

**Paper 1 – Support Vector Machines**
- Title: Support-Vector Networks
- Authors: Corinna Cortes and Vladimir Vapnik
- Year: 1995
- Relevance: Explains Support Vector Machines (SVM), a machine-learning method used to separate data into categories. It supports the background for your SVM classification experiment.
- Reference: Cortes, C., & Vapnik, V. (1995). Support-vector networks. Machine Learning, 20, 273–297. https://doi.org/10.1007/BF00994018

**Paper 2 – Image Recognition**
- Title: Gradient-Based Learning Applied to Document Recognition
- Authors: Yann LeCun, Léon Bottou, Yoshua Bengio, and Patrick Haffner
- Year: 1998
- Relevance: Discusses image recognition and learning visual patterns. It provides background for image preprocessing and classification.
- Reference: LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. Proceedings of the IEEE, 86(11), 2278–2324. https://doi.org/10.1109/5.726791

**Paper 3 – Principal Component Analysis**
- Title: Principal Component Analysis: A Review and Recent Developments
- Authors: Ian T. Jolliffe and Jorge Cadima
- Year: 2016
- Relevance: Explains PCA, dimensionality reduction, and how complex numerical data can be represented using fewer components. It supports your PCA and clustering analysis.
- Reference: Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. Philosophical Transactions of the Royal Society A, 374(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202

---

# 5. RESEARCH QUESTION AND OBJECTIVES

## 5.1 Research Question

How effectively can image preprocessing and machine learning classification techniques distinguish predefined visual categories in a synthetic image dataset?

## 5.2 Primary Objective

The primary objective is to investigate the application of data science and machine learning techniques for experimental image classification and numerical data analysis in the context of drug detection and medicine information.

## 5.3 Specific Objectives

1. To explore image preprocessing techniques.
2. To generate and prepare synthetic image data.
3. To implement a baseline SVM classification model.
4. To evaluate classification performance using standard evaluation metrics.
5. To conduct statistical analysis of processing-time data.
6. To apply PCA for dimensionality reduction.
7. To investigate patterns using K-Means clustering.
8. To explore time-series forecasting using ARIMA.
9. To identify limitations and opportunities for future research.

## 5.4 Research Hypothesis

**Null Hypothesis (H0):** The investigated image preprocessing and machine learning approach does not demonstrate meaningful classification performance across the predefined synthetic visual categories.

**Alternative Hypothesis (H1):** The investigated image preprocessing and machine learning approach demonstrates the ability to distinguish the predefined synthetic visual categories in the experimental dataset.

These hypotheses are exploratory. A larger independent test dataset is needed for meaningful statistical conclusions.

---

# 6. DATASET DESCRIPTION

## 6.1 Dataset Overview

The research uses experimental datasets for image classification, numerical feature analysis, statistical analysis, and time-series forecasting.

Synthetic image data is used for the preliminary classification experiment. A separate numerical dataset is used for dimensionality reduction and clustering.

## 6.2 Image Classification Categories

The image classification experiment includes six predefined visual categories:

1. Bottle
2. Box
3. Capsule
4. Oval Tablet
5. Round Tablet
6. Strip

These categories represent visual packaging or medicine-form categories for the experimental classification task.

The categories should not be interpreted as verified medicine identities.

## 6.3 Numerical Dataset Description

The inspected numerical dataset contains 300 observations and eight numerical features.

| Parameter | Description |
|---|---|
| Total observations | 300 |
| Total features | 8 |
| Feature 1 | Feature_1 |
| Feature 2 | Feature_2 |
| Feature 3 | Feature_3 |
| Feature 4 | Feature_4 |
| Feature 5 | Feature_5 |
| Feature 6 | Feature_6 |
| Feature 7 | Feature_7 |
| Feature 8 | Feature_8 |
| Data type | Numerical |
| Target label in inspected dataframe | Not present |

The numerical dataset is used for dimensionality reduction and clustering experiments.

## 6.4 Data Preprocessing

Data preprocessing prepares raw or generated data for analysis.

The preprocessing activities include:

- Loading image data.
- Checking image paths.
- Generating synthetic images.
- Preparing numerical feature values.
- Applying suitable transformations.
- Checking data dimensions.
- Preparing data for model training and analysis.

## 6.5 Dataset Limitations

The image classification experiment uses synthetic image data rather than a large verified real-world medicine image collection.

The inspected numerical dataframe contains eight feature columns without a target-label column.

The datasets used for the different experiments have separate purposes and should not be treated as a single combined dataset.

---

# 7. RESEARCH METHODOLOGY

## 7.1 Research Design

This study follows an experimental data science research approach.

Different analytical methods are implemented to examine image classification, numerical feature analysis, statistical relationships, clustering behaviour, and forecasting.

## 7.2 Research Workflow

The research workflow consists of the following stages:

1. Research problem identification.
2. Dataset preparation.
3. Synthetic image generation.
4. Image preprocessing.
5. Feature preparation.
6. SVM model implementation.
7. Model evaluation.
8. Statistical analysis.
9. PCA and dimensionality reduction.
10. Clustering analysis.
11. Time-series forecasting.
12. Result interpretation and documentation.

## 7.3 Tools and Technologies

The following tools and technologies are used in the project.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical operations |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning and PCA |
| OpenCV | Image processing |
| Statsmodels | Statistical modelling and ARIMA |
| Joblib | Model serialization |
| Jupyter Notebook | Experimental analysis |
| Pytest | Software testing |

Only the libraries actually used in the implementation should be retained in the final technology list.

## 7.4 Evaluation Metrics

The classification model is evaluated using the following metrics:

**Accuracy:** Measures the proportion of correctly classified samples among all evaluated samples.

**Precision:** Measures the proportion of predicted positive samples that are correctly classified for a class.

**Recall:** Measures the proportion of actual samples of a class that are correctly identified.

**F1-Score:** Represents the harmonic mean of precision and recall.

These metrics help examine different aspects of classification performance.

---

# 8. MODEL IMPLEMENTATION

## 8.1 Image Preprocessing

Image preprocessing is performed to prepare image data for classification.

The process includes loading images, checking image validity, and applying suitable preprocessing operations.

The purpose of preprocessing is to provide a consistent input representation for subsequent machine learning experiments.

## 8.2 Feature Representation

The image data is converted into numerical representations that can be processed by machine learning algorithms.

Feature representation is important because machine learning models operate on numerical inputs.

The exact feature extraction procedure should be documented according to the implemented source code.

## 8.3 Support Vector Machine Classification

A baseline Support Vector Machine model is implemented for the classification experiment.

SVM is a supervised learning algorithm that attempts to identify boundaries between different classes.

The model is trained using the prepared feature data and evaluated using the available test samples.

## 8.4 Model Storage

The trained baseline model is stored using Joblib.

**Model file:**

`reports/models/baseline_svm.joblib`

Saving the model allows it to be loaded later without repeating the training process.

## 8.5 Implementation Environment

The project is implemented using Python and a virtual environment.

Jupyter notebooks are used for experimentation, visualization, statistical analysis, dimensionality reduction, clustering, and forecasting.

The source code, notebooks, test files, and reports are organized into separate project directories.

---

# 9. EXPERIMENTAL RESULTS

## 9.1 Classification Results

The baseline SVM classification experiment evaluates six predefined visual categories.

The classification report contains the following results:

| Class | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| Bottle | 1.00 | 1.00 | 1.00 | 1 |
| Box | 1.00 | 1.00 | 1.00 | 1 |
| Capsule | 1.00 | 1.00 | 1.00 | 1 |
| Oval Tablet | 1.00 | 1.00 | 1.00 | 1 |
| Round Tablet | 1.00 | 1.00 | 1.00 | 1 |
| Strip | 1.00 | 1.00 | 1.00 | 1 |

## 9.2 Overall Classification Performance

The classification report shows the following results:

| Evaluation Metric | Reported Value |
|---|---:|
| Accuracy | 1.00 |
| Macro Average Precision | 1.00 |
| Macro Average Recall | 1.00 |
| Macro Average F1-Score | 1.00 |
| Weighted Average Precision | 1.00 |
| Weighted Average Recall | 1.00 |
| Weighted Average F1-Score | 1.00 |
| Total Test Samples | 6 |

## 9.3 Interpretation of Results

The classification report indicates that all six test samples were correctly classified in the reported evaluation.

Each category has a support value of one, meaning only one test sample was evaluated for each category.

Although the reported metrics are 1.00, the small test set is insufficient to establish the generalization ability of the model.

The results should therefore be interpreted as preliminary experimental observations rather than evidence of reliable real-world medicine identification.

## 9.4 Confusion Matrix

The confusion matrix provides a comparison between actual and predicted class labels.

It helps identify correct classifications and possible misclassifications.

The actual confusion matrix values should be obtained from:

`reports/results/confusion_matrix.csv`

**Figure 1: SVM Classification Confusion Matrix**

![Confusion Matrix](figures/confusion_matrix_heatmap.png)



## 9.5 Model Performance Summary

The model performance metrics are stored in:

`reports/results/metrics.json`

The corresponding research summary table is available in:

`reports/tables/model_performance_summary.csv`

These files provide the recorded evaluation results for the implemented baseline model.

---

# 10. STATISTICAL ANALYSIS

## 10.1 Introduction

Statistical analysis is performed to understand patterns, distributions, and relationships in numerical experimental data.

The statistical analysis notebook investigates processing-time measurements under different experimental conditions.

## 10.2 Processing-Time Distribution

The distribution of processing time is analysed to understand the frequency and spread of processing-time observations.

A histogram is used to visualize the distribution of processing-time values across the methods represented in the dataset.

**Figure 2: Distribution of Processing Time by Method**

![Distribution of Processing Time](figures/distribution_processing_time.png)



## 10.3 Processing-Time Comparison

A box plot is used to examine processing-time variation under different lighting and background conditions.

Box plots help visualize the median, spread, and potential outliers in numerical observations.

**Figure 3: Processing Time by Lighting and Background**

![Processing Time Boxplot](figures/processing_time_boxplot.png)



## 10.4 Statistical Interpretation

The statistical analysis provides a visual understanding of the distribution and variation of processing-time measurements.

The results can help identify differences between experimental conditions.

Actual numerical comparisons and conclusions should be based on the calculated statistics from the notebook.

---

# 11. DIMENSIONALITY REDUCTION AND CLUSTERING ANALYSIS

## 11.1 Introduction

Dimensionality reduction and clustering are used to explore numerical datasets and identify patterns in feature space.

This research uses Principal Component Analysis and K-Means clustering for experimental analysis.

## 11.2 Principal Component Analysis

Principal Component Analysis (PCA) is a dimensionality reduction technique that transforms correlated numerical variables into a smaller set of principal components.

The components are ordered according to the amount of variance they explain.

PCA helps simplify numerical datasets and supports visualization of high-dimensional data.

## 11.3 PCA Scree Plot

The scree plot shows the explained variance associated with the principal components.

It helps understand how much information is represented by each component.

**Figure 4: PCA Scree Plot**

![PCA Scree Plot](figures/pca_scree_plot.png)


## 11.4 PCA Two-Dimensional Visualization

The two-dimensional PCA visualization represents observations using the first two principal components.

This visualization helps examine the distribution of observations in a reduced feature space.

**Figure 5: PCA Two-Dimensional Visualization**
![PCA 2D Visualization](figures/pca_2d_visualization.png)



## 11.5 K-Means Clustering

K-Means is an unsupervised learning algorithm that groups observations into a predefined number of clusters.

The algorithm assigns observations to clusters based on their distance from cluster centres.

The clustering experiment explores possible groupings in the numerical feature dataset.

## 11.6 Elbow Method

The elbow method examines the within-cluster sum of squares for different values of K.

It helps identify a possible number of clusters by examining changes in the inertia values.

**Figure 6: Elbow Method**

![Elbow Method](figures/elbow_method.png)

## 11.7 Silhouette Score Analysis

The silhouette score evaluates how well observations fit within their assigned clusters compared with other clusters.

A higher silhouette score generally indicates better separation and cohesion.

**Figure 7: Silhouette Score Analysis**

![Silhouette Score Analysis](figures/silhouette_score_analysis.png)



## 11.8 Interpretation

PCA and clustering provide additional methods for exploring numerical feature data.

The visualizations help examine dimensionality reduction and possible group structures.

The results should be interpreted according to the actual outputs of the notebook. Since the inspected numerical dataframe does not contain class labels, the clustering groups should not automatically be interpreted as medicine categories.

---

# 12. TIME-SERIES FORECASTING USING ARIMA

## 12.1 Introduction

Time-series forecasting is a statistical approach used to study observations collected over time and estimate future values.

This research includes an exploratory forecasting experiment using the ARIMA model.

## 12.2 ARIMA Model

ARIMA stands for AutoRegressive Integrated Moving Average.

It consists of three main components:

- AutoRegressive (AR): Uses relationships with previous observations.
- Integrated (I): Applies differencing to help achieve stationarity.
- Moving Average (MA): Uses previous forecast errors.

The model is commonly represented as ARIMA(p,d,q), where p, d, and q represent its model parameters.

## 12.3 Forecasting Methodology

The time-series forecasting experiment follows these general stages:

1. Load the time-series dataset.
2. Inspect the time-dependent observations.
3. Prepare the data.
4. Examine the time-series behaviour.
5. Apply the ARIMA model.
6. Generate forecasts.
7. Evaluate and interpret the results.

The exact model parameters and evaluation metrics should be taken from the implemented notebook.

## 12.4 Forecasting Results

The forecasting results are obtained from:

`notebooks/time_series_forecasting_arima.ipynb`

[![ARIMA Forecast](figures/arima_forecast.png)

**Figure 7:** ARIMA Forecasting Results]

The forecast should be interpreted according to the time-series data and evaluation results used in the experiment.

## 12.5 Interpretation

The ARIMA experiment demonstrates the application of statistical forecasting methods to time-dependent data.

It is a separate analytical experiment and does not measure or establish the accuracy of the image classification model.

---

# 13. DISCUSSION AND LIMITATIONS

## 13.1 Discussion

The research explores several data science techniques within a medicine-related research context.

The baseline SVM experiment demonstrates classification results for six predefined visual categories using synthetic image data.

Statistical analysis provides an understanding of processing-time distributions and variations under different experimental conditions.

PCA and clustering provide methods for exploring numerical features and identifying possible patterns in the dataset.

The ARIMA experiment demonstrates the application of time-series forecasting to a separate analytical task.

Together, these experiments provide an opportunity to understand different stages of a data science research workflow.

## 13.2 Research Limitations

The study has several limitations.

### 1. Synthetic Image Dataset

The image classification experiment uses synthetic image data. Synthetic images may not represent the appearance and variations found in real-world medicine images.

### 2. Limited Test Samples

The classification evaluation contains only six test samples, with one sample per category.

This small test set is insufficient to establish reliable generalization performance.

### 3. Real-World Image Variations

Actual medicine images may contain variations in lighting, orientation, image quality, packaging, background, and appearance.

These variations require further investigation.

### 4. Limited Numerical Dataset Information

The inspected numerical dataset contains eight feature columns and does not include a target-label column.

Therefore, its clustering results cannot automatically be interpreted as medicine classifications.

### 5. Need for Independent Validation

The model requires further evaluation using larger, representative, and independently collected datasets.

### 6. Medical Information Reliability

A visual classification result alone cannot establish a medicine's identity, composition, dosage, intended use, or safety.

Such information requires verification using reliable pharmaceutical and medical sources.

## 13.3 Ethical and Practical Considerations

Medicine-related applications require particular care because incorrect information may affect health-related decisions.

Any future medicine information system should use verified sources, communicate uncertainty, and avoid presenting experimental predictions as confirmed medical information.

The current research is an experimental data science study and is not a clinically validated medicine identification or decision-support system.

---

# 14. CONCLUSION AND FUTURE WORK

## 14.1 Conclusion

This research investigated the application of data science and machine learning techniques in the context of drug detection and medicine information.

A baseline SVM classification model was implemented to examine six predefined visual categories using synthetic image data.

The classification report recorded 1.00 precision, recall, and F1-score for all six categories. However, the evaluation included only one test sample per category, so the results are preliminary and cannot establish real-world reliability.

The research also explored statistical analysis of processing-time data, dimensionality reduction using PCA, clustering through K-Means, and time-series forecasting using ARIMA.

The experiments provided practical experience with data preprocessing, model implementation, evaluation, visualization, and research documentation.

Overall, the project establishes an initial experimental foundation for further research into image classification and data analysis related to medicine information.

## 14.2 Future Work

The following improvements can be considered in future research:

1. Collect or use verified real-world medicine image datasets.
2. Increase the number and diversity of image samples.
3. Evaluate the model using a larger independent test dataset.
4. Investigate additional machine learning and deep learning classification techniques.
5. Improve preprocessing for different image conditions.
6. Compare the performance of different classification algorithms.
7. Investigate more advanced feature extraction techniques.
8. Validate medicine-related information using reliable pharmaceutical sources.
9. Improve model evaluation and uncertainty reporting.
10. Explore the development of a reliable medicine information application after appropriate validation.

Future work should focus on improving data quality, model reliability, and independent evaluation before considering practical deployment.

---

# 15. REFERENCES

The references section should include the actual research papers, books, and technical documentation used during the project.

Use the following format as a guide.

## 15.1 Research Papers

**Paper 1 – Support Vector Machines**

- Title: Support-Vector Networks
- Authors: Corinna Cortes and Vladimir Vapnik
- Year: 1995
- Relevance: Explains Support Vector Machines (SVM), a machine-learning method used to separate data into categories. It supports the background for your SVM classification experiment.
- Reference: Cortes, C., & Vapnik, V. (1995). Support-vector networks. Machine Learning, 20, 273–297. https://doi.org/10.1007/BF00994018


**Paper 2 – Image Recognition**

- Title: Gradient-Based Learning Applied to Document Recognition
- Authors: Yann LeCun, Léon Bottou, Yoshua Bengio, and Patrick Haffner
- Year: 1998
- Relevance: Discusses image recognition and learning visual patterns. It provides background for image preprocessing and classification.
- Reference: LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. Proceedings of the IEEE, 86(11), 2278–2324. https://doi.org/10.1109/5.726791


**Paper 3 – Principal Component Analysis**

- Title: Principal Component Analysis: A Review and Recent Developments
- Authors: Ian T. Jolliffe and Jorge Cadima
- Year: 2016
- Relevance: Explains PCA, dimensionality reduction, and how complex numerical data can be represented using fewer components. It supports your PCA and clustering analysis.
- Reference: Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. Philosophical Transactions of the Royal Society A, 374(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202

## 15.2 Technical Documentation

[4] Scikit-learn Documentation, "Support Vector Machines," https://scikit-learn.org/stable/modules/svm.html

[5] Scikit-learn Documentation, "Principal Component Analysis," https://scikit-learn.org/stable/modules/decomposition.html

[6] Scikit-learn Documentation, "Clustering," https://scikit-learn.org/stable/modules/clustering.html

[7] Statsmodels Documentation, "Time Series Analysis," https://www.statsmodels.org/

[8] OpenCV Documentation, https://docs.opencv.org/

[9] Pandas Documentation, https://pandas.pydata.org/docs/

[10] NumPy Documentation, https://numpy.org/doc/

---

**END OF RESEARCH REPORT**