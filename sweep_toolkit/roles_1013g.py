# -*- coding: utf-8 -*-
# 24h sweep collected 2026-10-13, run 1, descriptions 1076-1225.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
ROLES = [
{
 'folder': '32_VitalFluid_SoftwareDataEngineer_Eindhoven_NL',
 'co_slug': 'VitalFluid', 'role_slug': 'SoftwareDataEngineer', 'lang': 'en',
 'jd_id': '4478747935',
 'roleline': r'Software \& Data Engineer - Predictive Maintenance',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['lead', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'retail', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Software \& Data Engineer position at VitalFluid in Eindhoven. Using the data your machines already generate to predict issues before they happen, and owning the platform behind it, is very close to the work I did on spacecraft telemetry.",
  r"At the European Space Agency I worked on anomaly detection for operational telemetry, raising precision from 94.3 to 98.1 percent and cutting false alarms by 22 percent, and I led a team of interns on a Prognostics and Health Management system covering remaining useful life estimation, fault classification and root cause analysis. My MSc thesis modelled five years of atomic clock telemetry from 31 Galileo satellites, flagging anomalies that ESTEC engineers later confirmed. I built an industrial anomaly detection pipeline with monitoring and drift detection, and a data pipeline with validation, SQL and Docker.",
  r"I can take on the predictive maintenance models early, including investigating why a machine behaves differently in the field, and set up monitoring so model drift and data problems show up on the dashboards before they mislead a service specialist.",
  r"I have not applied the Azure data platform or Grafana professionally, and my cloud experience is limited to Azure OpenAI. I do not speak Dutch.",
  END_EN + r"As an Italian and therefore EU citizen I can work in the Netherlands without a permit, and I am available in Eindhoven. Thank you for your consideration.",
 ],
},
{
 'folder': '33_ErasmusMC_PhDModelingHeartRhythmDisorders_Rotterdam_NL',
 'co_slug': 'ErasmusMC', 'role_slug': 'PhDCardiacModeling', 'lang': 'en',
 'jd_id': '4479018891',
 'roleline': 'PhD Candidate - Computational Modelling',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'lead', 'comm'],
 'projects': ['galileo', 'hpc_llm', 'anomaly', 'transformer_music'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on modelling menopause-related heart rhythm disorders in the Translational Electrophysiology Unit at Erasmus MC. Building patient-specific models from real intra-operative mapping, ECG and vital-sign data, and feeding them into arrhythmia detection algorithms, combines the modelling and the applied machine learning I want to pursue in a doctorate.",
  r"My Bachelor's project in Florence was on Neural Ordinary Differential Equations, which is where my interest in dynamical systems and their numerical solution comes from. My MSc thesis at the European Space Agency developed a semi-supervised method for anomaly detection in time-series telemetry from 31 Galileo satellites, reaching a mean per-satellite F1 of 0.94 and identifying anomalies later confirmed by ESTEC engineers. At ESA I also defined the requirements for remaining useful life estimation and fault classification, and at Toyota Motor Europe I worked with finite element models and graph neural networks on 3D car meshes.",
  r"I would bring to the project experience with real, imperfect time-series data and rigorous evaluation, which fits the step from mechanistic model outputs to arrhythmia detection algorithms for your industrial partner.",
  r"I have no background in cardiac electrophysiology or physiology, and I have not built mechanistic multi-scale models in research. I have no peer-reviewed publications yet, and I do not speak Dutch.",
  END_EN + REFS_EN + r" As an EU citizen I can start in Rotterdam without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '34_nineDots_SoftwareEngineerPerformanceOptimisation_Dublin_IE',
 'co_slug': 'nineDots', 'role_slug': 'SoftwareEngineerPerformance', 'lang': 'en',
 'jd_id': '4476464417',
 'roleline': 'Software Engineer - Performance and Optimisation',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['hpc_llm', 'edge', 'anomaly', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Software Engineer, Performance and Optimisation role with your AI infrastructure client in Dublin. Finding out why compute-heavy systems behave the way they do, measuring it and making models run faster in production is the side of AI engineering I enjoy most.",
  r"On the Leonardo supercomputer at Cineca I ran LLM experiments on distributed GPU infrastructure, automated experiment orchestration and log collection, and applied quantization and model routing to reduce inference cost. I optimised a compact vision model for edge deployment with ONNX export and quantization, benchmarking latency, memory footprint and accuracy across configurations, and I compared FastFlow and PatchCore on accuracy against inference speed. I work in Python and on Linux daily, with C and C++ from university.",
  r"I can take on benchmarking and profiling of the AI workloads early, building reproducible measurements of latency, memory and throughput so each optimisation is judged on real data.",
  r"My C and C++ comes from university rather than professional work, and I have not applied CUDA or low-level profiling tools professionally.",
  END_EN + r"As an Italian and therefore EU citizen I can work in Ireland without a permit, and I am available in Dublin. Thank you for your consideration.",
 ],
},
]
