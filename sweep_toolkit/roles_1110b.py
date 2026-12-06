# -*- coding: utf-8 -*-
# 2026-11-10 run 2: 7h window, DE/CH/NL/BE, high-likelihood roles only. Numbering continues from 09.
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
def eu(country, city):
    return r"As an Italian and therefore EU citizen I can work in %s without a permit, and I can relocate to %s. Thank you for your consideration." % (country, city)

AGENT = (r"I built an agentic research assistant with LangGraph that uses tools, retries failed steps and keeps memory across turns, "
         r"with tracing, latency tracking and quality monitoring, and I shipped a multi-step AI workflow with tool use and structured outputs "
         r"for internal automation through FastAPI and Docker.")
ESA_RAG = (r"At the European Space Agency I designed and evaluated RAG workflows and anomaly detection in live systems, cutting reporting time "
           r"by 70 percent and raising precision from 94.3 to 98.1 percent while reducing false alarms by 22 percent.")
THESIS = (r"My MSc thesis at ESA was a semi-supervised autoencoder for anomaly detection on five years of telemetry from 31 Galileo satellites, "
          r"with per-satellite thresholds on heavily imbalanced data, reaching a mean F1 of 0.94; it flagged anomalies that ESTEC engineers later confirmed.")
HPC = (r"On the Leonardo supercomputer at Cineca I designed and compared reasoning setups with memory, chain-of-thought prompting and tool use, "
       r"and automated experiment orchestration and log collection on distributed GPU infrastructure.")
VISION = (r"I built an industrial visual anomaly detection pipeline end to end, comparing FastFlow and PatchCore at an AUROC above 97 percent "
          r"while analysing accuracy, inference speed and false-positive trade-offs, and added monitoring and drift detection after deployment.")
DATA = (r"I built a Python pipeline for more than 250,000 scientific metadata entries with cleaning, normalisation and validation, served through "
        r"a FastAPI microservice, and an end-to-end data pipeline with cleaning, validation and SQL aggregation that I containerised with Docker.")
GOE = r"G\"ottingen"

ROLES = [
{
 'folder': '09_HARMAN_DigitalAIEnablementAssociate_Munich_DE',
 'co_slug': 'HARMAN', 'role_slug': 'DigitalAIEnablementAssociate', 'lang': 'en',
 'jd_id': '4487818205',
 'roleline': 'AI Engineer, GenAI and Data Applications',
 'toyota': ['features', 'cv', 'gnn', 'spotweld'],
 'esa': ['rag', 'lead', 'metrics', 'comm'],
 'projects': ['langgraph', 'prod_ai', 'retail', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the CG Digital and AI Enablement Associate position at HARMAN, working from Munich with customer-facing teams across Europe. Finding where data and AI can remove manual work, building a prototype in Python and SQL, and then making sure people actually use it in their daily work is the kind of role I want after my first industry experience.",
  ESA_RAG + r" " + AGENT + r" " + DATA + r" I work in Python and SQL with Pandas and scikit-learn, and with LangChain, LangGraph, vector databases and Azure OpenAI.",
  r"I would bring working experience with LLM assistants, retrieval and agents, together with the habit of validating data and outputs before anyone relies on them. At ESA I led a team of interns on a Prognostics and Health Management system, defining the requirements for each module, and I presented results to interdisciplinary teams, which is close to turning a business need into a use case and sharing reusable patterns with colleagues.",
  r"I have not worked in sales or customer operations, and I have not built solutions on ERP data or with Microsoft Fabric or Power BI. I do not speak German.",
  END_EN + eu('Germany', 'Munich'),
 ],
},
{
 'folder': '10_SafeAD_MachineLearningEngineer_Karlsruhe_DE',
 'co_slug': 'SafeAD', 'role_slug': 'MachineLearningEngineer', 'lang': 'en',
 'jd_id': '4489607534',
 'roleline': 'Machine Learning Engineer, Computer Vision',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['anomaly', 'edge', 'galileo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Machine Learning Engineer position at SafeAD in Karlsruhe, for the Perception Tasks topic. Training one core autonomy model across platforms, streamlining the training pipeline and testing the result in your own vehicle is the kind of applied deep learning I want to work on.",
  r"At Toyota Motor Europe I built a computer vision pipeline that detects strain-relevant corners and edges on a car B-pillar, and engineered rotation-invariant geometric features on 3D mesh data for a graph neural network. " + VISION + r" I also trained a compact vision model for defect detection and optimised it for edge deployment with ONNX export and quantisation, benchmarking latency, memory and accuracy. " + THESIS + r" I work in Python with PyTorch, and I also program in C/C++.",
  r"I would bring careful evaluation and attention to the trade-off between accuracy and inference speed, which matters for a model that has to run in a car. " + HPC + r" That experience would help me with training runs and pipeline work.",
  r"I have not worked on autonomous driving or with camera, lidar or radar data from a vehicle, and my C++ comes from my degrees rather than production code. I do not speak German.",
  END_EN + eu('Germany', 'Karlsruhe'),
 ],
},
{
 'folder': '11_MaxPlanckMPS_ScientificSoftwareEngineerSWI_Goettingen_DE',
 'co_slug': 'MaxPlanckMPS', 'role_slug': 'ScientificSoftwareEngineer', 'lang': 'en',
 'jd_id': '4487809441',
 'roleline': 'Scientific Software Engineer, Space Science Data',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['galileo', 'hpc_llm', 'gptneo', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Scientific Software Engineer position in SWI Science Operations at the Max Planck Institute for Solar System Research in " + GOE + r". Building on the Python tools of the SWI ground segment for JUICE, integrating models into science operations, and contributing to automated scheduling, anomaly detection and data assessment is very close to what I did at ESA, and I would like to continue in space science.",
  r"From February to July 2025 I worked at ESA's European Space Operations Centre on AI for operational spacecraft telemetry. " + THESIS + r" " + ESA_RAG + r" " + DATA + r" I work in Python on Linux with Docker, Git and CI/CD, and I also program in C.",
  r"I would bring experience with real mission data and with the people who operate it: at ESOC I worked with operations engineers, explained results through presentations and technical documentation, and learned how much care automated assessment of data needs before an operations team can trust it. " + HPC,
  r"My degrees are in computer science and artificial intelligence rather than physics or planetary science, and I have not worked with submillimetre instrument data, radiative transfer models or hardware simulators. I do not speak German.",
  END_EN + eu('Germany', GOE),
 ],
},
{
 'folder': '12_MaxPlanckMPS_SoftwareEngineerSWIGroundSegment_Goettingen_DE',
 'co_slug': 'MaxPlanckMPS', 'role_slug': 'SoftwareEngineerGroundSegment', 'lang': 'en',
 'jd_id': '4487806522',
 'roleline': 'Software Engineer, Data Pipelines',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['galileo', 'gptneo', 'retail', 'prod_ai'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Software Engineer position in the SWI ground segment at the Max Planck Institute for Solar System Research in " + GOE + r". Maintaining and automating the Python pipelines that process, calibrate, validate and archive SWI science data for JUICE is work I would enjoy, and it connects directly to my time at ESA.",
  DATA + r" I also shipped a multi-step AI workflow for internal automation through FastAPI and Docker. From February to July 2025 I worked at ESA's European Space Operations Centre on AI for operational spacecraft telemetry. " + THESIS + r" I work in Python on Linux with FastAPI, Flask, Docker, Git and CI/CD.",
  r"I would bring tested, documented pipeline code and the habit of validating every processing step before data moves on. At ESOC I worked with operations engineers and scientists, presented results and wrote technical documentation, which fits a role that sits between the science team and mission operations and joins reviews of the software work packages.",
  r"I have not done front-end development or used Streamlit, and I have not worked on instrument calibration or science data archiving. My degrees are in computer science and artificial intelligence rather than physics. I do not speak German.",
  END_EN + eu('Germany', GOE),
 ],
},
]
