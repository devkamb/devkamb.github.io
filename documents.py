"""Generate the approved public CV and an optional one-page portfolio summary."""
import json
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, PageBreak
ROOT=Path(__file__).resolve().parent
D=json.loads((ROOT/'content.json').read_text())
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='NamePublic',fontName='Times-Roman',fontSize=23,leading=27,textColor=colors.HexColor('#252522'),spaceAfter=8))
styles.add(ParagraphStyle(name='SectionPublic',fontName='Helvetica-Bold',fontSize=11,leading=15,textColor=colors.HexColor('#96382d'),spaceBefore=13,spaceAfter=5,keepWithNext=True))
styles.add(ParagraphStyle(name='BodyPublic',fontName='Helvetica',fontSize=9.5,leading=13,spaceAfter=6))
def para(s,kind='BodyPublic'): return Paragraph(s,styles[kind])
def safe(s): return escape(s).replace('–','-').replace('—','-')
def heading(s): return para(safe(s),'SectionPublic')
def doc(path,items):
 SimpleDocTemplate(str(path),pagesize=(612,792),rightMargin=48,leftMargin=48,topMargin=40,bottomMargin=40,title='Prashanth Kambalapally | Academic CV',author='Prashanth Kambalapally').build(items)
out=ROOT/'assets';out.mkdir(exist_ok=True)
story=[para(D['name'],'NamePublic'),para('Ames, Iowa, USA | '+D['email']),para('<link href="https://devkamb.github.io/" color="#12675c">devkamb.github.io</link> | <link href="https://github.com/devkamb" color="#12675c">github.com/devkamb</link>')]
story+=[heading('EDUCATION'),para('<b>Iowa State University</b> | B.S. Computer Science | May 16, 2026'),para('Minor: Applied Artificial Intelligence | Cumulative GPA: 3.31/4.00'),para('Coursework: '+safe('; '.join(D['education']['courses'])))]
story+=[heading('RESEARCH EXPERIENCE'),para('<b>Undergraduate Senior Design Research Contributor</b> | Iowa State University | Fall 2025'),para(safe(D['research']['title'])),para('Five-person team | Client: Dr. Hung Phan | Instructor: Professor Simanta Mitra')]
for x in D['research']['contributions']: story.append(para('• '+safe(x)))
story.append(para('AI assistance was used during development and analysis. Fine-tuning was primarily led by a teammate.'))
story+=[heading('RESEARCH MANUSCRIPT'),para('<b>'+safe(D['research']['title'])+'</b> (December 2025). Unpublished, coauthored undergraduate senior-design manuscript. First-listed author.'),para('Contributions: manuscript preparation, prompt-engineering methodology, experimental interpretation, and research limitations.')]
story+=[heading('SELECTED PROJECTS')]
for x in D['projects']: story.append(KeepTogether([para('<b>'+safe(x['title'])+'</b> | '+safe(x['tools'])),para(safe(x['implementation']))]))
story+=[PageBreak(),para(D['name']+' · Academic CV','NamePublic'),heading('PROFESSIONAL & UNIVERSITY EXPERIENCE')]
for x in D['experience']: story.append(KeepTogether([para('<b>'+safe(x['title'])+'</b> | '+safe(x['period'])),para(safe(x['organization'])),para(safe(x['text']))]))
story+=[heading('SKILLS & RESEARCH INTERESTS')]
for x in D['skills']: story.append(para('<b>'+safe(x['title'])+':</b> '+safe(x['text'])))
story.append(para('Research interests: reliable AI, machine learning, software correctness, reproducible experiments, and AI-assisted scientific computing. Emerging interests: computational biology, protein-function prediction, computational genomics, and human-centered AI.'))
doc(out/'Prashanth-Kambalapally-Academic-CV.pdf',story)
summary=[para(D['name'],'NamePublic'),para('Computer Science Graduate | Applied AI | Software Systems &amp; Research'),para('<link href="https://devkamb.github.io/" color="#12675c">https://devkamb.github.io/</link> | '+D['email']),heading('BACKGROUND'),para(safe(D['intro'])),heading('FEATURED RESEARCH'),para('<b>'+safe(D['research']['title'])+'</b>'),para('Iowa State University | Fall 2025 | Five-person senior-design team'),para(safe(D['research']['overview'])),para('My work focused on prompt templates, YAML experiment configurations, comparisons of prompting strategies, failure analysis, and manuscript preparation. AI assistance was used in development and analysis; teammates primarily led fine-tuning and application development.'),para('The manuscript reports composite AQS results, not proof of semantic equivalence. Evaluation subsets differed and fine-tuning evaluation overlapped with training examples.'),para('<link href="'+D['research']['paper']+'" color="#12675c">Read the unpublished manuscript</link> | <link href="'+D['research']['repository']+'" color="#12675c">Research repository</link>'),heading('SELECTED SOFTWARE'),para('Python test automation and failure analysis; information retrieval with inverted indexes and TF-IDF-style ranking; a two-person React/Express/MySQL tutorial marketplace course project.'),heading('RESEARCH DIRECTIONS'),para('Reliable AI and software systems; reproducible computational methods; emerging interests in AI-assisted biological research and inspectable human-AI tools.'),para('<link href="https://devkamb.github.io/cv/" color="#12675c">Academic CV</link> | <link href="https://devkamb.github.io/projects/" color="#12675c">Project case studies</link>')]
doc(out/'Prashanth-Kambalapally-Research-Overview.pdf',summary)
print('Generated public CV and one-page research overview; personal phone excluded.')
