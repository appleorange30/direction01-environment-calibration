# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from pathlib import Path

D=Path(r'C:\Users\XYYL\Desktop\Direction01_SCI_Manuscript_20261222')
doc=Document(); s=doc.sections[0]
s.page_width=Cm(21); s.page_height=Cm(29.7); s.left_margin=Cm(2.5); s.right_margin=Cm(2.5); s.top_margin=Cm(2.5); s.bottom_margin=Cm(2.5)
st=doc.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(11); st.paragraph_format.space_after=Pt(8); st.paragraph_format.line_spacing=1.25

def p(txt,bold=False,align=WD_ALIGN_PARAGRAPH.LEFT,after=8):
    q=doc.add_paragraph(); q.alignment=align; q.paragraph_format.space_after=Pt(after)
    r=q.add_run(txt); r.font.name='Times New Roman'; r.font.size=Pt(11); r.font.bold=bold
    return q

p('22 December 2026')
p('Editorial Office\nJournal of Neural Engineering')
p('Dear Editors,',after=12)
p('We are pleased to submit our manuscript entitled “Environmental context imposes a steep calibration boundary on multi-class motor-imagery decoding” for consideration as a Paper in Journal of Neural Engineering.')
p('Motor-imagery decoders are usually trained and evaluated in the same laboratory, yet clinical use takes them into a different sensory, acoustic and social setting. We used a paired-environment dataset (OpenNeuro ds007221, Graz subcohort) in which 14 healthy participants performed the same four-class task in a simulated hospital ward and in a shielded laboratory. Within-environment five-fold accuracy was 55.9%; after the environment change, the same participants reached only 31.7% when target labels were absent, even with Euclidean alignment. Accuracy was lower in 13 of 14 participants. A decoder trained on 13 other participants in the same environment reached 41.3%, showing that the environment penalty was larger than this subject-variability comparator.')
p('The effect was class-selective: recall for left- and right-hand imagery remained 44–45%, whereas recall for feet and rest fell to 19% each. Calibrating on target-environment labels improved performance gradually: 40 labelled trials per class (160 trials) recovered 79.9% of the gap, but accuracy remained 4.9 percentage points below the within-environment reference. By contrast, a conventional four-class session shift in BCIC IV 2a (n = 9) was only 2.2 percentage points and was matched by 20 labels per class; a two-class SSMVEP-MI cohort (n = 22) showed a 4.7-point gap, close to the Graz left/right subproblem (6.9 points). These comparisons show that cross-session robustness should not be assumed to imply environmental robustness, and that calibration budgets should be reported in the environment where a decoder is to be used.')
p('The manuscript is original, is not under consideration elsewhere, and all authors have approved the submission. All datasets are public and are cited by DOI. Participant-level source data, all requested summary statistics and the analysis code are provided with the submission. The authors declare no competing interests.')
p('We hope the work will be useful to readers working on the robustness, calibration and clinical translation of brain–computer interfaces. Thank you for your consideration.')
p('Yours sincerely,')
p('Li Zhang, on behalf of all authors\nCenter for Brain-Computer Interface and Neuromodulation, Shenzhen Hospital of Integrated Traditional Chinese and Western Medicine, No. 528 Xinsha Road, Shajing Street, Shajing Subdistrict, Bao\'an District, Shenzhen City, Guangdong Province, China, 518104\nE-mail: zhanglith@163.com')

doc.save(str(D/'Direction01_Cover_Letter_JNE.docx'))
print('saved cover letter')
