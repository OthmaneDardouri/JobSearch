# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-06 (second pass). 5-paragraph letters.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '11_Almedia_DataScientist_Berlin_DE',
 'co_slug': 'Almedia', 'role_slug': 'DataScientist', 'lang': 'en',
 'jd_id': '4476179656',
 'roleline': 'Data Scientist',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'research', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'gptneo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Scientist position at Almedia in Berlin. Taking research rigour into models that run live for millions of users, and owning a vague problem from the first idea to production, is the move from research to impact I want to make.",
  r"My MSc thesis at the European Space Agency, five years of telemetry from 31 Galileo satellites modelled with a semi-supervised autoencoder, is my proof of depth. At ESA I also took anomaly detection into live use, validating it against confirmed events and raising precision from 94.3 to 98.1 percent. I work in Python and SQL daily and use AI tools while checking what they produce.",
  r"I can take on user value and engagement models end to end, with evaluation set up so the team knows whether a change actually moved the metric. That gives you models that ship quickly but are measured honestly.",
  r"I have not applied causal inference or A/B testing at scale professionally, and I have not worked in marketing or ad-tech.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work on site in Berlin without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '12_UniversiteGustaveEiffel_PhDSharedMobilityOptimization_Paris_FR',
 'co_slug': 'GustaveEiffel', 'role_slug': 'PhDSharedMobility', 'lang': 'en',
 'jd_id': '4476178617',
 'roleline': 'PhD Candidate - Shared Mobility, Optimization and AI',
 'toyota': ['gnn', 'features', 'spotweld', 'cv'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['hpc_llm', 'galileo', 'anomaly', 'transformer_music'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position in the FlexiShare project at GRETTIA, Universite Gustave Eiffel. Designing fair and efficient shared mobility with optimization, simulation and learning brings together the methods I trained in during my Master's in Artificial Intelligence.",
  r"My MSc at the University of Bologna covered optimization and machine learning, and my thesis supervisor, Prof. Michele Lombardi, works on combining optimization with learning. For my thesis at the European Space Agency I modelled five years of time-series data from 31 Galileo satellites, and on the Leonardo supercomputer at Cineca I ran large experiment pipelines. At Toyota Motor Europe I evaluated graph neural networks on structured data.",
  r"I can bring solid programming and experiment-design skills to the project from the start, building simulation and evaluation pipelines that make pricing and incentive policies comparable and reproducible. That frees more of the three years for the modelling questions themselves.",
  r"I have not worked with transportation models, MATSim or transport economics, and I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen and can start in January 2027. Thank you for your consideration.",
 ],
},
{
 'folder': '13_Deloitte_GenAIPromptEngineer_Milan_IT',
 'co_slug': 'DeloitteGenAI', 'role_slug': 'GenAIPromptEngineer', 'lang': 'it',
 'jd_id': '4476184057',
 'roleline': 'GenAI & Prompt Engineer',
 'toyota': ['spotweld', 'gnn', 'features', 'cv'],
 'esa': ['rag', 'metrics', 'comm', 'research'],
 'projects': ['langgraph', 'hpc_llm', 'gptneo', 'anomaly'],
 'salutation': IT_HI, 'signoff': IT_BYE,
 'letter': [
  r"Mi candido per la posizione di GenAI \& Prompt Engineer nel Generative AI Center of Excellence di Deloitte, con preferenza per la sede di Milano (disponibile anche per Roma o Napoli). Progettare prompt e soluzioni di IA generativa testati con rigore, e aiutare le persone ad adottarli, e il lavoro che faccio gia.",
  r"Alla European Space Agency ho progettato e valutato workflow RAG su documenti tecnici e dati operativi, usati ogni giorno dai team e con una riduzione del 70 percento dei tempi di reportistica. Ho sviluppato un agente LangGraph con tracing e monitoraggio della qualita, ho fatto fine-tuning di GPT-Neo e, su HPC Leonardo al Cineca, ho progettato e valutato configurazioni di reasoning con LLM e tool use.",
  r"Per il Center of Excellence posso costruire la libreria di prompt con test e set di valutazione per ciascun caso d'uso, in modo che ogni prompt sia misurato prima di essere riusato, e preparare materiale di formazione chiaro per i colleghi.",
  r"Ho circa un anno di esperienza professionale e non ho lavorato in consulenza; la mia conoscenza dell'AI Act e da approfondire in ambito professionale.",
  r"Ho conseguito a luglio 2026 la Laurea Magistrale in Artificial Intelligence all'Universita di Bologna con 110/110 e lode. Sono cittadino italiano. Grazie per la considerazione.",
 ],
},
]
