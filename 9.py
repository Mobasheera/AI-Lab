# 9. Bayesian Belief Network.

# pip install numpy pandas pgmpy
'''
age,exang,cp,restecg,chol,heartdisease
63,1,3,0,233,1
67,1,2,0,286,0
37,0,3,1,250,1
41,0,1,0,204,1
56,1,1,1,236,1
57,0,0,1,354,0
62,1,2,0,268,0
44,0,1,1,263,1
52,1,2,0,199,0
48,0,3,1,245,1
59,1,0,0,282,0
60,0,2,1,185,1
45,1,1,0,234,0
50,0,3,1,201,1
54,1,0,0,273,0
'''

import numpy as np
import pandas as pd
import csv
from pgmpy.estimators import MaximumLikelihoodEstimator
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.inference import VariableElimination
heartDisease=pd.read_csv('heart.csv')
heartDisease=heartDisease.replace('?',np.nan)
print('Sample instances from the dataset are given below')
print(heartDisease.head())
print('\nAttributes and datatypes')
print(heartDisease.dtypes)
model=DiscreteBayesianNetwork([('age','heartdisease'),('exang','heartdisease'),('cp','heartdisease'),('heartdisease','restecg'),('heartdisease','chol')])
print('\nLearning CPD using Maximum likelihood estimators')
model.fit(heartDisease,estimator=MaximumLikelihoodEstimator)
print('\nInferencing with Bayesian Network:')
HeartDiseasetest_infer=VariableElimination(model)
print('\n1. Probability of HeartDisease given evidence= restecg')
q1=HeartDiseasetest_infer.query(variables=['heartdisease'],evidence={'restecg':1})
print(q1)
print('\n2. Probability of HeartDisease given evidence= cp')
q2=HeartDiseasetest_infer.query(variables=['heartdisease'],evidence={'cp':2})
print(q2)