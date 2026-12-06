# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-08 (fifth pass). SISSA and Eni recovered from title-screen drops.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '28_SISSA_ResearchFellowshipDiffusionPosteriorSampling_Trieste_IT',
 'co_slug': 'SISSA', 'role_slug': 'ResearchFellowshipDiffusionPosteriorSampling', 'lang': 'en',
 'jd_id': '4475993291',
 'roleline': 'Research Fellow - Diffusion Posterior Sampling',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['galileo', 'anomaly', 'hpc_llm', 'gptneo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the research and training fellowship on Diffusion posterior sampling for cosmological field-level inference at SISSA, under Prof. Trotta and Prof. Viel. Using generative models to infer physical parameters from data, with proper treatment of uncertainty, is the research direction I want to take after my Master's.",
  r"For my MSc thesis at the European Space Agency I built a semi-supervised autoencoder on five years of telemetry from 31 Galileo satellites, and evaluated models against confirmed events, raising precision from 94.3 to 98.1 percent. On the Leonardo supercomputer at Cineca I ran large-scale experiments with language models, and my Bachelor's project with Prof. Boreale was on Neural ODEs, which gave me a base in continuous-time models close to the formulation of diffusion.",
  r"I can bring solid deep learning engineering on HPC and careful validation of models on real scientific data, which helps turn diffusion samplers into inference tools whose outputs the group can trust and compare against standard methods.",
  r"I have not applied diffusion models or Bayesian field-level inference professionally, I have no background in cosmology, and I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours, and my English is at C1 level. " + REFS_EN + r" I am an Italian citizen. Thank you for your consideration.",
 ],
},
{
 'folder': '29_Eni_JuniorRiskManagementPortfolioOptimizationGas_SanDonatoMilanese_IT',
 'co_slug': 'Eni', 'role_slug': 'JuniorRiskManagementPortfolioOptimizationGas', 'lang': 'it',
 'jd_id': '4475956509',
 'roleline': 'Junior Risk Management \& Portfolio Optimization Gas',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'research', 'comm', 'rag'],
 'projects': ['galileo', 'anomaly', 'hpc_llm', 'gptneo'],
 'salutation': IT_HI, 'signoff': IT_BYE,
 'letter': [
  r"Mi candido per la posizione di Junior Risk Management \& Portfolio Optimization Gas nel Front Office di Global Portfolio \& Trading di Eni. Supportare l'ottimizzazione del portafoglio gas europeo con analisi quantitative, forecast e strumenti software e un lavoro in cui posso usare direttamente le mie competenze su dati e modelli.",
  r"Per la tesi magistrale all'Agenzia Spaziale Europea ho modellato cinque anni di serie temporali di telemetria di 31 satelliti Galileo. All'ESA ho validato modelli rispetto a eventi confermati, portando la precisione dal 94,3 al 98,1 percento, e ho presentato i risultati a team operativi non specialisti. Programmo ogni giorno in Python e uso anche R e SQL.",
  r"Posso contribuire da subito allo sviluppo e alla manutenzione delle librerie e degli strumenti di analisi del team, e a modelli di forecast e di analisi di volatilita e correlazioni, rendendo le analisi ad hoc piu rapide e ripetibili.",
  r"Non ho lavorato professionalmente nei mercati del gas o dell'energia, ne in pricing e gestione del rischio finanziario.",
  r"Ho conseguito a luglio 2026 la Laurea Magistrale in Artificial Intelligence all'Universita di Bologna con 110/110 e lode. Sono cittadino italiano e disponibile per San Donato Milanese e per la mobilita richiesta. Grazie per la considerazione.",
 ],
},
{
 'folder': '30_Almedia_JuniorSoftwareEngineerData_Berlin_DE',
 'co_slug': 'AlmediaSWE', 'role_slug': 'JuniorSoftwareEngineerData', 'lang': 'en',
 'jd_id': '4477425805',
 'roleline': 'Junior Software Engineer, Data',
 'toyota': ['features', 'spotweld', 'gnn', 'cv'],
 'esa': ['rag', 'metrics', 'research', 'comm'],
 'projects': ['gptneo', 'langgraph', 'galileo', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Software Engineer, Data position at Almedia in Berlin. Building pipelines and Python services that run live and feed what millions of users see, in a small team that gives ownership early, is how I want to start.",
  r"For my MSc thesis at the European Space Agency I built the data pipeline and models over five years of telemetry from 31 Galileo satellites. I fine-tuned GPT-Neo on over 250,000 scientific records and served it through FastAPI and Docker, and I built a LangGraph agent with tracing. I write Python and SQL daily and use AI coding tools, always checking their output.",
  r"I can take ownership of a pipeline or service end to end, including the tests, monitoring and data quality checks that catch problems before a stakeholder does, so the warehouse stays reliable as volume grows.",
  r"I have not run production databases under heavy load, and I have not applied Kafka, dbt or Terraform professionally.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work on-site in Berlin without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '31_Chipiron_AIEngineerMRI_Paris_FR',
 'co_slug': 'Chipiron', 'role_slug': 'AIEngineerMRI', 'lang': 'en',
 'jd_id': '4475996365',
 'roleline': 'AI Engineer - Medical Imaging',
 'toyota': ['cv', 'features', 'spotweld', 'gnn'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['edge', 'vlqa', 'anomaly', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying to Chipiron's always-open AI Engineer role. Using AI to make low-field MRI images good enough for clinical use is a hard, concrete problem, and the kind of work where rigorous evaluation decides everything.",
  r"At Toyota Motor Europe I built a computer vision pipeline on car component geometry, and I trained a compact vision model for defect detection and optimised it with ONNX and quantization. For my MSc thesis at the European Space Agency I built a semi-supervised autoencoder for anomaly detection on satellite telemetry with very few labelled events, and evaluated models against confirmed events, raising precision from 94.3 to 98.1 percent.",
  r"I can help define evaluation metrics and validation on synthetic, phantom and patient data, so improvements in image quality are measured before a model enters your imaging pipeline.",
  r"I have not worked with MRI, medical imaging or diffusion models professionally, and my French is not fluent.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in France without a permit. Thank you for your consideration.",
 ],
},
]
