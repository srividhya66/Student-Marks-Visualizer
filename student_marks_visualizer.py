# student_marks_visualizer.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# 🎯 Title
# ------------------------------
st.title("📊 Student Marks Visualizer")
st.write("Analyze marks with charts, topper analysis, and 'What-if' predictions.")

# ------------------------------
# 🎯 Data Input
# ------------------------------
st.header("Step 1: Enter Students Data")

# Example: Subjects can be customized
subjects = ["Maths", "Science", "English", "History", "Computer"]

# Number of students
n = st.number_input("Enter number of students", min_value=1, max_value=50, value=3)

# Collect student data
data = []
for i in range(n):
    st.subheader(f"Student {i+1}")
    name = st.text_input(f"Enter name of student {i+1}", key=f"name{i}")
    marks = []
    for sub in subjects:
        mark = st.number_input(f"{sub} marks for {name if name else f'Student {i+1}'}", 
                               min_value=0, max_value=100, value=50, key=f"{sub}{i}")
        marks.append(mark)
    data.append([name if name else f"Student {i+1}"] + marks)

# Create DataFrame
columns = ["Name"] + subjects
df = pd.DataFrame(data, columns=columns)

if not df.empty:
    st.write("### Marks Table")
    st.dataframe(df)

    # ------------------------------
    # 🎯 Analysis
    # ------------------------------
    st.header("Step 2: Analysis & Visualization")

    # Total marks
    df["Total"] = df[subjects].sum(axis=1)

    # Topper
    topper = df.loc[df["Total"].idxmax()]
    st.success(f"🏆 Topper: {topper['Name']} with {topper['Total']} marks")

    # ------------------------------
    # Bar Chart (Total Marks)
    # ------------------------------
    st.subheader("Bar Chart - Total Marks")
    fig, ax = plt.subplots()
    ax.bar(df["Name"], df["Total"], color="skyblue")
    ax.set_ylabel("Total Marks")
    ax.set_xlabel("Students")
    ax.set_title("Total Marks of Students")
    st.pyplot(fig)

    # ------------------------------
    # Pie Chart (Subject-wise distribution for topper)
    # ------------------------------
    st.subheader("Pie Chart - Topper's Subject-wise Marks")
    fig, ax = plt.subplots()
    ax.pie(topper[subjects], labels=subjects, autopct="%1.1f%%", startangle=90)
    ax.set_title(f"Marks Distribution for {topper['Name']}")
    st.pyplot(fig)

    # ------------------------------
    # 🎯 What-if Analysis
    # ------------------------------
    st.header("Step 3: What-if Analysis")
    st.write("Let's see what happens if every student scores +10 more marks in each subject.")

    df_whatif = df.copy()
    for sub in subjects:
        df_whatif[sub] = df_whatif[sub].apply(lambda x: min(x + 10, 100))  # Max marks = 100
    df_whatif["Total"] = df_whatif[subjects].sum(axis=1)

    st.write("### What-if Marks Table (+10 each subject)")
    st.dataframe(df_whatif)

    # Bar chart comparison
    st.subheader("Comparison: Original vs What-if Totals")
    fig, ax = plt.subplots()
    ax.bar(df["Name"], df["Total"], label="Original", alpha=0.7)
    ax.bar(df_whatif["Name"], df_whatif["Total"], label="What-if (+10)", alpha=0.7)
    ax.set_ylabel("Total Marks")
    ax.set_title("Marks Comparison")
    ax.legend()
    st.pyplot(fig)
