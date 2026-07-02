# ISB AMPBA — Projects Repository

This repository contains code-based projects and technical builds completed during my ISB Advanced Management Programme in Business Analytics (AMPBA), spanning the Foundation Term through Term 5.

This is a curated subset, limited to work with an actual technical artifact behind it — notebooks, R/Python/PySpark scripts, a deployed app, an Excel optimization model, or a modeled ontology. No written reports, Word docs, PDFs, slide decks, or raw datasets are included — only code, and diagrams/schemas that are direct outputs of that code.

Each project folder also has its own detailed README (Situation / Task / Actions / Results) alongside the code actually submitted — the summaries below are a quick-reference index.

## Table of Contents

- [Project 01: Data Collection & Pre-Processing — API-based Profile Generation](<Project 01 - Data Collection and Pre-Processing - API-based Profile Generation>)
- [Project 02: Descriptive Statistics Using R](<Project 02 - Descriptive Statistics Using R>)
- [Project 03: Introduction to Probability](<Project 03 - Introduction to Probability>)
- [Project 04: Big Data Management — PySpark Core and Spark SQL](<Project 04 - Big Data Management - PySpark Core and Spark SQL>)
- [Project 05: Unsupervised Learning — Mall of America and Sectoral Segmentation](<Project 05 - Unsupervised Learning - Mall of America and Sectoral Segmentation>)
- [Project 06: Optimization — Merton Truck Case Study](<Project 06 - Optimization - Merton Truck Case Study>)
- [Project 07: Statistical Analysis 1 — EDA and Data Cleaning](<Project 07 - Statistical Analysis 1 - EDA and Data Cleaning>)
- [Project 08: Advanced Optimization and Simulation — The Gentle Lentil Case Study](<Project 08 - Advanced Optimization and Simulation - The Gentle Lentil Case Study>)
- [Project 09: MLOps — Bank Marketing Prediction with AWS Deployment](<Project 09 - MLOps - Bank Marketing Prediction with AWS Deployment>)
- [Project 10: Supervised Learning — Decision Trees and Classifier Benchmarking on TMNIST](<Project 10 - Supervised Learning - Decision Trees and Classifier Benchmarking on TMNIST>)
- [Project 11: Unsupervised Learning — Anomaly Detection, PageRank Movie Ranking and Recommenders](<Project 11 - Unsupervised Learning - Anomaly Detection, PageRank Movie Ranking and Recommenders>)
- [Project 12: Statistical Analysis 2 — Wage, IQ and Education Regression](<Project 12 - Statistical Analysis 2 - Wage, IQ and Education Regression>)
- [Project 13: Advanced Statistical Analysis — Telecom Customer Churn](<Project 13 - Advanced Statistical Analysis - Telecom Customer Churn>)
- [Project 14: Contemporary Topics 2 — Enterprise Knowledge Graph Ontology](<Project 14 - Contemporary Topics 2 - Enterprise Knowledge Graph Ontology>)
- [Project 15: Deep Learning — Backprop, Churn NN, Spam RNN and Transfer Learning](<Project 15 - Deep Learning - Backprop, Churn NN, Spam RNN and Transfer Learning>)
- [Project 16: Forecasting Analysis — Walmart Retail Sales Time Series](<Project 16 - Forecasting Analysis - Walmart Retail Sales Time Series>)
- [Project 17: ML Supervised Learning 2 — TMNIST Classifier Comparison](<Project 17 - ML Supervised Learning 2 - TMNIST Classifier Comparison>)
- [Project 18: Foundation Project — US Oil Production Forecasting (SARIMAX, AWS)](<Project 18 - Foundation Project - US Oil Production Forecasting (SARIMAX, AWS)>)
- [Project 19: Marketing and Customer Analytics — Product Optimization and Segmentation](<Project 19 - Marketing and Customer Analytics - Product Optimization and Segmentation>)
- [Project 20: NLP and LLMs — Transformers, RAG and Text Classification](<Project 20 - NLP and LLMs - Transformers, RAG and Text Classification>)
- [Project 21: Pricing and Demand Analytics — Aravind Eye Care Case Study](<Project 21 - Pricing and Demand Analytics - Aravind Eye Care Case Study>)
- [Project 22: Capstone — OpsIntel AI IT Operations Platform](<Project 22 - Capstone - OpsIntel AI IT Operations Platform>)
- [Project 23: LLMs and Generative AI — Applied Computer Vision (Classification, Segmentation, Detection)](<Project 23 - LLMs and Generative AI - Applied Computer Vision (Classification, Segmentation, Detection)>)

## Projects

### [Project 01: Data Collection & Pre-Processing — API-based Profile Generation](<Project 01 - Data Collection and Pre-Processing - API-based Profile Generation>)
**Files**
- `api_data_collection_profile_generation.ipynb`

**Overview**
Sourced data live from a public REST API (rather than a static file) and prepared it for analysis — pulling 5,000 synthetic user profiles and engineering a derived age field.

**Key learnings**
- Calling and validating a live REST API in a loop (response-code checks before parsing)
- Parsing JSON responses into a pandas dataframe
- Feature engineering a derived field (age) from raw API data

### [Project 02: Descriptive Statistics Using R](<Project 02 - Descriptive Statistics Using R>)
**Files**
- `Descriptive Statistics Using R Individual Assignment Solution.R`

**Overview**
Built fluency with R for summarizing and interpreting a dataset — central tendency, spread, and shape statistics — before any modeling was attempted.

**Key learnings**
- Computing and interpreting descriptive statistics in base R
- Visualizing distributions to support a written interpretation

### [Project 03: Introduction to Probability](<Project 03 - Introduction to Probability>)
**Files**
- `ITP Individual Assignment Code related answers_REDACTED.Rmd`
- `ITP-Individual-Assignment-Code-related-answers_REDACTED.html`

**Overview**
Solved a set of core probability problems (distributions, conditional probability, expectation) analytically, then cross-checked every answer numerically.

**Key learnings**
- Applying core probability concepts to solve structured problems
- Verifying analytical answers via coded simulation in R
- Producing a reproducible, knitted R Markdown report

### [Project 04: Big Data Management — PySpark Core and Spark SQL](<Project 04 - Big Data Management - PySpark Core and Spark SQL>)
**Files**
- `Final/pyspark_core_rdd_transactions_analysis.ipynb`
- `Final/pyspark_sql_olympics_medal_analysis.py`
- `MovieRecommendations.py`

**Overview**
Demonstrated distributed data processing at scale using Apache Spark — contrasting low-level RDD operations against declarative Spark SQL — plus a follow-on movie recommender exploration.

**Key learnings**
- Writing RDD-based transformations (map/reduce-style aggregation) with Spark Core
- Writing declarative Spark SQL queries against a large dataset
- Building a collaborative-filtering movie recommender on MovieLens 100k

### [Project 05: Unsupervised Learning — Mall of America and Sectoral Segmentation](<Project 05 - Unsupervised Learning - Mall of America and Sectoral Segmentation>)
**Files**
- `Final submission/mall_visitor_behavioral_segmentation.ipynb`
- `Final submission/pharma_company_segmentation_part1.ipynb`
- `Final submission/pharma_company_segmentation_part2.ipynb`

**Overview**
Two segmentation problems: grouping mall visitors by device dwell-time/engagement from a real device-tracking dataset (7,705 devices), and grouping pharmaceutical companies by financial performance using ratios sourced from Screener.in.

**Key learnings**
- K-means clustering with the elbow method and silhouette score to choose cluster count
- Cleaning and filtering raw behavioral logs before clustering
- Ratio-based feature engineering for company performance profiling

### [Project 06: Optimization — Merton Truck Case Study](<Project 06 - Optimization - Merton Truck Case Study>)
**Files**
- `Final Submission/Group-01 Optimization Assignment Solutions.xlsm`

**Overview**
The classic Merton Truck Co. case: decide the optimal production mix between two truck models under shared, constrained manufacturing capacity.

**Key learnings**
- Formulating a business decision as a linear program
- Solving and sensitivity-testing an LP model with Excel Solver

### [Project 07: Statistical Analysis 1 — EDA and Data Cleaning](<Project 07 - Statistical Analysis 1 - EDA and Data Cleaning>)
**Files**
- `Assignment Solutions/Assignment Solutions/eda_data_cleaning_log_transform.ipynb`

**Overview**
Diagnosed and worked around a real dataset's data-quality problems (heavy skew, extreme outliers) that made standard visualizations unreadable, before any analysis could be trusted.

**Key learnings**
- Diagnosing skewness and outliers via summary statistics and boxplots
- Applying a log(1+x) transform to make skewed data readable without discarding zeros

### [Project 08: Advanced Optimization and Simulation — The Gentle Lentil Case Study](<Project 08 - Advanced Optimization and Simulation - The Gentle Lentil Case Study>)
**Files**
- `Submission/gentle_lentil_monte_carlo_simulation.ipynb`
- `Submission/Simulation_values.xlsx`
- `Submission/Decision Tree.png`, `AOS_Decision_Tree_Sanjay_Options.drawio`

**Overview**
"The Gentle Lentil" restaurant case: decide whether to run the restaurant solo, bring in a partner, or take a competing consulting offer, given uncertain monthly demand.

**Key learnings**
- Building a Monte Carlo simulation and validating it against an analytical expected-value derivation
- Comparing options on both expected value and risk (standard deviation)
- Translating simulation output into a decision tree and a concrete recommendation

### [Project 09: MLOps — Bank Marketing Prediction with AWS Deployment](<Project 09 - MLOps - Bank Marketing Prediction with AWS Deployment>)
**Files**
- `Submission/Bank_marketing_EDA_model.ipynb`
- `Submission/app.py`, `api/app.py`, `Dockerfile`, `docker-compose.yaml`, `requirements.txt`
- `Submission/models/`, `Submission/plots/`

**Overview**
Built and deployed a model predicting term-deposit subscription, so a bank can target outbound calls at the clients likely to convert rather than calling the full list.

**Key learnings**
- Following the CRISP-ML(Q) process end-to-end (business understanding → EDA → modeling → evaluation)
- Wrapping a trained model in a FastAPI service
- Containerizing with Docker/Docker Compose and deploying to AWS (ECR + EC2)

### [Project 10: Supervised Learning — Decision Trees and Classifier Benchmarking on TMNIST](<Project 10 - Supervised Learning - Decision Trees and Classifier Benchmarking on TMNIST>)
**Files**
- `Submission/mushroom_decision_tree_param_sweep.ipynb`
- `Submission/tmnist_pca_vs_fisher_projection.ipynb`

**Overview**
A from-scratch decision tree hyperparameter sweep on a mushroom edibility dataset, plus a PCA-vs-Fisher projection comparison on the TMNIST character dataset.

**Key learnings**
- Implementing a custom information-gain-based decision tree
- Systematic hyperparameter sweeps tracked against train/test accuracy
- Comparing PCA vs. Fisher/LDA projections for class separability

### [Project 11: Unsupervised Learning — Anomaly Detection, PageRank Movie Ranking and Recommenders](<Project 11 - Unsupervised Learning - Anomaly Detection, PageRank Movie Ranking and Recommenders>)
**Files**
- `Submission/stock_return_anomaly_detection.ipynb`
- `Submission/pagerank_genre_movie_ranking.ipynb`
- `Submission/basket_item_recommender.ipynb`

**Overview**
Three unsupervised problems in one assignment: flagging anomalous stock-return days, ranking movies within a genre using a PageRank-style graph algorithm, and building a basket-item recommender.

**Key learnings**
- Statistical anomaly detection on time-series returns
- Building co-watch transition graphs and applying PageRank for influence ranking
- Association-rule/collaborative-filtering logic for recommendations

### [Project 12: Statistical Analysis 2 — Wage, IQ and Education Regression](<Project 12 - Statistical Analysis 2 - Wage, IQ and Education Regression>)
**Files**
- `Submission/wage_iq_education_regression.ipynb`
- `Submission/wage_iq_scatter.png`

**Overview**
Classic econometrics exercise quantifying how IQ and education relate to wages, and verifying the theoretical relationship between simple and multiple regression coefficients.

**Key learnings**
- Fitting and interpreting simple vs. multiple OLS regressions
- Verifying omitted-variable-bias relationships between coefficients using theory-backed checks

### [Project 13: Advanced Statistical Analysis — Telecom Customer Churn](<Project 13 - Advanced Statistical Analysis - Telecom Customer Churn>)
**Files**
- `Submission/Telecom_Churn.ipynb`

**Overview**
Predicted telecom customer churn using classical statistical classification methods, and built a customer value segmentation scheme from billing data.

**Key learnings**
- Discriminant Analysis vs. Logistic Regression for classification
- Interpreting which variables drive churn risk
- Building value segments (Low/Medium/High) from billing behavior

### [Project 14: Contemporary Topics 2 — Enterprise Knowledge Graph Ontology](<Project 14 - Contemporary Topics 2 - Enterprise Knowledge Graph Ontology>)
**Files**
- `CT_Group_Assignment_Part1(b).owl`
- `CT_Group_Assignment_Part1(b).png`
- `kg_preview.html`

**Overview**
Designed a knowledge-graph ontology (entities, relationships, properties) for an enterprise scenario, as an alternative to a traditional relational schema.

**Key learnings**
- Modeling a domain as a graph (entity types, relationship types, attributes)
- Exporting a schema as a standard, tool-interoperable OWL/RDF ontology

### [Project 15: Deep Learning — Backprop, Churn NN, Spam RNN and Transfer Learning](<Project 15 - Deep Learning - Backprop, Churn NN, Spam RNN and Transfer Learning>)
**Files**
- `Submission/Part1_NN_Forward_Backprop_Assignment_Final.ipynb`
- `Submission/Part2_Telco_Churn_NN_Final.ipynb`
- `Submission/Part3_Spam_RNN_PyTorch.ipynb`
- `Submission/Part4_Transfer_Learning_Logos3.ipynb`

**Overview**
A four-part deep learning assignment moving from first-principles neural network mechanics up through three applied problems: churn prediction, spam classification, and image classification.

**Key learnings**
- Deriving forward propagation and backpropagation gradients by hand
- Building a PyTorch MLP for tabular classification
- Building an RNN for text sequence classification
- Fine-tuning a pretrained CNN via transfer learning

### [Project 16: Forecasting Analysis — Walmart Retail Sales Time Series](<Project 16 - Forecasting Analysis - Walmart Retail Sales Time Series>)
**Files**
- `Submission/walmart_weekly_sales_forecasting.ipynb`

**Overview**
Forecast Walmart's aggregate weekly sales across 45 stores, to support inventory and staffing planning.

**Key learnings**
- Time-series decomposition and stationarity analysis
- Comparing multiple forecasting approaches on standard error metrics

### [Project 17: ML Supervised Learning 2 — TMNIST Classifier Comparison](<Project 17 - ML Supervised Learning 2 - TMNIST Classifier Comparison>)
**Files**
- `Final Submission/tmnist_classifier_benchmark_mlp_svm_rf.ipynb`
- `Output Files/`

**Overview**
Benchmarked MLP, SVM (three kernels), Random Forest, and a Fisher-score-selected pairwise linear SVM on the TMNIST character dataset.

**Key learnings**
- Structured classifier benchmarking with consistent preprocessing and stratified splits
- Hyperparameter sweeps across multiple model families
- Fisher-score feature selection to improve class separability

### [Project 18: Foundation Project — US Oil Production Forecasting (SARIMAX, AWS)](<Project 18 - Foundation Project - US Oil Production Forecasting (SARIMAX, AWS)>)
**Files**
- `Final Review/FP_Sarimax.ipynb`, `Final Review/Model/oil_production2.ipynb`
- `Final Review/Model/train_lstm_x.ipynb`, `lstm_x_forecast.py`
- `Final Review/Submission/`
- `deployment_app/`

**Overview**
Forecast U.S. monthly crude oil production (2008–2025) at both a 6-month and 24-month horizon, packaged and deployed as a usable application.

**Key learnings**
- Building a SARIMAX time-series model with macroeconomic covariates
- Exploring an LSTM model as a comparison approach
- Packaging a forecasting model behind an app and deploying it with Docker

### [Project 19: Marketing and Customer Analytics — Product Optimization and Segmentation](<Project 19 - Marketing and Customer Analytics - Product Optimization and Segmentation>)
**Files**
- `Submission/product_configuration_optimization.ipynb`
- `Submission/consumer_affinity_segmentation.ipynb`
- `Submission/paid_search_bid_optimization.ipynb`, `display_advertising_assessment.ipynb`

**Overview**
A four-part assignment: optimize a product's configuration against consumer preference data using a choice model, segment those consumers, and evaluate paid-search and display-advertising performance.

**Key learnings**
- Applying a logit-adjusted compensatory choice model to find a profit-maximizing configuration
- Building weighted descriptor features for consumer segmentation
- Optimization and performance evaluation for marketing spend decisions

### [Project 20: NLP and LLMs — Transformers, RAG and Text Classification](<Project 20 - NLP and LLMs - Transformers, RAG and Text Classification>)
**Files**
- `Submission/transformer_text_classification.ipynb`
- `Submission/rag_baseline_pm_wikipedia.ipynb`, `rag_improved_pm_wikipedia.ipynb`
- `Submission/web_scraping_espn_cricket_to_sqlite.ipynb`
- `Submission/text_to_sql_llamaindex_groq.ipynb`

**Overview**
A multi-part assignment covering transformer-based text classification, a retrieval-augmented generation (RAG) system built over Wikipedia pages, and a separate web-scraping-to-SQL pipeline.

**Key learnings**
- Fine-tuning/applying a transformer for text classification
- Building and iteratively improving a RAG index with LlamaIndex and embeddings
- Evaluating RAG answer quality quantitatively
- Scraping a blocked web source into a structured database, then querying it via natural language (text-to-SQL)

### [Project 21: Pricing and Demand Analytics — Aravind Eye Care Case Study](<Project 21 - Pricing and Demand Analytics - Aravind Eye Care Case Study>)
**Files**
- `aravind_screening_surgery_regression.R`

**Overview**
The Aravind Eye Care case: understand how paid and free screening camp volumes relate to total surgery volume, to inform pricing and outreach strategy.

**Key learnings**
- Log-linear regression modeling and elasticity interpretation
- Model selection using adjusted R-squared
- Translating regression coefficients into business-relevant scenario impacts

### [Project 22: Capstone — OpsIntel AI IT Operations Platform](<Project 22 - Capstone - OpsIntel AI IT Operations Platform>)
**Files**
- `05_Latest_Working_Code/NLP Ticket Analytics & SLA model/`
- `05_Latest_Working_Code/Asset Survival Model/`
- `05_Latest_Working_Code/Dashboard Files/` (`ops-intel-app` React frontend, `opsintel-api` FastAPI backend)

**Overview**
Sponsored by Innodatatics: a four-module AI platform (ticket intelligence, SLA breach governance, predictive maintenance, procurement optimization) built end-to-end with a five-person team, deployed behind a real dashboard.

**Key learnings**
- End-to-end delivery across four distinct ML problem types under one platform
- Building a full-stack app (React frontend + FastAPI backend) around ML model outputs
- Verifying model metrics against notebook-level ground truth rather than taking reported numbers at face value

### [Project 23: LLMs and Generative AI — Applied Computer Vision (Classification, Segmentation, Detection)](<Project 23 - LLMs and Generative AI - Applied Computer Vision (Classification, Segmentation, Detection)>)
**Files**
- `Final Submission/cnn_transfer_learning_15class_classification.ipynb`
- `Final Submission/vgg19_finetuning_15class_classification.ipynb`
- `Final Submission/unet_resnet18_nuclei_segmentation.ipynb`
- `Final Submission/faster_rcnn_object_detection.ipynb`

**Overview**
A four-part computer vision assignment spanning transfer learning, fine-tuning, image segmentation, and object detection.

**Key learnings**
- Using pretrained CNNs (ResNet18, DenseNet121, VGG19) as feature extractors
- Fine-tuning by selectively unfreezing layers with differential learning rates
- Training a UNet for image segmentation
- Fine-tuning a Faster R-CNN for object detection

## Tech stack across projects

Python (pandas, scikit-learn, PyTorch, PySpark), R, SQL, FastAPI, React, Docker, AWS (EC2, ECR), LlamaIndex/LangChain, OWL/RDF ontology modeling, and classical statistics/optimization tooling (Excel Solver, R Markdown).
