# Student Performance Analytics System

A distributed student performance analytics system built using Apache Cassandra, Python, Machine Learning, and Streamlit.

## Project Overview

This project stores and analyzes student academic performance data using Apache Cassandra. It processes attendance, quiz scores, assignment scores, and exam scores to identify students who may be academically at risk.

A Random Forest machine learning model is used for student risk prediction.

## Features

- Distributed data storage using Apache Cassandra
- Stores student and semester performance records
- Student performance analytics
- Semester-based filtering
- Department-wise performance analysis
- At-risk student identification
- Student search functionality
- Machine learning-based risk prediction
- Interactive Streamlit dashboard

## Technologies Used

- Python
- Apache Cassandra
- Docker
- Pandas
- Scikit-learn
- Random Forest
- Streamlit
- Joblib

## System Architecture

Student Data  
↓  
Apache Cassandra  
↓  
Python Cassandra Driver  
↓  
Pandas Data Analytics  
↓  
Random Forest Model  
↓  
Streamlit Dashboard

## Dataset

The system contains:

- 500 students
- 2000 semester performance records
- Attendance data
- Quiz scores
- Assignment scores
- Exam scores

## Machine Learning Model

The project uses a Random Forest Classifier to predict student academic risk.

The model analyzes:

- Attendance
- Quiz Score
- Assignment Score
- Exam Score

The trained model achieved approximately 96% accuracy on the generated project dataset.

## Cassandra Data Model

The project uses two Cassandra tables:

1. students
2. student_performance

The database schema is available in:

database/schema.cql

## How to Run

1. Start the Cassandra Docker container.
2. Create the Cassandra keyspace and tables using database/schema.cql.
3. Install dependencies:

pip install -r requirements.txt

4. Generate student data:

python generate_data.py

5. Train the machine learning model:

python train_model.py

6. Run the Streamlit dashboard:

streamlit run app.py

## Project Purpose

The purpose of this project is to demonstrate distributed database management, student performance analytics, and machine learning-based academic risk prediction.

## Author

Gundala Dhathri