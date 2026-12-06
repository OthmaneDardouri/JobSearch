# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-07 (fifth pass). EnginSoft and TechWolf recovered from shortlist drops.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '12_EnginSoft_JuniorHPCEngineer_Turin_IT',
 'co_slug': 'EnginSoft', 'role_slug': 'JuniorHPCEngineer', 'lang': 'it',
 'jd_id': '4476796330',
 'roleline': 'Junior HPC Engineer',
 'toyota': ['spotweld', 'features', 'gnn', 'cv'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['hpc_llm', 'edge', 'langgraph', 'galileo'],
 'salutation': IT_HI, 'signoff': IT_BYE,
 'letter': [
  r"Mi candido per la posizione di Junior HPC Engineer nel team infrastrutturale HPC di EnginSoft a Torino. Gestire e ottimizzare ambienti di calcolo per simulazione e AI/ML, lavorando a contatto con i team di ingegneria, unisce la mia esperienza su HPC con quella sulla simulazione industriale.",
  r"Sul supercomputer Leonardo al Cineca ho eseguito esperimenti con LLM su GPU distribuite, usando job scheduler, ambienti Linux via SSH, quantizzazione e model routing per ridurre i costi di inferenza. In Toyota Motor Europe ho lavorato sulla preparazione di simulazioni strutturali CAD/FEA, e uso ogni giorno Python, Bash, Docker e Git.",
  r"Conoscendo il punto di vista di chi lancia i job, posso aiutare a ottimizzare i workload AI e di simulazione dei vostri clienti e ad automatizzare monitoraggio e procedure operative, cosi che i cluster vengano usati meglio e con meno interventi manuali.",
  r"Non ho amministrato professionalmente cluster HPC, scheduler come Slurm o PBS lato sistema, ne ambienti Kubernetes.",
  r"Ho conseguito a luglio 2026 la Laurea Magistrale in Artificial Intelligence all'Universita di Bologna con 110/110 e lode. Sono cittadino italiano e disponibile per Torino. Grazie per la considerazione.",
 ],
},
{
 'folder': '13_TechWolf_JuniorSoftwareEngineer_Ghent_BE',
 'co_slug': 'TechWolf', 'role_slug': 'JuniorSoftwareEngineer', 'lang': 'en',
 'jd_id': '4476769871',
 'roleline': 'Junior Software Engineer',
 'toyota': ['spotweld', 'features', 'gnn', 'cv'],
 'esa': ['rag', 'metrics', 'research', 'comm'],
 'projects': ['gptneo', 'langgraph', 'hpc_llm', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Software Engineer position at TechWolf in Ghent. Building AI that maps people's skills to projects and career moves, with room to explore NLP, data science and backend work, is a strong place to start my career.",
  r"I fine-tuned GPT-Neo on over 250,000 scientific records and served it with FastAPI and Docker, which involved the kind of text extraction and classification that skills intelligence relies on. At the European Space Agency I built RAG workflows over technical documents that cut reporting time by 70 percent, and I built a LangGraph agent with tracing and quality monitoring. I work with AI coding tools every day.",
  r"I can contribute from the start on the NLP side, building and evaluating models that extract and match skills from text, and help measure their quality on real customer data so improvements are visible.",
  r"I graduated in July 2026 rather than June, and I am not yet based in Belgium, though I lived and worked in Brussels at Toyota Motor Europe and would relocate to Ghent. I do not speak Dutch.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Belgium without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '14_Syntrace_DataAnalyst_Munich_DE',
 'co_slug': 'Syntrace', 'role_slug': 'DataAnalyst', 'lang': 'en',
 'jd_id': '4474438721',
 'roleline': 'Data Analyst',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'rag', 'comm', 'research'],
 'projects': ['anomaly', 'langgraph', 'galileo', 'gptneo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the founding Data Analyst role at Syntrace in Munich. Measuring how customers use the product and how good the AI's output really is, then turning that into decisions, is exactly the kind of analysis I like.",
  r"At the European Space Agency I evaluated AI systems against ground truth, raising anomaly detection precision from 94.3 to 98.1 percent, and built RAG workflows whose quality I had to measure before the operations team trusted them. My MSc thesis modelled five years of telemetry from 31 Galileo satellites. I use SQL and Python daily.",
  r"I can set up the measurement of answer quality from the start, with source-backed checks for each synthesis, alongside product usage metrics, so product and leadership know where the AI is reliable and where it is not.",
  r"I have not worked with institutional investors or in finance.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Munich without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '15_UniBwMunich_PhDSatelliteCommunicationsML_Munich_DE',
 'co_slug': 'UniBwSatcom', 'role_slug': 'PhDSatelliteCommunicationsML', 'lang': 'en',
 'jd_id': '4474471469',
 'roleline': 'PhD Researcher - Signal Processing and ML for Satellite Communications',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'edge', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD researcher position at the Munich Center for Space Communications, in the SeRANIS small satellite mission. Applying machine learning to satellite and non-terrestrial network links is a natural continuation of my work on space systems.",
  r"For my MSc thesis at the European Space Agency I built a semi-supervised autoencoder to detect anomalies in five years of atomic clock telemetry from 31 Galileo satellites, and at ESA I evaluated models against confirmed events, raising precision from 94.3 to 98.1 percent. I have optimised models for constrained hardware and run large experiment pipelines on the Leonardo supercomputer.",
  r"I can bring hands-on experience with real satellite data and with the evaluation needed before a method is trusted in operations, which helps move the mission's AI methods from simulation to the ground station and the satellite.",
  r"I have not worked on communications signal processing, beamforming or 6G networks, my MATLAB is weaker than my Python, and I have no publications.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen. Thank you for your consideration.",
 ],
},
]
