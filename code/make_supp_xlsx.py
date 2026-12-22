import pandas as pd, glob, os
from pathlib import Path
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
T=Path(r'C:\Users\XYYL\Desktop\Direction01_SCI_Manuscript_20261222\Tables')
D=Path(r'C:\Users\XYYL\Desktop\Direction01_SCI_Manuscript_20261222')
files=sorted(T.glob('*.csv'))
readme=[['Direction 01 supplementary source data'],[''],['Sheets contain participant-level values and summary data behind the main figures and tables.'],[''],['Sheet','Rows','Columns','Content']]
content={'S2_graz_per_subject.csv':'Graz primary cohort: within-environment, cross-environment, no-EA and LOSO accuracies per participant.',
'S3_graz_calibration_per_subject.csv':'Graz calibration: accuracy for each participant, transfer direction and per-class label budget k.',
'S4_graz_calibration_summary.csv':'Graz calibration summary: means, s.d., bootstrap CIs, recovery, paired P and BH q.',
'S5_graz_confusion_cross.csv':'Graz cross-environment confusion matrix (raw trial counts; rows = true class).',
'S5_graz_confusion_within.csv':'Graz within-environment confusion matrix (raw trial counts; rows = true class).',
'S6_graz_classset_per_subject.csv':'Graz class-subset sensitivity: within and cross accuracies for left/right and left/right/feet.',
'S7_ssmvep_per_subject.csv':'SSMVEP-MI two-class replication per participant (22 complete pairs).',
'S8_bcic_per_subject.csv':'BCIC IV 2a session-shift comparator per participant.',
'S9_bcic_calibration_per_subject.csv':'BCIC IV 2a calibration accuracy per participant, direction and k.'}
for f in files:
    df=pd.read_csv(f); readme.append([f.stem,len(df),len(df.columns),content.get(f.name,'')])
with pd.ExcelWriter(D/'Direction01_Supplementary_Data_S1.xlsx',engine='openpyxl') as xw:
    pd.DataFrame(readme,columns=['A','B','C','D']).to_excel(xw,sheet_name='README',index=False,header=False)
    for f in files:
        df=pd.read_csv(f); df.to_excel(xw,sheet_name=f.stem[:31],index=False)
    wb=xw.book
    for ws in wb.worksheets:
        ws.freeze_panes='A2' if ws.title!='README' else 'A1'
        for cell in ws[1] if ws.title!='README' else ws[1]:
            cell.font=Font(bold=True); cell.fill=PatternFill('solid',fgColor='D9E2F3'); cell.alignment=Alignment(wrap_text=True,vertical='center')
        for col in range(1,ws.max_column+1):
            maxlen=ws.cell(1,col).value or ''
            maxlen=max([len(str(ws.cell(r,col).value or '')) for r in range(1,min(ws.max_row,80)+1)] or [10])
            ws.column_dimensions[get_column_letter(col)].width=min(maxlen+2,55)
print('wrote xlsx sheets',len(files)+1)
