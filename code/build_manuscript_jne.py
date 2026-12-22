# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
import re

W = Path(r'C:\Users\XYYL\Desktop\_work\direction01')
D = Path(r'C:\Users\XYYL\Desktop\Direction01_SCI_Manuscript_20261222')
FIG = D / 'Figures'

TITLE = 'Environmental context imposes a steep calibration boundary on multi-class motor-imagery decoding'
AFF1 = "Center for Brain-Computer Interface and Neuromodulation, Shenzhen Hospital of Integrated Traditional Chinese and Western Medicine, No. 528 Xinsha Road, Shajing Street, Shajing Subdistrict, Bao'an District, Shenzhen City, Guangdong Province, China, 518104"
AFF2 = 'Shenzhen Clinical College of Integrated Chinese and Western Medicine, Guangzhou University of Chinese Medicine, Shenzhen, Guangdong 518104, China'
KEYWORDS = 'motor imagery; brain–computer interface; electroencephalography; cross-environment generalization; Riemannian geometry; calibration'
RUNNING = 'Environmental calibration boundary in motor-imagery decoding'
EMAILS = 'Xiaoyu Yang: neuyangxiaoyu@gmail.com; Xiangzhu Li: lxz142537@163.com; Li Li: 19892072937@163.com; Li Zhang: zhanglith@163.com'


def set_run(r, size=12, bold=False, italic=False, color=(0,0,0), sup=False):
    r.font.name = 'Times New Roman'
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
    r.font.color.rgb = RGBColor(*color); r.font.superscript = sup
    return r


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21); sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)
    sec.header_distance = Cm(1.2); sec.footer_distance = Cm(1.2)
    ln = OxmlElement('w:lnNumType'); ln.set(qn('w:countBy'), '1'); ln.set(qn('w:restart'), 'continuous')
    sec._sectPr.append(ln)
    normal = doc.styles['Normal']
    normal.font.name = 'Times New Roman'; normal.font.size = Pt(12)
    normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'SimSun')
    normal.paragraph_format.line_spacing = 2.0; normal.paragraph_format.space_after = Pt(0)
    for name, size, before, after in (('Heading 1', 14, 18, 8), ('Heading 2', 12, 12, 6)):
        st = doc.styles[name]
        st.font.name = 'Times New Roman'; st.font.size = Pt(size); st.font.bold = True
        st.font.color.rgb = RGBColor(0,0,0)
        st.paragraph_format.space_before = Pt(before); st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.keep_with_next = True
    # footer: Page X of Y
    footer = sec.footer; fp = footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run('Page '); set_run(r, size=9)
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
    rr = OxmlElement('w:r'); rt = OxmlElement('w:t'); rt.text = '1'; rr.append(rt); fld.append(rr); fp._p.append(fld)
    r = fp.add_run(' of '); set_run(r, size=9)
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'NUMPAGES')
    rr = OxmlElement('w:r'); rt = OxmlElement('w:t'); rt.text = '1'; rr.append(rt); fld.append(rr); fp._p.append(fld)
    hp = sec.header.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = hp.add_run(RUNNING); set_run(r, size=9, color=(90,90,90))
    doc.core_properties.title = TITLE
    doc.core_properties.subject = 'Journal of Neural Engineering initial submission manuscript'
    doc.core_properties.author = 'Xiaoyu Yang, Xiangzhu Li, Li Li, Li Zhang'
    doc.core_properties.keywords = KEYWORDS
    return doc


def add_inline(p, text, size=12, bold_default=False):
    for i, part in enumerate(text.split('**')):
        if part:
            r = p.add_run(part); set_run(r, size=size, bold=(bold_default or i % 2 == 1))
    return p


def para(doc, text='', size=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=True, before=0, after=0, line_spacing=2.0):
    p = doc.add_paragraph(); p.alignment = align
    p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line_spacing
    if first_indent: p.paragraph_format.first_line_indent = Cm(1.27)
    add_inline(p, text, size=size, bold_default=bold)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_heading('', level=level)
    add_inline(p, text, size=(14 if level == 1 else 12), bold_default=True)
    for r in p.runs: r.font.color.rgb = RGBColor(0,0,0)
    return p


def add_sup_author_line(doc):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    xs = [('Xiaoyu Yang','1,2'), ('Xiangzhu Li','1,2'), ('Li Li','1,2'), ('Li Zhang','1,2,*')]
    for i, (nm, sup) in enumerate(xs):
        r = p.add_run(nm); set_run(r, size=12)
        r = p.add_run(sup); set_run(r, size=8, sup=True)
        if i < len(xs)-2: r = p.add_run(', '); set_run(r, size=12)
        elif i == len(xs)-2: r = p.add_run(' and '); set_run(r, size=12)
    return p


def add_title_page(doc, metrics=True):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Journal of Neural Engineering (IOP Publishing)  |  PAPER'); set_run(r, size=10, bold=True, color=(90,90,90))
    p.paragraph_format.space_after = Pt(18)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(TITLE); set_run(r, size=17, bold=True)
    p.paragraph_format.space_after = Pt(20)
    add_sup_author_line(doc)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('1 '); set_run(r, size=9, sup=True); r = p.add_run(AFF1); set_run(r, size=9)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('2 '); set_run(r, size=9, sup=True); r = p.add_run(AFF2); set_run(r, size=9)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('ORCID iDs'); set_run(r, size=9, bold=True)
    for nm, oid in [('Xiaoyu Yang','0009-0002-4145-6429'),('Xiangzhu Li','0009-0002-4157-6201'),('Li Li','0009-0007-3082-8406'),('Li Zhang','0000-0003-3385-1373')]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(nm + ': https://orcid.org/' + oid); set_run(r, size=9)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('* Corresponding author: Li Zhang  ·  E-mail: zhanglith@163.com'); set_run(r, size=10)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Author e-mail addresses: ' + EMAILS); set_run(r, size=9)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Running title: ' + RUNNING); set_run(r, size=10)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Keywords: ' + KEYWORDS); set_run(r, size=10)
    if metrics:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run('Abstract: 293 words. Main text: 4,435 words (Introduction–Conclusions; abstract, references, legends and tables excluded). 5 figures, 4 tables, 34 references.'); set_run(r, size=10)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run('Manuscript date: 22 December 2026. Initial submission draft.'); set_run(r, size=10)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run('Article type: Paper. This is a one-column, double-spaced manuscript in JNE initial-submission format.'); set_run(r, size=10)
    return doc


def add_paragraph_blocks(doc, text):
    for block in [x.strip() for x in text.strip().split('\n\n') if x.strip()]:
        if block.startswith('### '):
            add_heading(doc, block[4:], 2)
        elif block.startswith('## '):
            add_heading(doc, block[3:], 1)
        else:
            para(doc, block, size=12)


def add_table_from_rows(doc, caption, headers, rows, widths, font_size=8.2, note=''):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(3); p.paragraph_format.keep_with_next = True
    add_inline(p, caption, size=9.5, bold_default=True)
    table = doc.add_table(rows=1, cols=len(headers)); table.alignment = WD_TABLE_ALIGNMENT.CENTER; table.autofit = False
    for i,h in enumerate(headers):
        c = table.rows[0].cells[i]; c.text = ''
        pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pp.paragraph_format.line_spacing = 1.0; pp.paragraph_format.space_after = Pt(2); pp.paragraph_format.space_before = Pt(2)
        r = pp.add_run(h); set_run(r, size=font_size, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for i,v in enumerate(row):
            cells[i].text = ''
            pp = cells[i].paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pp.paragraph_format.line_spacing = 1.0; pp.paragraph_format.space_after = Pt(2); pp.paragraph_format.space_before = Pt(2)
            r = pp.add_run(str(v)); set_run(r, size=font_size)
    for row in table.rows:
        for i,w in enumerate(widths): row.cells[i].width = Cm(w)
        trPr = row._tr.get_or_add_trPr(); trPr.append(OxmlElement('w:cantSplit'))
    trPr = table.rows[0]._tr.get_or_add_trPr(); trPr.append(OxmlElement('w:tblHeader'))
    # three-line border via tblBorders; remove all then add top/bottom
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','bottom'):
        el = OxmlElement('w:'+edge); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'12'); el.set(qn('w:color'),'000000'); borders.append(el)
    for edge in ('left','right','insideH','insideV'):
        el = OxmlElement('w:'+edge); el.set(qn('w:val'),'nil'); borders.append(el)
    tblPr.append(borders)
    for cell in table.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        tcb = tcPr.find(qn('w:tcBorders'))
        if tcb is None:
            tcb = OxmlElement('w:tcBorders'); tcPr.append(tcb)
        be = OxmlElement('w:bottom'); be.set(qn('w:val'),'single'); be.set(qn('w:sz'),'6'); be.set(qn('w:color'),'000000'); tcb.append(be)
    if note:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(10); p.paragraph_format.line_spacing = 1.0
        r = p.add_run(note); set_run(r, size=8.2)
    return table


def add_tables(doc):
    add_heading(doc, 'Tables', 1)

    t1_headers = ['Cohort', 'Source (version)', 'n', 'EEG\nchannels', 'Sampling\nrate (Hz)', 'Classes', 'Role']
    t1_rows = [
        ['Graz', 'OpenNeuro ds007221 (v1.0.3)', '14', '60', '250', 'Left hand, right hand, feet, rest (4)', 'Primary; paired ward/laboratory'],
        ['SSMVEP-MI', 'OpenNeuro ds007221 (v1.0.3)', '22', '60', '250', 'Left hand, right hand (2; MI only)', 'Exploratory replication; paired ward/laboratory'],
        ['BCIC IV 2a', 'BCI Competition IV (via MOABB)', '9', '22', '250', 'Left hand, right hand, feet, tongue (4)', 'Session-shift comparator'],
        ['Low-channel pilot', 'OpenNeuro ds003810 (v2.0.2)', '10', '15', '125', 'MI vs rest (2)', 'Prior methods pilot; not used for environment inference'],
    ]
    add_table_from_rows(doc, 'Table 1. Datasets and cohorts.', t1_headers, t1_rows, [1.8,3.1,.75,1.15,1.35,3.65,4.1], 7.8,
        'All cohorts comprised separate participant groups. Graz and SSMVEP-MI are subcohorts of the same OpenNeuro release. SSMVEP-MI values refer only to the two left/right motor-imagery classes; action-observation trials were not analysed. Graz had 240 trials per scene (60 per class), except sub-04 Scene 2 and sub-13 Scene 1 (280; 70 per class). BCIC IV 2a had 288 trials per session (72 per class). The pilot cohort was not included in environment inference. MI, motor imagery.')

    t2_headers = ['Evaluation', 'Accuracy (%), mean ± s.d.', 'Loss vs within-environment (pp) [95% CI]', 'P']
    t2_rows = [
        ['Within environment (5-fold CV)', '55.95 ± 16.93', 'reference', '—'],
        ['Cross environment, EA', '31.72 ± 6.32', '24.23 [16.40–31.84]', '0.00061'],
        ['Cross environment, no EA', '25.71 ± 2.06', '30.24 [21.98–38.17]', '0.00012'],
        ['Same environment, LOSO', '41.34 ± 9.58', '14.61 [9.67–19.38]', '0.00061'],
    ]
    doc.add_page_break(); add_table_from_rows(doc, 'Table 2. Within-participant decoding accuracy in the four-class Graz cohort (n = 14; chance 25%).', t2_headers, t2_rows, [4.2,3.40,4.90,1.60], 8.2,
        'Accuracy is the mean over the two environment-specific estimates (within) or over both transfer directions (cross). Loss = within-environment minus comparator; positive values indicate lower accuracy after transfer. P: two-sided paired Wilcoxon signed-rank test against the within-environment reference. 95% CI: percentile bootstrap across participants (20,000 resamples). EA: Euclidean alignment using the unlabelled target covariance. LOSO: leave-one-subject-out classification trained on the 13 other participants. No EA: tangent representation referenced to the source covariance mean.')

    t3_headers = ['k per class', 'Total labels', 'Accuracy (%), mean ± s.d.', '95% CI', 'Recovery (%)', 'P vs k = 0', 'q (BH)']
    t3_rows = [
        ['0','0','31.72 ± 6.32','28.53–34.88','0.0','—','—'],
        ['5','20','35.28 ± 7.77','31.43–39.27','14.7','0.0419','0.0419'],
        ['10','40','39.57 ± 10.99','34.19–45.19','32.4','0.00403','0.00504'],
        ['20','80','44.99 ± 13.54','38.21–51.81','54.7','0.000854','0.00142'],
        ['30','120','48.02 ± 14.65','40.74–55.45','67.3','0.000610','0.00142'],
        ['40','160','51.09 ± 15.39','43.27–58.76','79.9','0.000366','0.00142'],
    ]
    doc.add_page_break(); add_table_from_rows(doc, 'Table 3. Calibration-budget recovery of the four-class Graz environment gap (n = 14).', t3_headers, t3_rows, [1.25,1.35,2.50,1.70,1.60,1.55,1.50], 7.7,
        'k, labelled target trials per class (4k total). A_k is mean accuracy over both transfer directions and 20 stratified random subsampling repeats; for k = 0 all target trials were evaluated. Recovery = 100 × (A_k − A_0)/(A_within − A_0); A_0 = 31.72% and A_within = 55.95%. P: two-sided paired Wilcoxon signed-rank test vs k = 0; q: Benjamini–Hochberg adjusted P across the five tests. CI: percentile bootstrap across participants. The smallest tested budget reaching at least 80% recovery was 40 trials per class (160 labels).')

    t4_headers = ['Cohort / class set', 'n', 'Chance (%)', 'Within (%)', 'Cross, EA (%)', 'Gap (pp) [95% CI]', 'P']
    t4_rows = [
        ['Graz, 4 classes', '14', '25.0', '55.95', '31.72', '24.23 [16.40–31.84]', '0.00061'],
        ['Graz, left/right/feet', '14', '33.3', '62.74', '47.79', '14.95 [8.86–21.18]', '0.00305'],
        ['Graz, left/right', '14', '50.0', '70.46', '63.57', '6.89 [2.65–10.84]', '0.0134'],
        ['SSMVEP-MI, left/right', '22', '50.0', '68.67', '63.98', '4.69 [1.32–8.09]', '0.00927'],
        ['BCIC IV 2a, 4 classes (session shift)', '9', '25.0', '65.79', '63.56', '2.23 [0.54–4.03]', '0.0547'],
    ]
    doc.add_page_break(); add_table_from_rows(doc, 'Table 4. Class-set and cohort comparisons of the within−cross accuracy gap.', t4_headers, t4_rows, [4.15,.55,.95,1.35,1.35,3.50,1.15], 7.7,
        'Values are group means. Gap = within − cross accuracy; positive values indicate loss after transfer. The BCIC row is a session shift, not an environment contrast. SSMVEP-MI used the left/right MI classes only. P: two-sided paired Wilcoxon signed-rank test across participants. 95% CIs: percentile bootstrap across participants. Chance depends on the number of classes.')


def add_figures(doc):
    add_heading(doc, 'Figures', 1)
    leg = (W / 'figure_legends.md').read_text(encoding='utf-8').split('\n\n')
    # first is heading
    caps = [x.strip() for x in leg[1:] if x.strip()]
    imgs = ['Figure1_design_and_analysis.png','Figure2_environment_gap.png','Figure3_calibration_boundary.png','Figure4_session_shift_comparison.png','Figure5_classset_and_replication.png']
    for i,(img,cap) in enumerate(zip(imgs,caps)):
        if i: doc.add_page_break()
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run('Figure %d'%(i+1)); set_run(r, size=11, bold=True)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(FIG/img), width=Cm(16.0))
        p.paragraph_format.space_after = Pt(4)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_inline(p, cap, size=9.0)


def main():
    core = (W / 'manuscript_numbered_core.md').read_text(encoding='utf-8').strip()
    # split title / abstract / body
    title0 = core.splitlines()[0][2:].strip()
    assert title0 == TITLE
    i_abs = core.index('## Abstract')
    i_intro = core.index('## 1. Introduction')
    abs_text = core[i_abs+len('## Abstract'):i_intro].strip()
    body = core[i_intro:]
    doc = new_doc()
    add_title_page(doc)
    doc.add_page_break()
    # abstract
    add_heading(doc, 'Abstract', 1)
    for block in [x.strip() for x in abs_text.split('\n\n') if x.strip()]:
        m = re.match(r'^(Objective|Approach|Main results|Significance)\.\s*(.*)$', block, flags=re.S)
        if not m: raise ValueError(block[:80])
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Cm(1.27); p.paragraph_format.line_spacing = 2.0
        r = p.add_run(m.group(1) + '. '); set_run(r, size=12, bold=True)
        r = p.add_run(m.group(2)); set_run(r, size=12)
    p = doc.add_paragraph(); p.paragraph_format.line_spacing = 2.0; p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Keywords: '); set_run(r, size=11, bold=True)
    r = p.add_run(KEYWORDS); set_run(r, size=11)
    # body
    add_paragraph_blocks(doc, body)
    # declarations
    decl = (W / 'declarations.md').read_text(encoding='utf-8').strip()
    decl_blocks = [x.strip() for x in decl.split('\n\n') if x.strip()]
    assert decl_blocks[0].startswith('## ')
    add_heading(doc, 'Declarations', 1)
    for b in decl_blocks[1:]:
        para(doc, b, size=11)
    # references
    doc.add_page_break()
    refs = (W / 'references_numbered.md').read_text(encoding='utf-8').strip()
    ref_lines = [l.strip() for l in refs.splitlines() if l.strip() and not l.startswith('## ')]
    add_heading(doc, 'References', 1)
    for line in ref_lines:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(0.9); p.paragraph_format.first_line_indent = Cm(-0.9)
        p.paragraph_format.line_spacing = 1.35; p.paragraph_format.space_after = Pt(2)
        r = p.add_run(line); set_run(r, size=10.3)
    # legends
    doc.add_page_break()
    lgs = (W / 'figure_legends.md').read_text(encoding='utf-8').strip()
    add_heading(doc, 'Figure legends', 1)
    for b in [x.strip() for x in lgs.split('\n\n') if x.strip()]:
        if b.startswith('## '): continue
        p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.35; p.paragraph_format.space_after = Pt(7); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_inline(p, b, size=10.2)
    # tables
    doc.add_page_break(); add_tables(doc)
    # figures
    doc.add_page_break(); add_figures(doc)
    out = D / 'Direction01_Main_Manuscript_JNE.docx'
    doc.save(str(out)); print('saved',out)
    # separate title page
    tdoc = new_doc(); add_title_page(tdoc); tdoc.save(str(D / 'Direction01_Title_Page_JNE.docx')); print('saved title page')
    return doc

if __name__ == '__main__':
    main()
