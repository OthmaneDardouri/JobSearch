# -*- coding: utf-8 -*-
# Week sweep 2026-11-09 (previous 7 days, DE/CH/NL/BE, high-likelihood roles only). 01 is the ESA build (roles_1109_esa.py).
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
CH_EU = r"As an Italian and therefore EU citizen I can work in Switzerland under the free movement agreement"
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
       r"and applied prompt tuning, quantization and model routing to reduce inference cost.")
VISION = (r"I built an industrial visual anomaly detection pipeline end to end, comparing FastFlow and PatchCore at an AUROC above 97 percent "
          r"and adding monitoring and drift detection after deployment.")
DATA = (r"I built a Python pipeline for more than 250,000 scientific metadata entries with cleaning, normalisation and validation, served through "
        r"a FastAPI microservice, and an end-to-end data pipeline with cleaning, validation and SQL aggregation that I containerised with Docker.")

ROLES = [
{
 'folder': '02_Akelius_ArtificialIntelligenceEngineer_Berlin_DE',
 'co_slug': 'Akelius', 'role_slug': 'ArtificialIntelligenceEngineer', 'lang': 'en',
 'jd_id': '4488844240',
 'roleline': 'AI Engineer, LLM Agents and RAG',
 'toyota': ['spotweld', 'cv', 'gnn', 'features'],
 'esa': ['rag', 'metrics', 'comm', 'research'],
 'projects': ['langgraph', 'prod_ai', 'hpc_llm', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Artificial Intelligence Engineer position at Akelius Languages in Berlin. Building an AI assistant that helps teachers plan and explain lessons, starting with math, and making sure its answers stay accurate and grounded in your course content is the kind of work I want to do.",
  AGENT + r" " + ESA_RAG + r" " + HPC + r" I work in Python with LangChain, LlamaIndex, LangGraph, vector databases, MCP and Git.",
  r"I would bring the habit of building evaluation and testing into an assistant from the first version, so that content experts can see where it fails, and a careful eye on token cost and latency. At ESA I worked with domain engineers and communicated results through presentations and documentation, which is how I would work with your content team.",
  r"I have not built an assistant for tens of thousands of users, I have not worked in edtech, and my main language is Python rather than TypeScript or Java. I do not speak German.",
  END_EN + eu('Germany', 'Berlin'),
 ],
},
{
 'folder': '03_Caterpillar_DataScientist_Geneva_CH',
 'co_slug': 'Caterpillar', 'role_slug': 'DataScientist', 'lang': 'en',
 'jd_id': '4488131738',
 'roleline': 'Data Scientist, Machine Learning and GenAI',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'rag', 'research', 'comm'],
 'projects': ['galileo', 'langgraph', 'retail', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Scientist position at Caterpillar in Geneva. Combining statistical models with LLM-based approaches to solve business problems, and explaining the results so that business partners adopt them, matches what I have done so far and what I want to keep doing.",
  THESIS + r" " + ESA_RAG + r" " + AGENT + r" I work in Python and SQL with Pandas, scikit-learn and PyTorch, and with LangChain and LangGraph.",
  r"I would bring sound statistics, careful evaluation on real and imbalanced data, and the ability to explain a model and its limits in plain terms. At ESA I presented results to interdisciplinary teams and wrote technical documentation.",
  r"I have not used Airflow or Great Expectations, and I have not built dashboards in a BI tool. I have not worked with Semantic Kernel or CrewAI. I am learning French.",
  END_EN + CH_EU + r", and I can relocate to Geneva. Thank you for your consideration.",
 ],
},
{
 'folder': '04_JohnsonAndJohnson_TechnologyLeadershipDevelopmentProgram_Beerse_BE',
 'co_slug': 'JohnsonAndJohnson', 'role_slug': 'TechnologyLeadershipDevelopmentProgram', 'lang': 'en',
 'jd_id': '4487239926',
 'roleline': 'AI and Data Science Graduate',
 'toyota': ['cv', 'gnn', 'features', 'spotweld'],
 'esa': ['lead', 'rag', 'metrics', 'comm'],
 'projects': ['galileo', 'langgraph', 'hpc_llm', 'retail'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Technology Leadership Development Program, Class 2027, in Europe, with a preference for the Artificial Intelligence, Intelligent Automation and Data Science tracks. I graduated in July 2026, inside the programme window, and rotating through technology roles in healthcare while I build both technical depth and leadership is how I want to start my career.",
  ESA_RAG + r" I led a team of interns on a Prognostics and Health Management system at ESA, defining requirements for remaining useful life estimation, fault classification and root cause analysis. " + THESIS + r" " + AGENT,
  r"I can turn a vague need into a scoped piece of work, build a prototype quickly and explain it to people with different backgrounds. I would bring that, plus the analytical rigour from my thesis, to each rotation.",
  r"I have not worked in healthcare, pharmaceuticals or medical technology, and I have not led agile delivery for a business team. In total I have about one year of professional experience, at ESA and Toyota Motor Europe.",
  END_EN + r"As an Italian and therefore EU citizen I am authorised to work permanently in the EU without sponsorship, and I can relocate to Beerse or another programme location. Thank you for your consideration.",
 ],
},
{
 'folder': '05_HelloPrint_AIEngineerYoungTalentProgram_Rotterdam_NL',
 'co_slug': 'HelloPrint', 'role_slug': 'AIEngineerYoungTalentProgram', 'lang': 'en',
 'jd_id': '4488020134',
 'roleline': 'AI Engineer, Agents and Automation',
 'toyota': ['spotweld', 'cv', 'gnn', 'features'],
 'esa': ['rag', 'metrics', 'lead', 'comm'],
 'projects': ['langgraph', 'prod_ai', 'vlqa', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Engineer role in HelloPrint's Young Talent Program in Rotterdam. Building agents that customers and colleagues use from the first week, for ordering through AI assistants, design from a sentence or customer service, is the kind of work I want to do.",
  AGENT + r" " + ESA_RAG + r" I built a vision-language system over industrial images with CLIP and BLIP-2 that answers questions in natural language, with 89 percent top-1 retrieval accuracy. " + HPC,
  r"I would bring the habit of comparing approaches against a baseline and dropping what does not work, with evaluation and monitoring in place from the start, so that what we ship can be checked and improved every week.",
  r"I have not worked in e-commerce or print, and I have done little frontend work. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Rotterdam'),
 ],
},
{
 'folder': '06_LynxCare_MLOpsEngineer_Leuven_BE',
 'co_slug': 'LynxCare', 'role_slug': 'MLOpsEngineer', 'lang': 'en',
 'jd_id': '4487762744',
 'roleline': 'MLOps Engineer, NLP and LLM Systems',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['rag', 'research', 'metrics', 'comm'],
 'projects': ['hpc_llm', 'anomaly', 'prod_ai', 'gptneo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the MLOps Engineer position at LynxCare in Leuven. Making sure the NLP and LLM models that turn clinical text into usable knowledge run reliably and efficiently is work I find meaningful, and it builds on what I have done.",
  r"At the European Space Agency I worked on AI for operational telemetry and knowledge extraction, combining machine learning, NLP and structured data processing, and I designed and evaluated RAG workflows in live systems that cut reporting time by 70 percent. " + HPC + r" I automated experiment orchestration and log collection on distributed GPU infrastructure there. " + VISION + r" I work in Python with Hugging Face, Docker, Git and CI/CD.",
  r"I would bring a habit of monitoring models after release, keeping experiments reproducible and documenting pipelines so that the team can run them without me.",
  r"I have not used vLLM, Kubernetes, Argo Workflows or MLflow, and my Azure experience is with Azure OpenAI only. I have not worked with clinical data. I do not speak Dutch, and I am learning French.",
  END_EN + eu('Belgium', 'Leuven'),
 ],
},
{
 'folder': '07_Boskalis_DataScienceEngineer_Papendrecht_NL',
 'co_slug': 'Boskalis', 'role_slug': 'DataScienceEngineer', 'lang': 'en',
 'jd_id': '4487302409',
 'roleline': 'Data Science Engineer',
 'toyota': ['spotweld', 'features', 'gnn', 'cv'],
 'esa': ['lead', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'retail', 'langgraph'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Science Engineer position at Boskalis in Papendrecht. Turning data from complex offshore operations into decision-support tools that engineers use every day is very close to my work on spacecraft operations data.",
  r"At the European Space Agency I led a team of interns on a Prognostics and Health Management system, defining the requirements for remaining useful life estimation, fault classification and root cause analysis, and I raised anomaly detection precision from 94.3 to 98.1 percent while cutting false alarms by 22 percent. " + THESIS + r" At Toyota Motor Europe I automated spotweld creation in CAD and FEA models to speed up structural simulation preparation. I write Python software with Docker and Git.",
  r"I would bring experience with data from real engineering systems, the habit of checking results with the engineers who own them, and maintainable Python code that others can extend.",
  r"I have not used constraint programming, metaheuristics or discrete-event simulation, and I have not used Kubernetes, PySpark or Databricks. I have not worked in offshore or dredging. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Papendrecht'),
 ],
},
{
 'folder': '08_Cerrion_ComputerVisionEngineer_Zurich_CH',
 'co_slug': 'Cerrion', 'role_slug': 'ComputerVisionEngineer', 'lang': 'en',
 'jd_id': '4487116446',
 'roleline': 'Computer Vision Engineer',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['metrics', 'rag', 'research', 'comm'],
 'projects': ['anomaly', 'edge', 'vlqa', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Computer Vision Engineer position at Cerrion in Zurich. Using factory cameras to spot production problems automatically is the kind of industrial vision and anomaly detection work I have focused on.",
  VISION + r" At Toyota Motor Europe I built a computer vision pipeline that detects strain-relevant corners and edges on a car B-pillar using multi-scale dihedral-angle-based corner detection. I trained a compact defect detection model and optimised it for the edge with ONNX export and quantization, benchmarking latency, memory and accuracy. " + THESIS + r" I work in Python with PyTorch, OpenCV, Docker, Git and Linux.",
  r"I would bring systematic error analysis on real industrial data, attention to false positives, and the habit of following a fix through to the deployed model.",
  r"I have not worked on video understanding or temporal models for video, and my cloud experience is limited to Azure OpenAI. I do not speak German.",
  END_EN + CH_EU + r", and I can relocate to Zurich. Thank you for your consideration.",
 ],
},
{
 'folder': '09_Nostrion_ForwardDeployedEngineer_Leuven_BE',
 'co_slug': 'Nostrion', 'role_slug': 'ForwardDeployedEngineer', 'lang': 'en',
 'jd_id': '4488859635',
 'roleline': 'Forward Deployed AI Engineer',
 'toyota': ['spotweld', 'cv', 'gnn', 'features'],
 'esa': ['rag', 'comm', 'metrics', 'lead'],
 'projects': ['langgraph', 'prod_ai', 'galileo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Forward Deployed Engineer position at Nostrion in Leuven. Working with organisations that handle sensitive data, finding where AI creates measurable value in their processes and turning it into a working solution on a sovereign platform is the work I want to do.",
  r"The thing I would send you is my RAG work at the European Space Agency: I designed and evaluated RAG workflows and anomaly detection in live systems, cutting reporting time by 70 percent, and raised precision from 94.3 to 98.1 percent while reducing false alarms by 22 percent. " + AGENT + r" " + THESIS,
  r"I can sit with users, map how their work really flows, separate the real problem from the stated one and build a first version with evaluation in place. At ESA I worked closely with engineers and presented results to interdisciplinary teams.",
  r"I have not worked in consulting or with customers in regulated industries such as finance or healthcare. I do not speak Dutch, and I am learning French.",
  END_EN + eu('Belgium', 'Leuven'),
 ],
},
{
 'folder': '10_DNASolutions_DataEngineer_Zaventem_BE',
 'co_slug': 'DNASolutions', 'role_slug': 'DataEngineer', 'lang': 'en',
 'jd_id': '4487792353',
 'roleline': 'Data Engineer',
 'toyota': ['features', 'spotweld', 'cv', 'gnn'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['retail', 'gptneo', 'galileo', 'langgraph'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Engineer position at DNA Solutions in Zaventem, which welcomes juniors. Designing reliable pipelines, schemas and data quality checks for companies going through digital transformation is a good match for what I have built.",
  DATA + r" At the European Space Agency I worked with operational telemetry and structured data processing in real-world settings. " + THESIS + r" I write Python and SQL and use Git and CI/CD.",
  r"I take validation and data quality seriously because I have seen how much they decide what a model or report can be trusted with, and I document pipelines so others can maintain them.",
  r"I have not used Spark, Hadoop, Delta Lake or Databricks, and I have not worked with AWS data services; my cloud experience is with Azure OpenAI. I do not speak Dutch, and I am learning French.",
  END_EN + eu('Belgium', 'Zaventem'),
 ],
},
{
 'folder': '11_CodeCompass_ArtificialIntelligenceEngineer_Zurich_CH',
 'co_slug': 'CodeCompass', 'role_slug': 'ArtificialIntelligenceEngineer', 'lang': 'en',
 'jd_id': '4486247647',
 'roleline': 'AI Engineer, Agentic Systems',
 'toyota': ['spotweld', 'cv', 'gnn', 'features'],
 'esa': ['rag', 'research', 'metrics', 'comm'],
 'projects': ['langgraph', 'prod_ai', 'hpc_llm', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Engineer position with your client in Zurich, building AI agents and multi-agent orchestration for large enterprises. Designing agents that resolve complex requests end to end, in LangGraph and Python, is exactly the area I work in.",
  AGENT + r" " + HPC + r" " + ESA_RAG + r" I work in Python with LangChain, LangGraph, LlamaIndex, vector databases, MCP and Docker.",
  r"I would bring evaluation and observability from the first prototype, and a pragmatic approach to cost and latency when moving agents into production.",
  r"I do not have three years of experience: I have about one year in industry at ESA and Toyota Motor Europe, plus thesis and project work. I have not used AWS or Kubernetes, and I have not integrated agents with CRM or ERP systems. I do not speak German.",
  END_EN + CH_EU + r", and I can relocate to Zurich. Thank you for your consideration.",
 ],
},
{
 'folder': '12_HighTechSource_DataScientistAgenticAI_Eindhoven_NL',
 'co_slug': 'HighTechSource', 'role_slug': 'DataScientistAgenticAI', 'lang': 'en',
 'jd_id': '4486243538',
 'roleline': 'Data Scientist, Agentic AI',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['lead', 'rag', 'metrics', 'comm'],
 'projects': ['langgraph', 'galileo', 'anomaly', 'prod_ai'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Scientist Agentic AI position with your client in the Eindhoven area. Giving maintenance engineers and operators fast, reliable answers when automated systems fail, through models and agents they can trust, is exactly where my experience lies.",
  r"At the European Space Agency I led a team of interns on a Prognostics and Health Management system and designed RAG workflows and anomaly detection in live systems, cutting reporting time by 70 percent and raising precision from 94.3 to 98.1 percent. " + THESIS + r" " + AGENT + r" I have worked with Azure OpenAI, embeddings and vector search.",
  r"I would bring experience with predictive maintenance and time series data, plus evaluation of AI output from the start, and I can explain results clearly to engineers and operators.",
  r"I have not used PySpark or Databricks, and my Azure experience is limited to Azure OpenAI. I have not worked with Kafka. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Eindhoven'),
 ],
},
{
 'folder': '13_JustEatTakeaway_JuniorDataEngineer_Amsterdam_NL',
 'co_slug': 'JustEatTakeaway', 'role_slug': 'JuniorDataEngineer', 'lang': 'en',
 'jd_id': '4485578786',
 'roleline': 'Junior Data Engineer',
 'toyota': ['features', 'spotweld', 'cv', 'gnn'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['retail', 'gptneo', 'galileo', 'langgraph'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Data Engineer position at Just Eat Takeaway.com in Amsterdam. Building clean data models and pipelines that the customer insights team can rely on is where I want to grow as an engineer.",
  DATA + r" I designed reproducible preprocessing and SQL aggregation logic to support reliable reporting. At the European Space Agency I worked with operational telemetry and structured data, and " + THESIS[0].lower() + THESIS[1:] + r" I write Python and SQL and use Git and CI/CD.",
  r"I would bring careful data validation, readable pipelines that others can maintain, and curiosity about how the data is used downstream.",
  r"I have not used dbt, Airflow or Dagster, and I have not worked with a cloud data warehouse or with customer and marketing data. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Amsterdam'),
 ],
},
{
 'folder': '14_MinorHotels_JuniorDataAnalystInternalAudit_Hoofddorp_NL',
 'co_slug': 'MinorHotels', 'role_slug': 'JuniorDataAnalystInternalAudit', 'lang': 'en',
 'jd_id': '4485731540',
 'roleline': 'Junior Data Analyst',
 'toyota': ['features', 'spotweld', 'cv', 'gnn'],
 'esa': ['metrics', 'comm', 'research', 'rag'],
 'projects': ['retail', 'galileo', 'gptneo', 'langgraph'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Data Analyst position in the Internal Audit team of Minor Hotels in Hoofddorp. Taking ownership of recurring analyses, investigating unusual results and turning complex data into clear findings is what I enjoy most about working with data.",
  r"My MSc thesis at the European Space Agency was about finding unusual behaviour in five years of telemetry from 31 Galileo satellites; it reached a mean F1 of 0.94 and flagged anomalies that ESTEC engineers later confirmed. At ESA I also raised anomaly detection precision from 94.3 to 98.1 percent while reducing false alarms by 22 percent. " + DATA + r" I work in Python with Pandas and in SQL.",
  r"I would bring a careful, sceptical approach to unusual results, reproducible analyses that can be rerun every period, and clear written explanations of what the data shows.",
  r"I have not built reports in Power BI or another BI tool, and I have not worked in internal audit, risk or the hospitality industry. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Hoofddorp'),
 ],
},
]
