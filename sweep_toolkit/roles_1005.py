# -*- coding: utf-8 -*-
# 24h sweep, 2026-10-05. 5-paragraph letters: fit, evidence, value, gaps, close.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '01_UKEHamburg_PhDComputationalNeuroscienceNeuroAI_Hamburg_DE',
 'co_slug': 'UKEHamburg', 'role_slug': 'PhDComputationalNeuroscienceNeuroAI', 'lang': 'en',
 'jd_id': '4473616098',
 'roleline': 'PhD Candidate - Computational Neuroscience and NeuroAI',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'transformer_music', 'edge', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position in Computational Neuroscience and NeuroAI with Prof. Claus Hilgetag and Dr. Fatemeh Hadaeghi. The question of which features of biological wiring actually matter for computation, tested in recurrent networks and reservoir models with low-precision weights, connects the two things I find most interesting: network structure and efficient models.",
  r"My Bachelor's project at the University of Florence was on Neural ODEs, continuous-time models of dynamics. For my MSc thesis at the European Space Agency I modelled five years of time-series telemetry from 31 Galileo satellites. At Toyota Motor Europe I evaluated graph neural network architectures on mesh structures, and I have optimised models with quantization for constrained hardware and run large experiment pipelines on the Leonardo supercomputer at Cineca.",
  r"I can bring a solid engineering side to the project: building clean, reproducible pipelines for training and comparing many network architectures, including low-precision variants, and running them at scale. That lets the group test more connectivity hypotheses and trust the comparisons between them.",
  r"I have not applied reservoir computing or state space models in research yet, my neuroscience background is limited, and I have no publications.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen. Thank you for your consideration.",
 ],
},
{
 'folder': '02_Experis_SoftwareEngineerRD_Treviso_IT',
 'co_slug': 'ExperisTreviso', 'role_slug': 'SoftwareEngineerRD', 'lang': 'it',
 'jd_id': '4473620446',
 'roleline': 'Software Engineer - Ricerca e Sviluppo',
 'toyota': ['spotweld', 'gnn', 'features', 'cv'],
 'esa': ['rag', 'metrics', 'research', 'comm'],
 'projects': ['langgraph', 'anomaly', 'edge', 'gptneo'],
 'salutation': IT_HI, 'signoff': IT_BYE,
 'letter': [
  r"Mi candido per la posizione di Software Engineer nel reparto Ricerca \& Sviluppo dell'azienda di prodotto vostra cliente a Treviso. Lavorare su piattaforme proprie, con attenzione alla qualita del codice e con spazio per IoT, Intelligenza Artificiale e Machine Learning, e il contesto in cui voglio crescere.",
  r"Alla European Space Agency ho sviluppato sistemi di anomaly detection e workflow RAG su dati operativi, portando la precision dal 94,3 al 98,1 percento, e li ho portati in uso con i team operativi. Ho sviluppato un agente LangGraph esposto come API con FastAPI e Docker, e un modello di visione ottimizzato per dispositivi edge. Ho una Laurea Triennale in Informatica all'Universita di Firenze, dove ho programmato anche in Java, e uso Git ogni giorno.",
  r"Per il team R\&D posso portare da subito competenze concrete sulla parte di AI e Machine Learning delle vostre piattaforme, dal prototipo al servizio integrato, e sulla gestione di dati provenienti da dispositivi e sensori. Questo permette al team di sperimentare funzionalita intelligenti senza dover partire da zero.",
  r"Non ho applicato professionalmente Java con Spring o Spring Boot: il mio linguaggio principale e Python. Sono disponibile a seguire il percorso formativo previsto.",
  r"Ho conseguito a luglio 2026 la Laurea Magistrale in Artificial Intelligence all'Universita di Bologna con 110/110 e lode. Sono cittadino italiano e disponibile per Treviso. Grazie per la considerazione.",
 ],
},
]
