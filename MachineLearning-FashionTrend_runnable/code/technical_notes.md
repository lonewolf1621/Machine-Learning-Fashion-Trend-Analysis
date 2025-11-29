# Technical Notes & Code-Like Content

7091CEM
13929
1. Abstract:
A method in machine learning that reassesses data from multiple perspectives. Transforming the data into valuable information. It conducts the most analysis possible using common yet effective classification algorithms. The system primarily focuses on machine learning. Overall, the emphasis is on the practical implications of the research that employs a classification algorithm to ascertain the fashion trend dataset. In this article, I compare various classification algorithms. This study forecasts the accuracy or fallacy of data point classification. Regression algorithms, Naive Bayes, Random Trees, and Randomisable Filtered Classifiers (RFC) are all options for classification. The dataset influences the performance of an algorithm, as described in the article synopsis. The WEKA instrument checks the accuracy of the algorithm.
2. Introduction
3.1 Dataset Sources:
3.1.1 Dataset 1: (US Shopping, n.d.)
3.1.2 Dataset 2: (Turkey Shopping, n.d.)
3.2 Dataset Description
3.2.1 Dataset 1
3.2.2 Dataset 2 Description
3.3 Final Dataset after Feature selection, data cleaning, data reduction and normalization:
4. Machine Learning architecture and Algorithm
Given that the dataset at our disposal is pre-annotated, we intend to employ a supervised machine-learning algorithm during this investigation. Supervised learning involves the training of a machine using pre-labelled data. This means that some data has been appropriately classified. Following that, a fresh set of data is supplied to the machine for the supervised learning algorithm to evaluate the training data and generate an accurate result from labelled data. With the best results possible, this study aims to identify the most shopping type of clothes.
4.1 Naïve Bayes:
Naive Bayes models have been widely used for clustering and classification. However, they are seldom used for general probabilistic learning and inference (i.e., for estimating and computing arbitrary joint, conditional and marginal distributions). In this paper, we show that, for a wide range of benchmark datasets, naive Bayes models learned using EM have accuracy and learning time comparable to Bayesian networks with context-specific independence.
4.2 Logistics Function:
As an algorithm for supervised machine learning, logistic regression can be utilised to estimate the likelihood of a binary outcome. It analyses the relationship between a dependent binary variable and a set of independent variables using a statistical model. Among the most effective models in the field of medical diagnosis is logistic regression. .
4.3 Random Forest:
Random forests or random decision forests are an ensemble learning method for classification, regression and other tasks that operate by constructing a multitude of decision trees at training time. For classification tasks, the output of the random forest is the class selected by most trees. For regression tasks, the mean or average prediction of the individual trees is returned. Random decision forests correct for decision trees' habit of overfitting to their training set. Random forests generally outperform decision trees, but their accuracy is lower than gradient-boosted trees. However, data characteristics can affect their performance.
( )
4.4 Lazy LWL (Locally Weighted Learning) :
There exists No training phase. All the work is done during the testing phase/while making predictions.
The dataset must always be available for predictions.
In Locally weighted regression an explicit local approximation is constructed from the target function for each query instance.
()
5. ML Model Deployment:
5.1 Dataset 1
5.1.1 Random Tree:
5.1.2 Lazy LWL:
5.1.3 Logistics Function:
5.1.4 Naïve Bayes:
5.2 Dataset 2
5.2.1 Lazy LWL:
5.2.2 Logistic Function:
5.2.3 Random Tree:
5.2.4 Naïve Bayes:
6. Machine Learning Model Evaluation:
6.1 Dataset 1
6.2 Dataset 2
7. Lifecycle Process: