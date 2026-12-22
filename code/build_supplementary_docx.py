# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

W=Path(r'C:\Users\XYYL\Desktop\_work\direction01'); D=Path(r'C:\Users\XYYL\Desktop\Direction01_SCI_Manuscript_20261222'); F=D/'Figures'

def setr(r,size=11,bold=False,sup=False):
    r.font.name='Times New Roman'; r.font.size=Pt(size); r.font.bold=bold; r.font.superscript=sup
    return r

def newdoc():
    d=Document(); s=d.sections[0]
    s.page_width=Cm(21); s.page_height=Cm(29.7)
    for a in ['top_margin','bottom_margin','left_margin','right_margin']: setattr(s,a,Cm(2.5))
    st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(11); st.paragraph_format.line_spacing=1.3; st.paragraph_format.space_after=Pt(4)
    for nm,sz in [('Heading 1',14),('Heading 2',12)]:
        h=d.styles[nm]; h.font.name='Times New Roman'; h.font.size=Pt(sz); h.font.bold=True; h.font.color.rgb=RGBColor(0,0,0)
    return d

def addinline(p,txt,size=11):
    for i,x in enumerate(txt.split('**')):
        if x:
            rr=p.add_run(x); setr(rr,size=size,bold=(i%2==1))

def para(d,txt,size=11,align=WD_ALIGN_PARAGRAPH.LEFT):
    p=d.add_paragraph(); p.alignment=align; addinline(p,txt,size); return p

def table(d,caption,headers,rows,widths):
    p=d.add_paragraph(); p.paragraph_format.keep_with_next=True; addinline(p,caption,10)
    t=d.add_table(rows=1,cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=''; pp=c.paragraphs[0]; pp.alignment=WD_ALIGN_PARAGRAPH.CENTER; pp.paragraph_format.line_spacing=1.0
        rr=pp.add_run(h); setr(rr,9,True)
    for row in rows:
        cc=t.add_row().cells
        for i,v in enumerate(row):
            cc[i].text=''; pp=cc[i].paragraphs[0]; pp.alignment=WD_ALIGN_PARAGRAPH.CENTER; pp.paragraph_format.line_spacing=1.0
            rr=pp.add_run(str(v)); setr(rr,9)
    for row in t.rows:
        for i,w in enumerate(widths): row.cells[i].width=Cm(w)
        row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    # minimal borders: top and bottom lines + header bottom
    tblPr=t._tbl.tblPr; bes=OxmlElement('w:tblBorders')
    for e in ['top','bottom']:
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'10'); x.set(qn('w:color'),'000000'); bes.append(x)
    for e in ['left','right','insideH','insideV']:
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'nil'); bes.append(x)
    tblPr.append(bes)
    return t

def fig(d,path,cap):
    pp=d.add_paragraph(); pp.alignment=WD_ALIGN_PARAGRAPH.CENTER; pp.add_run().add_picture(str(path),width=Cm(16.0))
    para(d,cap,10)

d=newdoc()
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; rr=p.add_run('Supplementary Information'); setr(rr,17,True)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; rr=p.add_run('Environmental context imposes a steep calibration boundary on multi-class motor-imagery decoding'); setr(rr,12)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; rr=p.add_run('Xiaoyu Yang, Xiangzhu Li, Li Li and Li Zhang'); setr(rr,11)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; rr=p.add_run('Journal of Neural Engineering — initial submission'); setr(rr,10)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.LEFT; rr=p.add_run('Contents: Supplementary Table S1; Supplementary Figures S1–S2; Supplementary Data S1 (participant-level source data, XLSX); Supplementary Code.'); setr(rr,10)

d.add_heading('Supplementary Table S1 | Low-channel pilot reference',level=1)
para(d,'The values below are the previously reported two-class ds003810 pilot and are included as an implementation reference only. That dataset contains a single environment per session, has 10 participants and 15 EEG channels at 125 Hz, and was not included in the environment-gap inference of this manuscript. The table is reproduced from the prior analysis to make the reference transparent.',10)
table(d,'Supplementary Table S1. Previously analysed OpenNeuro ds003810 low-channel pilot (2-class MI vs rest; n = 10; 15 channels; 125 Hz).', ['Method','Accuracy (%), mean ± s.d.'],[
 ['Source MDM (LOSO)','56.64 ± 11.65'],['EA-MDM (LOSO)','66.49 ± 12.49'],['RTSA (LOSO)','72.75 ± 7.47'],['Within-subject T-LDA (5-fold CV)','74.75 ± 7.82']],[6.0,5.0])
para(d,'MDM, minimum distance to mean; LOSO, leave-one-subject-out; RTSA, Euclidean alignment followed by tangent-space linear discriminant analysis; T-LDA, tangent-space linear discriminant analysis. Values are quoted from the prior pilot; they are not reanalysed here.',9)

d.add_page_break(); d.add_heading('Supplementary Figures',level=1)
para(d,'**Supplementary Figure S1 | Row-normalized confusion matrices for four-class Graz decoding (n = 14).** **a**, Within-environment five-fold cross-validation. **b**, Cross-environment Euclidean alignment. Numbers are row-normalized percentages; columns are the predicted class. Each true class had 1,700 trials across the two environments and both transfer directions. Raw counts are available in Supplementary Data S1 (sheets S5_graz_confusion_within and S5_graz_confusion_cross).',10)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(str(F/'Supplementary_Figure_S1_confusion.png'),width=Cm(16.5)); p.paragraph_format.space_after=Pt(8)
para(d,'**Supplementary Figure S2 | Direction-specific cross-environment accuracy in the Graz cohort (four classes, n = 14).** Each dot is a participant; lines join the same participant. Black bars and error bars show means and 95% bootstrap CIs. Scene 1 → 2 is training in the simulated hospital ward and testing in the shielded laboratory; Scene 2 → 1 is the reverse. Nine of 14 participants were more accurate when tested in the laboratory; the mean difference between directions was 2.82 pp (95% CI 0.38–5.39; two-sided paired Wilcoxon P = 0.055).',10)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(str(F/'Supplementary_Figure_S2_direction.png'),width=Cm(12.5))
para(d,'The direction-specific analysis was exploratory and was not corrected for multiplicity.',9)

d.add_heading('Supplementary Data S1',level=1)
para(d,'The accompanying Excel workbook contains the participant-level values behind Figures 2–5 and Tables 2–4, the calibration curves by participant and direction, the two confusion matrices, and the class-subset sensitivity analyses. Sheet names are self-describing; the README sheet gives the column definitions and display precisions.',10)
para(d,'The Supplementary Code archive contains the preprocessing, covariance, tangent-space, cross-validation, calibration, bootstrap and plotting scripts. Data files are not redistributed; source datasets are identified by persistent DOI in the main manuscript.',10)
d.save(str(D/'Direction01_Supplementary_Information.docx'))
print('saved SI docx')
