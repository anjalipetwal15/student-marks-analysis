import pandas as pd
import matplotlib.pyplot as plt

print("📊 STUDENT MARKS ANALYSIS SYSTEM 📊\n")

# 1. DATA READ KARO
df = pd.read_csv('students.csv')
print("=== Sab Students ka Data ===")
print(df.to_string(index=False))

# 2. TOTAL, PERCENTAGE, GRADE NIKAALO
df['Total'] = df['Maths'] + df['Science'] + df['English']
df['Percentage'] = df['Total'] / 3

def get_grade(p):
    if p >= 90: return 'A+'
    elif p >= 80: return 'A'
    elif p >= 70: return 'B'
    elif p >= 60: return 'C'
    elif p >= 40: return 'D'
    else: return 'Fail'

df['Grade'] = df['Percentage'].apply(get_grade)
df['Result'] = df['Percentage'].apply(lambda x: 'Pass' if x >= 40 else 'Fail')

print("\n=== Complete Report Card ===")
print(df[['Name', 'Total', 'Percentage', 'Grade', 'Result']].to_string(index=False))

# 3. CLASS ANALYSIS
class_average = df['Percentage'].mean()
topper = df.loc[df['Percentage'].idxmax()]
print(f"\n📈 Class Average: {class_average:.2f}%")
print(f"🥇 Class Topper: {topper['Name']} - {topper['Percentage']:.2f}% - Grade {topper['Grade']}")

# 4. SUBJECT-WISE TOPPER
print("\n=== Subject-wise Toppers ===")
for subject in ['Maths', 'Science', 'English']:
    topper_sub = df.loc[df[subject].idxmax()]
    print(f"{subject}: {topper_sub['Name']} - {topper_sub[subject]} marks")

# 5. PASS FAIL COUNT
pass_count = (df['Result'] == 'Pass').sum()
fail_count = (df['Result'] == 'Fail').sum()
print(f"\n✅ Pass: {pass_count} students | ❌ Fail: {fail_count} students")

# 6. GRAPH 1: TOP 5 STUDENTS BAR CHART
top5 = df.nlargest(5, 'Percentage')
plt.figure(figsize=(10, 6))
bars = plt.bar(top5['Name'], top5['Percentage'], color='skyblue')
plt.title('Top 5 Students - Percentage', fontsize=16, fontweight='bold')
plt.xlabel('Students')
plt.ylabel('Percentage')
plt.ylim(0, 100)
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height, f'{height:.1f}%', ha='center', va='bottom')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('top_students_graph.png')
print("\nGraph 1: 'top_students_graph.png' save ho gaya")

# 7. GRAPH 2: PASS FAIL PIE CHART
plt.figure(figsize=(7, 7))
result_counts = df['Result'].value_counts()
plt.pie(result_counts, labels=result_counts.index, autopct='%1.1f%%',
        colors=['#4CAF50', '#F44336'], startangle=90)
plt.title('Pass vs Fail Ratio', fontsize=16, fontweight='bold')
plt.savefig('pass_fail_pie.png')
print("Graph 2: 'pass_fail_pie.png' save ho gaya")

# 8. GRAPH 3: SUBJECT AVERAGE
subjects = ['Maths', 'Science', 'English']
avg_marks = [df[subject].mean() for subject in subjects]
plt.figure(figsize=(8, 5))
plt.bar(subjects, avg_marks, color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
plt.title('Subject-wise Class Average', fontsize=16, fontweight='bold')
plt.ylabel('Average Marks')
for i, v in enumerate(avg_marks):
    plt.text(i, v + 1, f'{v:.1f}', ha='center', fontweight='bold')
plt.ylim(0, 100)
plt.savefig('subject_average.png')
print("Graph 3: 'subject_average.png' save ho gaya")

# 9. EXCEL MEIN EXPORT
df.to_excel('student_report.xlsx', index=False)
print("\nExcel Report: 'student_report.xlsx' ban gayi ✅")

print("\n🎉 ANALYSIS COMPLETE! 3 Graphs + Excel ready hai 🎉")
plt.show()