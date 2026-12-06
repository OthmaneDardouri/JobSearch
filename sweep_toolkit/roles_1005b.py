# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-05 (second pass). 5-paragraph letters.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '03_UBS_Internship2027AgenticTestingAutomation_Lausanne_CH',
 'co_slug': 'UBSLausanne', 'role_slug': 'InternshipAgenticTestingAutomation', 'lang': 'en',
 'jd_id': '4475544607',
 'roleline': '2027 Internship - Agentic Testing Automation',
 'toyota': ['spotweld', 'features', 'gnn', 'cv'],
 'esa': ['metrics', 'rag', 'research', 'comm'],
 'projects': ['langgraph', 'anomaly', 'gptneo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the 2027 Tech internship in Agentic Testing Automation with the Compliance and Financial Crime Prevention Data Engineering team in Lausanne. Building an agent that turns business specifications into reliable, privacy-safe tests, with human validation kept at the centre, is a problem I find genuinely interesting.",
  r"I built a LangGraph agent with tool calling, retries, tracing and quality monitoring, served with FastAPI and Docker. At the European Space Agency I worked on operational data where data-quality issues and edge cases were the real difficulty, and evaluated anomaly detection against ground truth, raising precision from 94.3 to 98.1 percent. I built a Python pipeline with cleaning and validation over 250,000 records, and I use AI coding assistants daily while checking their output.",
  r"For your team I can build the core of the testing assistant: generating synthetic test data that follows the statistical patterns and known quality issues of production data without copying records, and turning analyst descriptions into unit and functional tests that a reviewer can trace back to the specification. That shortens the path from specification to tested transformation without weakening review.",
  r"I have not applied Apache Spark or PySpark professionally, and I have not used GitHub Copilot's MCP integrations or worked in banking compliance.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026 with 110/110 and honours, within the twelve months the programme requires, and I am available from 1 February 2027. I am an Italian and therefore EU citizen and can work in Switzerland without sponsorship. Thank you for your consideration.",
 ],
},
{
 'folder': '04_dataroots_AISoftwareEngineer_Leuven_BE',
 'co_slug': 'dataroots', 'role_slug': 'AISoftwareEngineer', 'lang': 'en',
 'jd_id': '4475555188',
 'roleline': 'AI Software Engineer',
 'toyota': ['spotweld', 'features', 'gnn', 'cv'],
 'esa': ['rag', 'metrics', 'comm', 'research'],
 'projects': ['langgraph', 'hpc_llm', 'gptneo', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Software Engineer position at dataroots, in Leuven or Ghent. Building LLM applications that hold up in production, with attention to latency, cost, non-determinism and evaluation rather than demos, is the part of the work I care about most.",
  r"I built a LangGraph agent with FastAPI and Docker, with retries for rate limits, tracing and quality monitoring. At the European Space Agency I built RAG and anomaly detection systems used daily by operations teams, raising precision from 94.3 to 98.1 percent and cutting reporting time by 70 percent. On HPC Leonardo at Cineca I used quantization and model routing to trade capability against cost and latency across models.",
  r"For your clients I can take an LLM use case from a working prototype to something measured in production: evaluation sets, observability and cost tracking from the start, and a clear view of which model fits which task. That helps your teams give clients an honest answer about what will work before they invest in scaling it.",
  r"I have not applied Terraform or Kubernetes professionally, and my cloud experience is limited to Docker and Azure OpenAI. I do not speak Dutch.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian and therefore EU citizen and can work in Belgium without a permit. Thank you for your consideration.",
 ],
},
{
 'folder': '05_AalborgUniversity_PhDClinicalNLP_Aalborg_DK',
 'co_slug': 'AalborgClinicalNLP', 'role_slug': 'PhDClinicalNLP', 'lang': 'en',
 'jd_id': '4475560058',
 'roleline': 'PhD Candidate - Clinical Natural Language Processing',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['rag', 'research', 'metrics', 'comm'],
 'projects': ['langgraph', 'hpc_llm', 'gptneo', 'vlqa'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD stipend in Clinical Natural Language Processing at CLINDA. An LLM agent with retrieval over health records, guidelines and literature that helps nurses catch missed care, while staying traceable, is exactly the kind of applied research I want to do.",
  r"At the European Space Agency I designed and evaluated RAG workflows over technical documents and operational data, used by operations teams, that cut reporting time by 70 percent. I built a LangGraph agent with tool calling, tracing and quality monitoring, fine-tuned GPT-Neo on over 250,000 records, and on the Leonardo supercomputer at Cineca designed and evaluated LLM reasoning setups with tool use.",
  r"I can start on the first focus of the project quickly, building the agent and retrieval framework and an evaluation that checks every answer against its sources, because I have already built and evaluated similar systems. That leaves more of the three years for the clinical questions, working with the nursing research unit.",
  r"I have not worked with clinical or health data, and I do not yet speak Danish, though I am willing to learn it. I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen and can start on 1 December 2026. Thank you for your consideration.",
 ],
},
{
 'folder': '06_DrSchaer_IndustrialDataAnalyst_Trieste_IT',
 'co_slug': 'DrSchaer', 'role_slug': 'IndustrialDataAnalyst', 'lang': 'en',
 'jd_id': '4475574361',
 'roleline': 'Industrial Data Analyst',
 'toyota': ['features', 'spotweld', 'cv', 'gnn'],
 'esa': ['metrics', 'research', 'comm', 'rag'],
 'projects': ['anomaly', 'galileo', 'gptneo', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Industrial Data Analyst position in Dr. Schar's Research \& Innovation department at AREA Science Park in Trieste. Linking process parameters from production lines and trials to finished product quality, and using AI to improve formulations and processes, is applied data work I want to do.",
  r"At Toyota Motor Europe I worked with manufacturing engineering data, automating part of simulation preparation and engineering geometric features for structural prediction. At the European Space Agency I built anomaly detection on operational sensor data, raising precision from 94.3 to 98.1 percent, and my MSc thesis modelled five years of time series from 31 Galileo satellites. I built a Python pipeline that cleaned and validated over 250,000 records from heterogeneous sources.",
  r"For the R\&I team I can build a clean dataset that joins production-line parameters with trial and quality results, then find which process settings drive quality and flag drifts early. That gives the development teams evidence for each formulation or process change instead of trial and error.",
  r"I have not applied MES or SCADA systems professionally, and I have not worked in food manufacturing.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. I am an Italian citizen and available for Trieste. Thank you for your consideration.",
 ],
},
]
