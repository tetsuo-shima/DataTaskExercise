from IPython.display import display
import pandas as pd

ap_results_df = pd.read_csv('Data_Preparation_Exercise_2022 (6).xlsx - AP Results.csv')
student_roster_df = pd.read_csv('Data_Preparation_Exercise_2022 (6).xlsx - Student Roster.csv')
teacher_df = pd.read_csv('Data_Preparation_Exercise_2022 (6).xlsx - Teacher.csv')

# all number/ID additions have same logic
def add_column_on_id_number(df, column):
    # Merge main_df with student_roster_df to bring in the column
    df = pd.merge(df, student_roster_df[['Student ID', column]],
                  left_on='Student Number', right_on='Student ID', how='left')

    # Drop the redundant 'Student ID' column created by the merge
    df = df.drop(columns=['Student ID'])
    return df

# AP Results csv has first three columns already
main_df = ap_results_df.copy()

# Merge main_df with student_roster_df to bring in the 'School' column without renaming
main_df = add_column_on_id_number(main_df, 'School')

# Merge main_df with student_roster_df to get the 'Grade' for each student
main_df = add_column_on_id_number(main_df, 'Grade')

# mapping to replace grade cells
cohort_year = {'12th Grade': 2022, '11th Grade': 2023, '10th Grade': 2024, '9th Grade': 2025}

# Map the 'Grade' to 'Cohort Year' using the cohort_year dictionary
main_df['Cohort Year'] = main_df['Grade'].map(cohort_year)

# Drop the 'Grade' column as it's no longer needed
main_df = main_df.drop(columns=['Grade'])

# create Pass/Fail column
pass_fail = lambda x: 'Pass' if x in [3, 4, 5] else 'Fail'
main_df['Pass/Fail'] = main_df['Score'].apply(pass_fail)

for column in ['Lunch Status', 'Ethnicity', 'Gender']:
  main_df = add_column_on_id_number(main_df, column)

# Swap School and Subject column names in Teacher dataframe
teacher_df = teacher_df.rename(columns={'School': 'Subject', 'Subject': 'School'})

# Add Teacher by joining on 'Subject' and 'School'
main_df = pd.merge(main_df, teacher_df[['Subject', 'School', 'Teacher']], on=['Subject', 'School'], how='left')

main_df.to_csv('data_task_exercise.csv')
