"""
Project: Golden Hospital Discharge Record
Description: Creation of a discharge-level analytical dataset (1 row per IPID)
Author: Thiruppathi V

"""
import pandas as pd
import numpy as np

# -----------------------------
# 1. Load and Data cleaning in Master_details
# -----------------------------

master=pd.read_csv("C:\\Users\\thiru\\Downloads\\Question_5_dataset\\discharge_master.csv")
master.duplicated(subset='IPID').sum()
master.drop_duplicates(subset='IPID',inplace=True)
master.info()
master.duplicated(subset='IPID').sum()
master.isnull().sum()
master.head(20)

# -----------------------------
# 2. Load and Data cleaning in Clinical_findings
# -----------------------------

clinical_findings=pd.read_csv("C:\\Users\\thiru\\Downloads\\Question_5_dataset\\clinical_findings.csv")
clinical_findings
clinical_findings.info()
clinical_findings.isnull().sum()
clinical_findings.fillna('NA')
clinical_findings.duplicated(subset='IPID').sum()
clinical_findings = (
    clinical_findings
    .groupby('IPID', as_index=False)
    .agg({
        'CLINICALDATA': lambda x: ' | '.join(x.dropna().unique()),
        'ADVICEDMEDICINE': lambda x: ' | '.join(x.dropna().unique())
    })
)

clinical_findings.head(5)

# -----------------------------
# 3. Load and Data cleaning in Discharge_details
# -----------------------------

discharge_details=pd.read_csv("C:\\Users\\thiru\\Downloads\\Question_5_dataset\\discharge_details.csv")
discharge_details.isnull().sum()
discharge_details['IPID'].duplicated().sum()
discharge_details = (
    discharge_details
    .groupby('IPID', as_index=False)
    .agg({
        'PROCEDURECATEGORY': lambda x: ' | '.join(x.dropna().unique()),
        'AMOUNT': 'sum',
        
    })
)
discharge_details.head(20).reset_index()

# -----------------------------
# 4. Merge Datasets into Golden_standard_dataset
# -----------------------------

Golden_standard_dataset=(master.merge(discharge_details, on='IPID', how='left').merge(clinical_findings, on='IPID', how='left'))
Golden_standard_dataset.head(20)
Golden_standard_dataset = Golden_standard_dataset.replace(r'^\s*$', np.nan, regex=True)
Golden_standard_dataset = Golden_standard_dataset.fillna('NA')

# -----------------------------
# 5. Final Validation
# -----------------------------

Golden_standard_dataset['IPID'].is_unique
Golden_standard_dataset.info()

# -----------------------------
# 6. Export Final Output
# -----------------------------

Golden_standard_dataset.to_csv('C:\\Users\\thiru\\Downloads\\Question_5_dataset\\golden_discharge_record.csv', index=False)