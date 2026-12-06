# -*- coding: utf-8 -*-
# 24h sweep, 2026-10-11. Arm graduate recovered from shortlist drops.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '01_KULeuven_PhDAIMultimodalLiverPathology_Leuven_BE',
 'co_slug': 'KULeuven', 'role_slug': 'PhDAIMultimodalLiverPathology', 'lang': 'en',
 'jd_id': '4478064709',
 'roleline': 'PhD Researcher - AI for Multimodal Digital Liver Pathology',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['vlqa', 'anomaly', 'galileo', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position in AI and multimodal digital liver pathology in the Govaere Research Group at KU Leuven. Developing AI methods that combine pathology images with other data to understand chronic liver disease and liver cancer is research where careful machine learning can have real clinical value.",
  r"I built a vision-language pipeline with CLIP and BLIP-2 for natural-language querying over images, and trained and optimised a compact vision model for defect detection. For my MSc thesis at the European Space Agency I built a semi-supervised autoencoder for anomaly detection on five years of Galileo satellite telemetry, with very few labelled events, and evaluated models against confirmed events, raising precision from 94.3 to 98.1 percent. I work in Python every day and have used R.",
  r"I can bring experience with foundation models, learning from few labels and rigorous validation, which fits whole-slide analysis where annotations are scarce and results must hold up for clinicians.",
  r"I have not worked with pathology images, omics data or medical imaging, and I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen and would be glad to apply for an FWO fellowship if eligible. Thank you for your consideration.",
 ],
},
{
 'folder': '02_Euronext_AISpecialistFixedTerm_Dublin_IE',
 'co_slug': 'Euronext', 'role_slug': 'AISpecialistFixedTerm', 'lang': 'en',
 'jd_id': '4469270509',
 'roleline': 'AI Specialist - AI R\&D',
 'toyota': ['features', 'spotweld', 'gnn', 'cv'],
 'esa': ['rag', 'research', 'metrics', 'comm'],
 'projects': ['langgraph', 'hpc_llm', 'gptneo', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Specialist role in Euronext's new AI R\&D team in Dublin. Researching, prototyping and validating AI solutions for business processes across the Group, as part of a team being built from scratch, is the kind of applied R\&D I want to do.",
  r"At the European Space Agency I built RAG workflows over technical documents that cut reporting time by 70 percent, taking them from prototype to daily use by operations teams. I built a LangGraph agent with tool calling, retries and tracing, served with FastAPI and Docker, and evaluated systems against confirmed events, raising anomaly detection precision from 94.3 to 98.1 percent. On the Leonardo supercomputer I studied the reasoning behaviour of large language models.",
  r"I can deliver PoCs that are evaluated from the start, with clear success measures and reusable components, so the team can decide quickly which ideas deserve to become production solutions.",
  r"I have not applied Azure AI Services or Azure Machine Learning professionally, and I have not worked in financial markets.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Ireland without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '03_Arm_GraduateSoftwareEngineer_Munich_DE',
 'co_slug': 'Arm', 'role_slug': 'GraduateSoftwareEngineer', 'lang': 'en',
 'jd_id': '4477220621',
 'roleline': 'Graduate Software Engineer - Physical AI Solutions',
 'toyota': ['cv', 'features', 'spotweld', 'gnn'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['edge', 'hpc_llm', 'anomaly', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Graduate Software Engineer position in Arm's Physical AI Solutions team in Munich. Working across the software stack, from firmware to AI workloads on Arm-based systems, is a good way to learn how AI really runs on hardware.",
  r"I trained a compact vision model and optimised it for edge deployment with ONNX export and quantization, benchmarking latency, memory and accuracy across configurations. On the Leonardo supercomputer at Cineca I ran large experiments on distributed hardware, and at the European Space Agency I built anomaly detection on satellite telemetry. My Computer Science degree gave me a base in C programming and data structures.",
  r"I can contribute most on the AI workload side, profiling and optimising models on Arm targets, while learning the firmware and low-level parts of the stack with the team.",
  r"I have not developed embedded firmware, bare-metal code or Rust professionally, and I have not used JTAG or hardware debugging tools.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Germany without a permit. Thank you for your consideration.",
 ],
},
]
