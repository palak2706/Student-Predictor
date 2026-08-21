# 🎓 Student Performance Prediction System

### 🤖 Machine Learning | Python | Streamlit | Linear Regression

A Machine Learning based **Student Performance Prediction System** that predicts a student's **Final Marks and Grade** using academic performance parameters such as study hours, attendance, previous marks, and assignment score.

The project also provides an interactive **Streamlit dashboard** for dataset exploration, data visualization, and real-time predictions.

---

## 📌 About The Project

Student performance can be influenced by several academic factors such as:

- 📚 Study Hours
- 📅 Attendance
- 📝 Previous Marks
- 📊 Assignment Score

This project uses **Linear Regression**, a supervised machine learning algorithm, to learn the relationship between these factors and the student's final marks.

The trained model is then integrated into a **Streamlit web application**, where users can enter student details and receive:

- 🎯 Predicted Final Marks
- 🏆 Predicted Grade
- 📈 Input Analysis
- 📊 Dataset Visualization

---

## 🎯 Project Objective

The main objective of this project is to:

- Predict students' final marks using Machine Learning.
- Understand the relationship between academic factors and performance.
- Implement a complete ML workflow from dataset creation to model deployment.
- Build an interactive web interface using Streamlit.
- Practice data preprocessing, model training, evaluation, and prediction.

---

## 🚀 Features

### 🏠 Home Dashboard

Provides an overview of the project including:

- Total number of students
- Highest marks
- Average marks
- Model accuracy
- Project features

### 📊 Dataset

Users can:

- View the complete student dataset.
- Check number of rows and columns.
- View dataset column names.

### 📈 Data Visualization

The application provides multiple visualizations:

- Study Hours vs Final Marks
- Attendance Distribution
- Previous Marks vs Final Marks
- Assignment Score Distribution
- Correlation Matrix

### 🎯 Prediction

Users can enter:

- Study Hours
- Attendance
- Previous Marks
- Assignment Score

The trained ML model predicts:

- Final Marks
- Student Grade
- Performance Message

### ℹ️ About

Provides information about:

- Machine Learning algorithm
- Programming language
- Framework
- Libraries
- Input features
- Project objective

---

## 🧠 Machine Learning Workflow

```text
Dataset Creation
       ↓
Data Collection
       ↓
Feature Selection
       ↓
Train-Test Split
       ↓
Linear Regression
       ↓
Model Training
       ↓
Prediction
       ↓
R² Score Evaluation
       ↓
Save Trained Model
       ↓
Streamlit Deployment
```
---

### 🤖 Machine Learning Algorithm
**Linear Regression**

The project uses **Linear Regression** to predict the student's final marks.

**Input Features**

|Feature|	Description|
|--------|---------------|
|Study_Hours|	Number of hours spent studying|
|Attendance	|Student attendance percentage|
|Previous_Marks|	Previous academic marks|
|Assignment_Score|	Assignment performance score|

### Target Variable
```text
Final_Marks
```
---

### 📊 Model Training

The dataset is divided into training and testing sets using:
```text
train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)
```
**Dataset Split**
- 80% → Training Data
- 20% → Testing Data

The model is evaluated using the **R² Score**.

---

### 📈 Model Accuracy
```text
R² Score: 86.22%
```

The accuracy can vary if the dataset is regenerated because the project uses randomly generated data.

---

### 🗂️ Project Structure
```text
ML_TEST/
│
├── app.py
├── create_dataset.py
├── train_model.py
├── student_data.csv
├── model.pkl
├── accuracy.txt
├── requirments.txt
└── README.md
```
---

---
### 📄 File Description
|File|	Description|
|-----|-----------|
|app.py   |	Streamlit web application|
|create_dataset.py|	Generates the student dataset|
|train_model.py   |	Trains and saves the ML model|
|student_data.csv |	Student performance dataset|
|model.pkl |	Trained Linear Regression model|
|accuracy.txt|	Stores model evaluation score|
|requirments.txt|	Required Python libraries|
|README.md|	Project documentation|

---
### 🛠️ Technologies Used
**Programming Language**
🐍 Python
**Machine Learning**
Scikit-learn
Linear Regression
**Data Handling**
Pandas
NumPy
**Data Visualization**
Matplotlib
**Web Application**
Streamlit
Model Persistence
Joblib

---
### 📦 Installation
**1. Clone the Repository**
```text
git clone <your-repository-url>
```
**2. Navigate to the Project Folder**
```text
cd ML_TEST
```
**3. Create a Virtual Environment**
```text
python -m venv venv
```
**4. Activate Virtual Environment**
***Windows***
```text
venv\Scripts\activate
```
***Linux / macOS***
```text
source venv/bin/activate
```
**5. Install Dependencies**
```text
pip install -r requirments.txt
```

---
### ▶️ Run The Project

If the dataset and trained model already exist, directly run:
```text
streamlit run app.py
```

The application will open in your browser.

---

### 🔄 Generate Dataset

If you want to generate a new dataset:
```text
python create_dataset.py
```

This creates:
```text
student_data.csv
```

containing student academic performance data.

---
### 🧠 Train The Model

After generating the dataset, train the model using:
```text
python train_model.py
```

This will:

1. Load the dataset.
2. Select input features.
3. Split the dataset.
4. Train the Linear Regression model.
5. Calculate the R² score.
6. Save the accuracy.
7. Save the trained model as model.pkl.

---
### 🎯 Prediction Example

The application allows users to provide values such as:
```text
Study Hours       → 7
Attendance        → 90%
Previous Marks    → 75
Assignment Score  → 85
```
The trained model then predicts the student's:
```text
Final Marks
     ↓
Predicted Grade
     ↓
Performance Message
```
---
### 🏆 Grading System

The application assigns grades based on predicted final marks:

|Final Marks|	Grade|	Performance|
|-----------|--------|-------------|
|90+	    |A+	     |Excellent Performance|
|80–89	    |A	     |Very Good Performance|
|70–79	    |B	     |Good Performance|
|60–69	    |C	     |Average Performance|
|Below 60	|D       |Needs Improvement|

---

### 📊 Dataset Information

The project generates **200 student records** containing:
```text
Study_Hours
Attendance
Previous_Marks
Assignment_Score
Final_Marks
```

The final marks are generated using a combination of academic factors with a small amount of random variation.

---
### 📈 Visualizations

The application includes:

- **Study Hours vs Final Marks**

Shows the relationship between the amount of study time and final marks.

- **Attendance Distribution**

Displays how attendance is distributed among students.

- **Previous Marks vs Final Marks**

Shows the relationship between previous academic performance and final performance.

- **Assignment Score Distribution**

Displays the distribution of assignment scores.

- **Correlation Matrix**

Helps understand the relationships between numerical variables in the dataset.

---

### 🔐 Model Persistence

The trained model is saved using **Joblib**:

```text
joblib.dump(model, "model.pkl")
```

The Streamlit application loads the saved model:

```text

model = joblib.load("model.pkl")
```

This allows predictions without retraining the model every time the application starts.

---
### 📚 Concepts Covered

This project demonstrates practical implementation of:

- Machine Learning
- Supervised Learning
- Linear Regression
- Feature Selection
- Train-Test Split
- Model Training
- Model Evaluation
- R² Score
- Prediction
- Dataset Generation
- Data Visualization
- Model Serialization
- Streamlit Deployment

---
### ⚠️ Limitations
- The dataset is synthetically generated.
- The model uses only four input features.
- Prediction accuracy depends on the generated dataset.
- The model should not be considered a real-world academic assessment system.
- More real-world student data and features could improve the model.

---
### 🔮 Future Improvements

Possible improvements include:

- 📚 Use a real-world student dataset.
- 🤖 Compare multiple ML algorithms.
- 📊 Add more visualizations.
- 🎯 Improve prediction accuracy.
- 📈 Add model performance comparison.
- 🗃️ Store prediction history.
- 👤 Add user authentication.
- ☁️ Deploy the application online.
- 📱 Improve responsive UI.
- 📊 Add interactive dashboards.

---

### 💡 Learning Outcomes

Through this project, I practiced:

- Building a complete Machine Learning pipeline.
- Working with Pandas and NumPy.
- Training a Linear Regression model.
- Evaluating ML models using R² Score.
- Saving and loading trained models.
- Creating interactive dashboards using Streamlit.
- Performing exploratory data visualization.
- Integrating a trained ML model into a web application.

---
## 👩‍💻 Author
**Palak Raghuwanshi**

B.Tech Computer Science Engineering Student

Interested in:

🐍 Python
🤖 Machine Learning
📊 Data Science
🧠 Artificial Intelligence
💻 Software Development

---
### ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

---
### 📜 License

This project is created for educational and learning purposes.

---


