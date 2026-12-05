import pandas as pd
import numpy as np
import streamlit as st
import pickle 

model =  pickle.load(open('turnover_intent_model.pkl','rb'))  # rb - read binary

st.title('Turnover Intent Prediction App')

st.write('Fill the details to check your Turnover Intent')


col1, col2 = st.columns(2)

with col1:
    Job_Satisfaction = st.selectbox('Job_Satisfaction',['1','2','3','4','5'])
    Access_to_EAPs = st.selectbox('Access_to_EAPs',['Yes','No'])
    Stress_Level =  st.slider('Stress Level',0,10,5)   # min=0, max=10, default value selected = 5  
    Burnout_Frequency = st.selectbox('Burnout_Frequency',['Often', 'Occasionally', 'Never'])
    Workplace_Factor= st.selectbox('Workplace_Factor',['Heavy Workload', 'Safety Concerns', 'Poor Work Environment','Work-Life Imbalance', 'Career Stagnation', 'Emotional Demands','Unclear Job Expectations', 'Job Insecurity'])

with col2: 
    Mental_Health_Absences = st.number_input('Mental_Health_Absences',0,15,0)  # min=0, max=10, default value = 0
    
    Department = st.selectbox('Department',['Pediatrics', 'Laboratory', 'Assisted Living','Outpatient Services', 'General Medicine', 'Radiology','Administration', 'ICU', 'Specialty Care', 'General Practice'])


# Encoding



if Department=="Pediatrics":
    De_ped = 1
    De_lab = 0
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0
elif Department=="Laboratory":
    De_ped = 0
    De_lab = 1
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0
elif Department=="Assisted Living":
    De_ped = 0
    De_lab = 0
    De_ass = 1
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0
elif Department=="Outpatient Services":
    De_ped = 0
    De_lab = 0
    De_ass = 0
    De_out = 1
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0
elif Department=="General Medicine":
    De_ped = 0
    De_lab = 0
    De_ass = 0
    De_out = 0
    De_gen = 1
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0
elif Department=="Radiology":
    De_ped = 0
    De_lab = 0  
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 1
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0

elif Department=="ICU":
    De_ped = 0
    De_lab = 0
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 1
    De_spec = 0
    De_gen_prac = 0
elif Department=="Specialty Care":
    De_ped = 0
    De_lab = 0
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 1
    De_gen_prac = 0
elif Department=="General Practice":
    De_ped = 0
    De_lab = 0
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 1
else:
    De_ped = 0
    De_lab = 0
    De_ass = 0
    De_out = 0
    De_gen = 0
    De_rad = 0
    De_icu = 0
    De_spec = 0
    De_gen_prac = 0

if Workplace_Factor=="Heavy Workload":
    Wf_Heavy = 1
    Wf_safety = 0
    Wf_poor = 0
    Wf_imbalace = 0
    Wf_emotional = 0
    wf_unclear = 0
    wf_insecurity = 0  
elif Workplace_Factor=="Safety Concerns":
    Wf_Heavy = 0
    Wf_safety = 1
    Wf_poor = 0
    Wf_imbalace = 0
    Wf_emotional = 0
    wf_unclear = 0
    wf_insecurity = 0   

elif Workplace_Factor=="Poor Work Environment":
    Wf_Heavy = 0
    Wf_safety = 0
    Wf_poor = 1
    Wf_imbalace = 0
    Wf_emotional = 0
    wf_unclear = 0
    wf_insecurity = 0  
elif Workplace_Factor=="Work-Life Imbalance":
    Wf_Heavy = 0
    Wf_safety = 0
    Wf_poor = 0
    Wf_imbalace = 1
    Wf_emotional = 0
    wf_unclear = 0
    wf_insecurity = 0 


elif Workplace_Factor=="Emotional Demands":
    Wf_Heavy = 0
    Wf_safety = 0
    Wf_poor = 0
    Wf_imbalace = 0
    Wf_emotional = 1
    wf_unclear = 0
    wf_insecurity = 0

elif Workplace_Factor=="Unclear Job Expectations":
    Wf_Heavy = 0
    Wf_safety = 0
    Wf_poor = 0
    Wf_imbalace = 0
    Wf_emotional = 0
    wf_unclear = 1
    wf_insecurity = 0

elif Workplace_Factor=="Job Insecurity":
    Wf_Heavy = 0
    Wf_safety = 0
    Wf_poor = 0
    Wf_imbalace = 0
    Wf_emotional = 0
    wf_unclear = 0
    wf_insecurity = 1
else:
    Wf_Heavy = 0
    Wf_safety = 0
    Wf_poor = 0
    Wf_imbalace = 0
    Wf_emotional = 0
    wf_unclear = 0
    wf_insecurity = 0     

if Burnout_Frequency == 'Often': 
    bf_often = 1
    bf_ocassion = 0
    bf_never = 0 

elif Burnout_Frequency == 'Occasionally': 
    bf_often = 0
    bf_ocassion = 1
    bf_never = 0   

else:
    bf_often = 0
    bf_ocassion = 0
    bf_never = 1   

if Access_to_EAPs == 'Yes':
    Access_to_EAPs_Yes = 1
else:
    Access_to_EAPs_Yes = 0

test_data = np.array([Stress_Level, int(Job_Satisfaction), Mental_Health_Absences,
                      De_ass, De_gen, De_gen_prac, De_icu, De_lab, De_out, De_ped, De_rad, De_spec,
                      Wf_emotional, Wf_Heavy, wf_insecurity, Wf_poor, Wf_safety, wf_unclear, Wf_imbalace,
                     bf_ocassion, bf_often,
                      Access_to_EAPs_Yes])

test_data = test_data.reshape(1,22)
test_df = pd.DataFrame(test_data,columns=['Stress Level', 'Job Satisfaction', 'Mental Health Absences',
       'Department_Assisted Living', 'Department_General Medicine',
       'Department_General Practice', 'Department_ICU',
       'Department_Laboratory', 'Department_Outpatient Services',
       'Department_Pediatrics', 'Department_Radiology',
       'Department_Specialty Care', 'Workplace Factor_Emotional Demands',
       'Workplace Factor_Heavy Workload', 'Workplace Factor_Job Insecurity',
       'Workplace Factor_Poor Work Environment',
       'Workplace Factor_Safety Concerns',
       'Workplace Factor_Unclear Job Expectations',
       'Workplace Factor_Work-Life Imbalance',
       'Burnout Frequency_Occasionally', 'Burnout Frequency_Often',
       'Access to EAPs_Yes'])

st.write(test_df)


if st.button('Turnover intention Status'):
    pred = model.predict(test_df)[0]
    if pred == "No":
        st.warning(f'Prediction => {pred} -  No')
    else:
        st.success(f'Prediction => {pred} - Yes')




