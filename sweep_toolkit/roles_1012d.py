# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-12 (fourth pass).
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '13_KIT_PhDLongContextVisionVLA_Karlsruhe_DE',
 'co_slug': 'KIT', 'role_slug': 'PhDLongContextVisionVLA', 'lang': 'en',
 'jd_id': '4477580135',
 'roleline': 'PhD Researcher - Efficient Long-Context Large Models for Vision and VLA Systems',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['vlqa', 'edge', 'hpc_llm', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on efficient long-context large models for vision and vision-language-action systems at the Institute of Measurement and Control Systems (MRT) at KIT. Making large models efficient enough to reason over long sensor histories in real vehicles combines the two things I have worked on most: large models and efficient deployment.",
  r"I built a vision-language pipeline with CLIP and BLIP-2, and trained and optimised a compact vision model for edge deployment with ONNX and quantization, benchmarking latency, memory and accuracy. On the Leonardo supercomputer at Cineca I ran large-scale experiments on the reasoning of large language models, using quantization and model routing to manage cost. For my MSc thesis at the European Space Agency I worked with five years of time-series sensor data from 31 Galileo satellites, and at Toyota Motor Europe I built a computer vision pipeline on car components.",
  r"I can bring practical experience with the accuracy, memory and latency trade-offs of large models on real hardware, which is central to making long-context models usable on the lab's experimental vehicles.",
  r"I have not worked on autonomous driving or vision-language-action models, and I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen. Thank you for your consideration.",
 ],
},
{
 'folder': '14_KPMGItaly_JuniorCreditRiskModelling_Milan_IT',
 'co_slug': 'KPMGCreditRisk', 'role_slug': 'JuniorCreditRiskModelling', 'lang': 'en',
 'jd_id': '4477587064',
 'roleline': 'Junior Credit Risk Modelling Analyst',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'research', 'comm', 'rag'],
 'projects': ['anomaly', 'galileo', 'hpc_llm', 'gptneo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Credit Risk Modelling position at KPMG in Milan. Building and validating quantitative models that banks rely on for their risk decisions is careful modelling work I would enjoy.",
  r"For my MSc thesis at the European Space Agency I modelled five years of time-series telemetry from 31 Galileo satellites, and validated models against confirmed events, raising precision from 94.3 to 98.1 percent. I learned to test models on data they were not built on and to explain to non-specialists when a model can be trusted. I work in Python and R, and I have worked abroad in Germany and Belgium.",
  r"I can bring rigorous model validation and clean, reproducible code to client engagements, which helps produce credit risk models and reviews that stand up to regulatory scrutiny.",
  r"I have not worked on credit risk models or with banking regulation, and I have not applied SAS or Stata professionally.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian citizen, native Italian speaker, and available for Milan. Thank you for your consideration.",
 ],
},
{
 'folder': '15_Detechtiv_ComputerVisionEngineer_Gothenburg_SE',
 'co_slug': 'Detechtiv', 'role_slug': 'ComputerVisionEngineer', 'lang': 'en',
 'jd_id': '4476006887',
 'roleline': 'Computer Vision Engineer',
 'toyota': ['cv', 'features', 'spotweld', 'gnn'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['edge', 'vlqa', 'anomaly', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Computer Vision Engineer position in Gothenburg, working on AI for dental X-ray analysis. Training detection, segmentation and keypoint models that are used in real clinics, in a small team where models go to production, is the applied computer vision I want to do.",
  r"I trained a compact vision model for defect detection and optimised it for deployment with ONNX and quantization, benchmarking accuracy, latency and memory. At Toyota Motor Europe I built a computer vision pipeline detecting strain-relevant corners and edges on car components, and I built a CLIP and BLIP-2 pipeline for querying industrial images. At the European Space Agency I evaluated models against confirmed events, raising precision from 94.3 to 98.1 percent.",
  r"I can contribute careful experiments and evaluation on clinical data, including checks on annotation quality, so improvements in accuracy are real and reliable before features reach dentists.",
  r"I have not worked with medical images or dental data, and I do not speak Swedish.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Sweden without a permit. Thank you for your consideration.",
 ],
},
]
