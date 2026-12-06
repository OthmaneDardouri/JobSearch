# -*- coding: utf-8 -*-
# 24h sweep 2026-10-22, run 2 (afternoon).
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
CH_EU = r"As an Italian and therefore EU citizen I can work in Switzerland under the free movement agreement"
def eu(country, city):
    return r"As an Italian and therefore EU citizen I can work in %s without a permit, and I can relocate to %s. Thank you for your consideration." % (country, city)
ROLES = [
{
 'folder': '15_Fusionality_DataMLEngineerFusionData_Ecublens_CH',
 'co_slug': 'Fusionality', 'role_slug': 'DataMLEngineerFusionData', 'lang': 'en',
 'jd_id': '4480033795',
 'roleline': 'Data and Machine Learning Engineer',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'research', 'lead', 'comm'],
 'projects': ['galileo', 'anomaly', 'retail', 'transformer_music'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data / Machine Learning Engineer position at Fusionality in Écublens. Turning large, messy sensor data into clean, labelled, trustworthy datasets, and building ML-assisted event detection on top of them, is exactly the kind of work I have done on spacecraft telemetry.",
  r"My MSc thesis at the European Space Agency, supervised by Prof. Michele Lombardi, was a semi-supervised autoencoder for anomaly detection on five years of time series from 31 Galileo satellites, with per-satellite thresholds on heavily imbalanced data, reaching a mean F1 of 0.94; it flagged previously undocumented anomalies that ESTEC engineers later confirmed. At ESA I raised anomaly detection precision from 94.3 to 98.1 percent and cut false alarms by 22 percent. I built a Python pipeline for more than 250,000 records with validation checks, and monitoring and drift detection for a deployed model. I work in Python and PyTorch with SQL and Git.",
  r"I can build the pipelines, validation and labelling tools that let physicists and control engineers trust the data, and bring tested, versioned code from the start.",
  r"I have not worked with fusion data or with scientific formats such as HDF5, Zarr or time-series databases like InfluxDB, and I have not used JAX. I have no peer-reviewed publications yet. I do not speak French.",
  END_EN + CH_EU + r", and I can relocate to the Lausanne area. Thank you for your consideration.",
 ],
},
{
 'folder': '16_EquityMind_AIEngineer_Milan_IT',
 'co_slug': 'EquityMind', 'role_slug': 'AIEngineer', 'lang': 'en',
 'jd_id': '4480019985',
 'roleline': 'AI Engineer',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['rag', 'metrics', 'comm', 'lead'],
 'projects': ['langgraph', 'prod_ai', 'gptneo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Engineer position at EquityMind in Milan. Building with LLMs, RAG, tool calling and agents in an early-stage fintech where the engineering team works in both Italian and English is the way I want to start my career.",
  r"At the European Space Agency I built retrieval-augmented generation workflows and anomaly detection in live systems that cut reporting time by 70 percent and raised precision from 94.3 to 98.1 percent. I built an agentic assistant with LangGraph with tool use, retries, memory across turns, tracing and quality monitoring, and shipped a multi-step AI workflow with structured outputs for internal automation through FastAPI and Docker. On the Leonardo supercomputer at Cineca I studied LLM reasoning and tool-use setups and used quantization and model routing to cut inference cost.",
  r"I can build and evaluate agent features quickly, measure their quality, and keep the code tested and versioned.",
  r"I have not worked with financial or market data or on AWS in production.",
  END_EN + r"I am an Italian native speaker and I use English at C1 level. I am available for the hybrid arrangement in Milan. Thank you for your consideration.",
 ],
},
{
 'folder': '17_Aptiv_MachineLearningEngineer3DComputerVision_Wuppertal_DE',
 'co_slug': 'Aptiv', 'role_slug': 'MachineLearningEngineer3DVision', 'lang': 'en',
 'jd_id': '4482458045',
 'roleline': 'Machine Learning Engineer - Computer Vision',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['metrics', 'research', 'comm', 'rag'],
 'projects': ['vlqa', 'anomaly', 'edge', 'product_recog'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Machine Learning Engineer position in Aptiv's team in Wuppertal. Turning computer vision and 3D reconstruction research into real products, from prototype to production pipelines, is the applied work I want to do.",
  r"At Toyota Motor Europe I worked with 3D mesh data: I engineered rotation-invariant per-node geometric features using coordinate frames and geometric transforms, evaluated graph neural network architectures on mesh geometry, and built a computer vision pipeline for detecting corners and edges on car components. I built a vision-language system with CLIP and BLIP-2 that reached 89 percent top-1 cross-modal retrieval, an industrial visual anomaly detection pipeline reaching an AUROC above 97 percent, and a compact detection model optimised for real-time deployment with ONNX and quantization. I work in Python and PyTorch.",
  r"I can contribute to training and evaluating vision models and to 3D data processing early, and I bring the evaluation discipline needed to move prototypes into pipelines.",
  r"I have not worked on human pose estimation, Gaussian splatting or point-cloud registration, and my C++ comes from university. I do not speak German.",
  END_EN + eu('Germany', 'Wuppertal'),
 ],
},
{
 'folder': '18_LeidenUniversity_PhDComplexNetworks_Leiden_NL',
 'co_slug': 'LeidenComplexNetworks', 'role_slug': 'PhDComplexNetworks', 'lang': 'en',
 'jd_id': '4482173810',
 'roleline': 'PhD Candidate - Complex Networks',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'lead'],
 'projects': ['galileo', 'transformer_music', 'hpc_llm', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position in Complex Networks at the Mathematical Institute and LIACS of Leiden University, co-supervised by Dr. Moritz Otto and Dr. Akrati Saxena. Research at the intersection of mathematics and computer science, on how structure, clustering and connectivity shape network behaviour, with data-driven methods, is the direction I want for my doctorate.",
  r"At Toyota Motor Europe I evaluated graph neural network architectures for predicting structural values on mesh graphs and engineered rotation-invariant per-node features. My Bachelor's project, supervised by Prof. Michele Boreale, was on Neural ODEs, and my MSc thesis at the European Space Agency, supervised by Prof. Michele Lombardi, built a semi-supervised autoencoder on telemetry from 31 Galileo satellites, reaching a mean per-satellite F1 of 0.94. I trained a Transformer with ablation studies, and I work in Python. My degrees gave me a strong foundation in the mathematics and statistics behind machine learning, and I graduated with 110/110 and honours at both levels.",
  r"I would bring strong mathematical and programming foundations and an experimental habit of testing ideas against data, which the project calls for.",
  r"I have not studied network science, random graph models or probability theory in depth, and I have no peer-reviewed publications yet. I do not speak Dutch.",
  END_EN + REFS_EN + r" As an Italian and therefore EU citizen I can work in the Netherlands without a permit, and I can start by April 2027. Thank you for your consideration.",
 ],
},
]
