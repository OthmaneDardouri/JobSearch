# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-08 (second pass).
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '10_Schibsted_JuniorMLEngineerAgenticSystems_Stockholm_SE',
 'co_slug': 'Schibsted', 'role_slug': 'JuniorMLEngineerAgenticSystems', 'lang': 'en',
 'jd_id': '4475791597',
 'roleline': 'Junior ML Engineer - Agentic Systems',
 'toyota': ['spotweld', 'features', 'gnn', 'cv'],
 'esa': ['rag', 'metrics', 'research', 'comm'],
 'projects': ['langgraph', 'hpc_llm', 'gptneo', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior ML Engineer (Agentic Systems) role in Schibsted's AI Foundations team in Stockholm. Turning many teams' agent prototypes into a shared, observable and affordable path to production is the engineering problem I most want to work on.",
  r"I built a LangGraph agent with tool calling, retries, fallbacks and tracing, served with FastAPI and Docker. At the European Space Agency I built RAG workflows used by operations teams that cut reporting time by 70 percent, and evaluated systems against confirmed events, raising anomaly detection precision from 94.3 to 98.1 percent. On the Leonardo supercomputer at Cineca I used model routing and quantization to balance quality against cost.",
  r"I can help from the start with evals for agent behaviour and tool use, and with tracing and per-run cost reporting, so teams see where an agent fails and what it costs before it reaches readers and journalists.",
  r"I have not applied AWS AgentCore, MCP gateways or prompt injection testing professionally, and I do not speak Swedish.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Sweden without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '11_AalborgUniversity_PhDDataDrivenAUV_Aalborg_DK',
 'co_slug': 'AalborgAUV', 'role_slug': 'PhDDataDrivenAUV', 'lang': 'en',
 'jd_id': '4475914326',
 'roleline': 'PhD Researcher - Data-Driven Methods for Autonomous Underwater Vehicles',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['galileo', 'anomaly', 'edge', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD stipend in Data-Driven Mathematical Methods for Autonomous Underwater Vehicles in the Blue Mathematics activities at Aalborg University. Building interpretable probabilistic models of how a vehicle's behaviour changes across operating regimes is close to the work I did on spacecraft telemetry.",
  r"For my MSc thesis at the European Space Agency I built a semi-supervised autoencoder to detect anomalies in five years of atomic clock telemetry from 31 Galileo satellites. I evaluated models against confirmed events, raising precision from 94.3 to 98.1 percent, and worked directly with operations engineers to make results usable. My Bachelor's project with Prof. Boreale studied Neural ODEs, which gave me a base in dynamical systems.",
  r"I can bring practice with long, noisy sensor time series from real platforms and with the validation engineers need before trusting a model, which helps connect the statistical methods to actual AUV and ROV operations.",
  r"I have not applied stochastic process models or formal uncertainty quantification professionally, I have not worked with underwater robotics, and I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen, available from January 2027, and happy to teach and to complete a stay abroad. Thank you for your consideration.",
 ],
},
{
 'folder': '12_Deloitte_JuniorTechnologyTransformationAnalyst_Bari_IT',
 'co_slug': 'DeloitteBari', 'role_slug': 'JuniorTechnologyTransformationAnalyst', 'lang': 'it',
 'jd_id': '4475778993',
 'roleline': 'Junior Technology \& Transformation Analyst',
 'toyota': ['features', 'spotweld', 'gnn', 'cv'],
 'esa': ['rag', 'comm', 'metrics', 'research'],
 'projects': ['langgraph', 'anomaly', 'galileo', 'gptneo'],
 'salutation': IT_HI, 'signoff': IT_BYE,
 'letter': [
  r"Mi candido per la posizione Junior nel team Technology \& Transformation di Deloitte NextHub a Bari. Analizzare dati e sistemi informativi dei clienti per costruire soluzioni di trasformazione digitale, lavorando in team con colleghi senior, e il modo in cui voglio iniziare la mia carriera.",
  r"All'Agenzia Spaziale Europea ho automatizzato la reportistica con workflow RAG, riducendo del 70 percento i tempi, e ho presentato i risultati a team operativi non specialisti. Ho portato la precisione di un sistema di anomaly detection dal 94,3 al 98,1 percento e in Toyota Motor Europe ho lavorato su dati e simulazioni industriali. Uso ogni giorno Python e SQL.",
  r"Posso contribuire da subito all'analisi dei dati a supporto delle soluzioni per i clienti e alla prototipazione di automazioni e strumenti AI, misurando i risultati in modo che il valore del progetto sia chiaro al cliente.",
  r"Non ho lavorato professionalmente in consulenza ne con sistemi gestionali enterprise come SAP.",
  r"Ho conseguito a luglio 2026 la Laurea Magistrale in Artificial Intelligence all'Universita di Bologna con 110/110 e lode. Sono cittadino italiano e disponibile per Bari in modalita ibrida. Grazie per la considerazione.",
 ],
},
{
 'folder': '13_MantisRobotics_AIEngineerPerception_Leuven_BE',
 'co_slug': 'MantisRobotics', 'role_slug': 'AIEngineerPerception', 'lang': 'en',
 'jd_id': '4477145422',
 'roleline': 'AI Engineer - Perception',
 'toyota': ['cv', 'features', 'spotweld', 'gnn'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['edge', 'vlqa', 'anomaly', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Engineer role at Mantis Robotics in Leuven. Building perception that lets robots work safely next to people, and getting it to run in real time on edge hardware, is the kind of applied research I want to do.",
  r"At Toyota Motor Europe I built a computer vision pipeline for geometric feature detection on car components, and I have optimised models for constrained hardware. At the European Space Agency I evaluated models against confirmed events on real sensor data, raising anomaly detection precision from 94.3 to 98.1 percent. I work in Python with PyTorch and TensorFlow.",
  r"I can help set up rigorous evaluation of perception performance on real factory data, so each model change is measured against safety-relevant cases before it is folded into the safety architecture.",
  r"I have not applied human pose estimation, sensor fusion or Kalman and particle filters professionally, my systems ran in research and operations settings rather than shipped robots, and I have no publications.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen, and I lived and worked in Brussels at Toyota Motor Europe. Thank you for your consideration.",
 ],
},
]
