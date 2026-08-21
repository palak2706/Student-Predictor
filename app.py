import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib


st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)



df = pd.read_csv("student_data.csv")
model = joblib.load("model.pkl")

try:
    with open("accuracy.txt", "r") as file:
        accuracy = file.read()
except:
    accuracy = "Not Available"



menu = st.sidebar.radio(
    "Navigation",
    ["Home", "Dataset", "Visualization", "Prediction", "About"]
)

# HOME PAGE


if menu == "Home":

    st.title("🎓 Student Performance Prediction System")
    st.image("https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=1000")

    st.write(
        "This project predicts the final marks of students using Machine Learning."
    )

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Students", len(df))
    col2.metric("Highest Marks", int(df["Final_Marks"].max()))
    col3.metric("Average Marks", round(df["Final_Marks"].mean(), 2))
    col4.metric("Model Accuracy", accuracy + "%")

    st.markdown("---")

    st.subheader("Project Features")

    st.write("✅ Predict Final Marks")
    st.write("✅ Predict Student Grade")
    st.write("✅ View Dataset")
    st.write("✅ Data Visualization")
    st.write("✅ Linear Regression Model")

# DATASET PAGE


elif menu == "Dataset":

    st.title("📊 Student Dataset")

    st.dataframe(df)

    st.markdown("---")

    col1, col2 = st.columns(2)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])

    st.subheader("Column Names")

    st.write(df.columns.tolist())


# VISUALIZATION PAGE


elif menu == "Visualization":

    st.title("📈 Data Visualization")

    # Graph 1

    st.subheader("Study Hours vs Final Marks")

    fig1, ax1 = plt.subplots(figsize=(7,5))

    ax1.scatter(df["Study_Hours"], df["Final_Marks"])

    ax1.set_xlabel("Study Hours")
    ax1.set_ylabel("Final Marks")

    st.pyplot(fig1)

    # Graph 2

    st.subheader("Attendance Distribution")

    fig2, ax2 = plt.subplots(figsize=(7,5))

    ax2.hist(df["Attendance"], bins=10)

    ax2.set_xlabel("Attendance")
    ax2.set_ylabel("Students")

    st.pyplot(fig2)

    # Graph 3

    st.subheader("Previous Marks vs Final Marks")

    fig3, ax3 = plt.subplots(figsize=(7,5))

    ax3.scatter(df["Previous_Marks"], df["Final_Marks"])

    ax3.set_xlabel("Previous Marks")
    ax3.set_ylabel("Final Marks")

    st.pyplot(fig3)

    # Graph 4

    st.subheader("Assignment Score Distribution")

    fig4, ax4 = plt.subplots(figsize=(7,5))

    ax4.hist(df["Assignment_Score"], bins=10)

    ax4.set_xlabel("Assignment Score")
    ax4.set_ylabel("Students")

    st.pyplot(fig4)

    # Correlation Matrix

    st.subheader("Correlation Matrix")

    corr = df.corr(numeric_only=True)

    fig5, ax5 = plt.subplots(figsize=(7,5))

    image = ax5.imshow(corr)

    plt.colorbar(image)

    ax5.set_xticks(range(len(corr.columns)))
    ax5.set_xticklabels(corr.columns, rotation=45)

    ax5.set_yticks(range(len(corr.columns)))
    ax5.set_yticklabels(corr.columns)

    st.pyplot(fig5)

  
# PREDICTION PAGE


elif menu == "Prediction":

    st.title("🎯 Student Performance Prediction")

    st.write("Enter the student details below.")

    study_hours = st.slider("Study Hours", 1, 10, 5)

    attendance = st.slider("Attendance (%)", 60, 100, 80)

    previous_marks = st.slider("Previous Marks", 35, 100, 60)

    assignment_score = st.slider("Assignment Score", 40, 100, 70)

    if st.button("Predict"):

        input_data = pd.DataFrame({
            "Study_Hours": [study_hours],
            "Attendance": [attendance],
            "Previous_Marks": [previous_marks],
            "Assignment_Score": [assignment_score]
        })

        prediction = model.predict(input_data)[0]

        st.subheader("Prediction Result")

        st.success(f"Predicted Final Marks : {prediction:.2f}")

        if prediction >= 90:
            grade = "A+"
            message = "Excellent Performance 🎉"

        elif prediction >= 80:
            grade = "A"
            message = "Very Good Performance 👍"

        elif prediction >= 70:
            grade = "B"
            message = "Good Performance 😊"

        elif prediction >= 60:
            grade = "C"
            message = "Average Performance"

        else:
            grade = "D"
            message = "Needs Improvement"

        st.info(f"Predicted Grade : {grade}")
        st.write(message)

        st.markdown("---")

        chart = pd.DataFrame(
            {
                "Value": [
                    study_hours,
                    attendance,
                    previous_marks,
                    assignment_score
                ]
            },
            index=[
                "Study Hours",
                "Attendance",
                "Previous Marks",
                "Assignment Score"
            ]
        )

        st.subheader("Input Analysis")

        st.bar_chart(chart)


# ABOUT PAGE


elif menu == "About":

    st.title("ℹ About Project")

    st.write("### Project Name")
    st.write("Student Performance Prediction System")

    st.write("### Machine Learning Algorithm")
    st.write("Linear Regression")

    st.write("### Machine Learning Type")
    st.write("Supervised Learning")

    st.write("### Programming Language")
    st.write("Python")

    st.write("### Framework")
    st.write("Streamlit")

    st.write("### Libraries Used")

    st.write("- Pandas")
    st.write("- NumPy")
    st.write("- Matplotlib")
    st.write("- Scikit-learn")
    st.write("- Joblib")

    st.write("### Input Features")

    st.write("- Study Hours")
    st.write("- Attendance")
    st.write("- Previous Marks")
    st.write("- Assignment Score")

    st.write("### Output")

    st.write("Predicted Final Marks and Student Grade")

    st.write("### Objective")

    st.write(
        "To predict the final marks of students based on their academic performance."
    )


# FOOTER


st.markdown("---")

st.caption("Developed By : Palak Raghuwanshi")