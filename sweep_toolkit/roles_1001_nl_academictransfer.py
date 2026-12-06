# -*- coding: utf-8 -*-
# Netherlands non-LinkedIn search, 2026-10-01: AcademicTransfer API, published
# 2026-09-24 onward. jd_body carried inline (not in jds.json).
ROLES = [
{
 'folder': 'AcademicTransfer/01_UvA_JuniorResearcherAIYouthInterventions_Amsterdam_NL',
 'co_slug': 'UvAYouthAI', 'role_slug': 'JuniorResearcherAIYouthInterventions', 'lang': 'en',
 'jd_title': 'Junior Researcher AI for Youth Interventions Research',
 'jd_body': (
  "Design and implement a GenAI-assisted pipeline to extract study and case characteristics from published "
  "PDF articles using large language models. Develop and refine prompting strategies to reconstruct symptom "
  "trajectories from graphs embedded in scientific publications. Benchmark automated GenAI outputs against a "
  "high-quality manually coded reference dataset to assess accuracy and identify error patterns. Build an "
  "interactive Shiny application to inspect and validate extracted data alongside original figures. Master-level "
  "degree, affinity for data science and research methodology, experience with R or Python, comfortable working "
  "with large language models, critical about AI output."
 ),
 'roleline': 'Junior Researcher - AI for Youth Interventions Research',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['rag', 'metrics', 'research', 'comm'],
 'projects': ['vlqa', 'hpc_llm', 'langgraph', 'gptneo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Researcher position on AI for Youth Interventions Research at the University of Amsterdam. Building a GenAI pipeline that extracts study characteristics from PDFs, and then checking it honestly against a manually coded reference set, is the kind of work I find most useful: the value is in knowing where the model is wrong.",
  r"At the European Space Agency I built retrieval-augmented pipelines over technical documents and evaluated them against ground truth, raising detection precision from 94.3 to 98.1 percent. I also built a vision-language system with CLIP and BLIP-2 that answers natural-language questions about images, which is directly relevant to reconstructing symptom trajectories from figures. I work in Python every day and treat model output as something to verify, not trust.",
  r"I have not built a Shiny application, and my R is weaker than my Python. I also have no background in clinical psychology or youth care, so I would rely on the team for the clinical judgement behind the coding scheme.",
  r"I hold an MSc in Artificial Intelligence from the University of Bologna, 110/110 with honours. I am an Italian and therefore EU citizen, can work in the Netherlands without sponsorship, and am available for the ten-month project. Thank you for your consideration.",
 ],
},
{
 'folder': 'AcademicTransfer/02_OpenUniversiteit_PhDAdaptiveDifferentialPrivacyEnergyData_Heerlen_NL',
 'co_slug': 'OpenUniversiteitDP', 'role_slug': 'PhDAdaptiveDifferentialPrivacyEnergyData', 'lang': 'en',
 'jd_title': 'PhD position on Adaptive Privacy and Differential Privacy for Energy Data',
 'jd_body': (
  "Develop methods for adaptive privacy protection of energy data, combining differential privacy, empirical "
  "privacy attacks and privacy-utility optimisation. Investigate how temporal patterns, spatial information and "
  "rare events contribute to re-identification and inference risk. Contribute to an open-source privacy layer. "
  "MSc in Computer Science, Cybersecurity, Artificial Intelligence, Data Science or Applied Mathematics. Strong "
  "background in privacy-enhancing technologies, artificial intelligence or statistical modelling; strong Python; "
  "familiarity with deep generative models (VAEs, GANs, diffusion models) and probabilistic modelling preferred."
 ),
 'roleline': 'PhD Candidate - Adaptive Privacy and Differential Privacy for Energy Data',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'gptneo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on Adaptive Privacy and Differential Privacy for Energy Data. Why this project: most of my work has been on time-series telemetry, where the same features that make a signal useful, such as rare events and distinctive temporal patterns, are what make it identifying. Studying that trade-off formally, with differential privacy and real attacks, is the question I want to spend four years on. I have not yet worked with differential privacy or formal privacy guarantees, so that is the part I would be learning from scratch.",
  r"A project with complex data and my own contribution: at the European Space Agency I built anomaly detection on operational spacecraft telemetry. I designed the feature pipeline, trained and compared the models, and set the thresholds, raising precision from 94.3 to 98.1 percent while cutting false alarms by 22 percent. Separately, I built a Python pipeline over 250,000 scientific metadata records to fine-tune GPT-Neo, handling the cleaning, the evaluation set and the deployment myself.",
  r"My MSc thesis, for a reader outside the field: Galileo satellites carry atomic clocks, and if one starts to drift, positioning on the ground becomes wrong. I trained a neural network on five years of clock data from 31 satellites to learn what normal behaviour looks like, so that anything unusual stands out. It reached an F1 score of 0.94, and it flagged several events nobody had recorded, which ESA engineers later confirmed were real problems.",
  r"I hold an MSc in Artificial Intelligence from the University of Bologna, 110/110 with honours. I am an Italian and therefore EU citizen, can work in the Netherlands without sponsorship, and can start on 1 January 2027. Thank you for your consideration.",
 ],
},
{
 'folder': 'AcademicTransfer/03_UniversityOfGroningen_PhDDataScienceDigitalBiomarkers_Groningen_NL',
 'co_slug': 'RUGDataScience', 'role_slug': 'PhDDataScienceDigitalBiomarkers', 'lang': 'en',
 'jd_title': 'PhD position Data Science',
 'jd_body': (
  "Use data science to understand how digital measures capture clinically meaningful aspects of reward, "
  "motivation and impulsivity. Develop and apply digital proxies and combine them with neurobiological markers to "
  "advance precision medicine across mental and metabolic health. Completed Master's in data science, artificial "
  "intelligence, computer science or related. Experience with statistical analysis and data science, programming "
  "in R and/or Python, interest in digital phenotyping, digital biomarkers and behavioural data."
 ),
 'roleline': 'PhD Candidate - Data Science (Digital Proxies and Biomarkers)',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['galileo', 'anomaly', 'gptneo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position in Data Science on digital proxies and biomarkers at the University of Groningen. Turning noisy behavioural signals into measures that mean something clinically is a modelling problem I find genuinely interesting, and it is close to what I have been doing with sensor data.",
  r"For my MSc thesis at ESA I built a semi-supervised model on five years of telemetry from 31 Galileo satellites, reaching a mean per-satellite F1 of 0.94 on heavily imbalanced data and flagging anomalies that engineers later confirmed. Most of that work was careful feature engineering, threshold selection and per-unit evaluation, which carries over well to longitudinal digital measures. I work in Python daily and have a solid grounding in statistics from my Master's.",
  r"I have not worked with clinical, biomedical or behavioural data before, and I have no background in neuroscience or psychology, so the domain side of reward and impulsivity would be new to me.",
  r"I hold an MSc in Artificial Intelligence from the University of Bologna, 110/110 with honours. I am an Italian and therefore EU citizen and can work in the Netherlands without sponsorship. Thank you for your consideration.",
 ],
},
{
 'folder': 'AcademicTransfer/04_UniversiteitTwente_PhDBiocueingStressWearables_Enschede_NL',
 'co_slug': 'UTwenteBiocueing', 'role_slug': 'PhDBiocueingStressWearables', 'lang': 'en',
 'jd_title': 'Biocueing in daily life - physiological triggers for stress assessment and intervention',
 'jd_body': (
  "Turn the Stress in Action toolkit from passive measurement of the physiological stress response into a system "
  "that can act on it, using consumer wearables that record heart rate and movement. Develop a practical "
  "triggering pipeline for just-in-time adaptive interventions. MSc in computer or data science, health sciences, "
  "biomedical technology or related. Programming in Python or R for physiological signal analysis, affinity with "
  "multilevel modelling or machine learning on intensive longitudinal data, interest in wearable technology."
 ),
 'roleline': 'PhD Candidate - Biocueing in Daily Life (Stress, Wearables, Signal Analysis)',
 'toyota': ['features', 'cv', 'gnn', 'spotweld'],
 'esa': ['metrics', 'research', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'edge', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on biocueing in daily life within the Stress in Action project at the University of Twente. Deciding from a continuous heart-rate stream when something meaningful has happened, and when to act on it, is the same core problem I have worked on with spacecraft telemetry, applied to something closer to people.",
  r"For my MSc thesis at ESA I built a semi-supervised model that learns normal behaviour from five years of continuous clock telemetry across 31 satellites and flags deviations, reaching a mean per-satellite F1 of 0.94. The hard parts were the ones this project names: separating real events from noise, choosing thresholds on imbalanced data, and keeping false alarms low, which I cut by 22 percent in production. I also optimised a vision model for edge deployment, which is relevant to running a trigger on a wearable or phone.",
  r"I have not worked with physiological signals, wearables or app-based data collection before, and I have no experience with user research or co-design, so those would be new skills for me.",
  r"I hold an MSc in Artificial Intelligence from the University of Bologna, 110/110 with honours. I am an Italian and therefore EU citizen and can work in the Netherlands without sponsorship. Thank you for your consideration.",
 ],
},
{
 'folder': 'AcademicTransfer/05_AMOLF_PhDPhysicalLearningDynamicalSystems_Amsterdam_NL',
 'co_slug': 'AMOLF', 'role_slug': 'PhDPhysicalLearningDynamicalSystems', 'lang': 'en',
 'jd_title': 'PhD-student: Physical Learning in Dynamical Systems',
 'jd_body': (
  "Theory of learning in dynamical physical systems: develop local learning rules for flow, mechanical and "
  "neuronal networks, compare physical learning to gradient-based methods, investigate when physical learning "
  "succeeds or fails, develop efficient simulation tools, identify scaling laws and phase boundaries. Background in "
  "physics, mechanical engineering, materials science or computer science with interest in learning theory. Coding "
  "in Python or Matlab and numerical methods are an advantage."
 ),
 'roleline': 'PhD Candidate - Physical Learning in Dynamical Systems',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag'],
 'projects': ['hpc_llm', 'galileo', 'transformer_music', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on Physical Learning in Dynamical Systems at AMOLF. The question of when a physical network can learn without gradients, and how it compares to backpropagation, sits right where my interest in learning theory is, and the posting is open to computer science backgrounds.",
  r"My training is in machine learning, with a Master's in Artificial Intelligence that was strong on the mathematics behind optimisation and learning. At Toyota Motor Europe I worked on graph neural networks over mesh geometry, which meant thinking about how local rules on a network add up to global behaviour. On the Leonardo supercomputer at Cineca I ran and automated large experiment sweeps, which is the kind of simulation and analysis work this project needs.",
  r"I do not have a physics degree, and I have not studied condensed matter, statistical mechanics or non-equilibrium dynamics beyond what overlaps with machine learning. That is the largest gap, and I would expect to spend the first year closing it.",
  r"I hold an MSc in Artificial Intelligence from the University of Bologna, 110/110 with honours. I am an Italian and therefore EU citizen and can work in the Netherlands without sponsorship. Thank you for your consideration.",
 ],
},
]
