# -*- coding: utf-8 -*-
# 2026-11-12 sweep: 48h window (covers everything since the 10 Nov evening run), DE/CH/NL/BE, high-likelihood roles only.
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
def eu(country, city):
    return r"As an Italian and therefore EU citizen I can work in %s without a permit, and I can relocate to %s. Thank you for your consideration." % (country, city)
def ch(city):
    return r"I am an Italian and therefore EU citizen and can work in Switzerland under the free movement agreement, and I can relocate to %s. Thank you for your consideration." % city

AGENT = (r"I built an agentic research assistant with LangGraph that uses tools, retries failed steps and keeps memory across turns, "
         r"with tracing, latency tracking and quality monitoring, and I shipped a multi-step AI workflow with tool use and structured outputs "
         r"for internal automation through FastAPI and Docker.")
ESA_RAG = (r"At the European Space Agency I designed and evaluated RAG workflows and anomaly detection in live systems, cutting reporting time "
           r"by 70 percent and raising precision from 94.3 to 98.1 percent while reducing false alarms by 22 percent.")
THESIS = (r"My MSc thesis at ESA was a semi-supervised autoencoder for anomaly detection on five years of telemetry from 31 Galileo satellites, "
          r"with per-satellite thresholds on heavily imbalanced data, reaching a mean F1 of 0.94; it flagged anomalies that ESTEC engineers later confirmed.")
HPC = (r"On the Leonardo supercomputer at Cineca I designed and compared reasoning setups with memory, chain-of-thought prompting and tool use, "
       r"and automated experiment orchestration and log collection on distributed GPU infrastructure.")
VLQA = (r"I built a vision-language question answering system over industrial images with CLIP and BLIP-2, reaching 89 percent Top-1 retrieval accuracy "
        r"and returning attention heatmaps as grounded explanations.")
DATA = (r"I built a Python pipeline for more than 250,000 scientific metadata entries with cleaning, normalisation and validation, served through "
        r"a FastAPI microservice, and an end-to-end data pipeline with cleaning, validation and SQL aggregation that I containerised with Docker.")
TOYOTA = (r"At Toyota Motor Europe in Brussels I built a computer vision pipeline that detects strain-relevant corners and edges on a car B-pillar, "
          r"and researched graph neural network architectures for predicting structural values directly on car mesh geometry.")

ROLES = [
{
 'folder': '01_ML6_JuniorAIEngineer_Ghent_BE',
 'co_slug': 'ML6', 'role_slug': 'JuniorAIEngineer', 'lang': 'en',
 'jd_id': '4488641875',
 'roleline': 'AI Engineer, Agentic and Generative AI',
 'toyota': ['cv', 'gnn', 'features', 'spotweld'],
 'esa': ['rag', 'metrics', 'lead', 'comm'],
 'projects': ['langgraph', 'prod_ai', 'galileo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior AI Engineer position at ML6, with a focus on agentic AI projects. Building agents, RAG systems and classic ML end to end for clients, from the data work to a solution that runs in their cloud, is exactly the mix of work I want after my first industry roles.",
  AGENT + r" " + ESA_RAG + r" " + THESIS + r" " + HPC + r" I work in Python with PyTorch, Hugging Face, LangChain, LangGraph and MCP, and with Docker, Git and CI/CD.",
  r"I would bring hands-on experience across the agent stack, from tool use and memory to evaluation and monitoring, and the habit of measuring a system before calling it done. At ESA and Toyota I worked with engineers from other disciplines and explained results through presentations and documentation, which is what a consulting role with clients needs.",
  r"I have not deployed solutions on GCP or AWS, and my cloud experience is limited to Azure OpenAI. I have not contributed to open-source projects. I do not speak Dutch, and I am learning French.",
  END_EN + r"As an Italian and therefore EU citizen I can work in Belgium and the Netherlands without a permit, and I have already lived and worked in Brussels at Toyota Motor Europe. Thank you for your consideration.",
 ],
},
{
 'folder': '02_Macquarie_JuniorDeveloperAnalystDataScience_Geneva_CH',
 'co_slug': 'Macquarie', 'role_slug': 'JuniorDeveloperAnalystDataScience', 'lang': 'en',
 'jd_id': '4488243347',
 'roleline': 'Data Scientist, Analytics and Anomaly Detection',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'rag', 'research', 'comm'],
 'projects': ['galileo', 'langgraph', 'retail', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Developer / Analyst position in the Data Analytics team of Commodities and Global Markets in Geneva. Building analytical tools and models with traders, and in particular the machine learning and anomaly detection work you mention, is close to what I have done and want to continue in a commercial setting.",
  THESIS + r" " + ESA_RAG + r" " + AGENT + r" " + DATA + r" I work in Python, SQL and R, with Docker and Git on Linux, and I use Azure OpenAI.",
  r"I would bring practical anomaly detection experience on noisy, imbalanced time series, where a missed event and a false alarm both have a cost, and AI agent frameworks I have already used in practice. I am used to explaining results to people who are not data scientists and to turning their questions into something I can measure.",
  r"I have not worked in commodity or oil trading markets, I have not priced options or used QuantLib, and I have not used Google Cloud AI services or Power Automate. I am learning French.",
  END_EN + ch('Geneva'),
 ],
},
{
 'folder': '03_RAIInstitute_AppliedScientistAgentsRobotics_Zurich_CH',
 'co_slug': 'RAIInstitute', 'role_slug': 'AppliedScientistAgentsRobotics', 'lang': 'en',
 'jd_id': '4487859153',
 'roleline': 'Applied Scientist, Agents and Multimodal Models',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['langgraph', 'vlqa', 'hpc_llm', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Applied Scientist position in Agents and Robotics at the RAI Institute in Zurich. Building and benchmarking an agentic framework for on-robot workflows, and making it reliable on constrained Linux hardware, joins the two things I have worked on most: agents and the evaluation of models in real conditions.",
  AGENT + r" " + HPC + r" " + VLQA + r" I also trained a compact vision model for defect detection and optimised it for edge deployment with ONNX export and quantization, benchmarking latency, memory and accuracy. " + TOYOTA + r" I work in Python with PyTorch on Linux, and I also program in C/C++.",
  r"I would bring experience designing and comparing agent and reasoning setups honestly, and of measuring latency and memory, not only accuracy. " + THESIS,
  r"I have not worked with physical robots, ROS 2 or simulators such as Isaac Sim or MuJoCo, and I have not trained robot action policies. My systems programming comes from my degrees rather than production code.",
  END_EN + ch('Zurich'),
 ],
},
{
 'folder': '04_TCS_ForwardDeployedEngineer_Zurich_CH',
 'co_slug': 'TCS', 'role_slug': 'ForwardDeployedEngineer', 'lang': 'en',
 'jd_id': '4489040159',
 'roleline': 'AI Engineer, Client Delivery',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['rag', 'metrics', 'lead', 'comm'],
 'projects': ['prod_ai', 'langgraph', 'retail', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Forward Deployed Engineer position at Tata Consultancy Services in Zurich. Turning a client's requirements into a working solution, integrating it into their environment and prototyping quickly with AI is the kind of hands-on, client-facing engineering I want to start my career with.",
  AGENT + r" " + ESA_RAG + r" " + DATA + r" I work in Python and SQL with FastAPI, Docker, Git and CI/CD on Linux, and with LangChain, LangGraph and Azure OpenAI.",
  r"I would bring the ability to move clients from AI experiments to something that runs: retrieval, agents, evaluation and monitoring, with clear documentation. At ESA I led a team of interns on a Prognostics and Health Management system, defining requirements for each module, and I presented results to interdisciplinary teams.",
  r"I do not have a Forward Deployed Engineer certification, and I have not worked in banking. I have not worked in a consulting company before. I do not speak German.",
  END_EN + ch('Zurich'),
 ],
},
{
 'folder': '05_Jumbo_JuniorDataScientist_Veghel_NL',
 'co_slug': 'Jumbo', 'role_slug': 'JuniorDataScientist', 'lang': 'en',
 'jd_id': '4488682818',
 'roleline': 'Data Scientist, Machine Learning and AI Agents',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'rag', 'research', 'comm'],
 'projects': ['galileo', 'retail', 'langgraph', 'prod_ai'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Data Scientist position at Jumbo in Veghel. Building data products from raw data to production models, across logistics, marketing and purchasing, and adding AI agents where they help, is the work I want to do, and I like that half of it is data preparation and analysis.",
  THESIS + r" " + DATA + r" " + AGENT + r" " + ESA_RAG + r" I work in Python and SQL with Pandas, scikit-learn and PyTorch, and I also know R.",
  r"I would bring careful time series and anomaly work on imbalanced data, data cleaning that I check before trusting a result, and practical experience with LangChain and LangGraph for the agentic side of your products. I prefer shipping code that people use over slides.",
  r"I have not worked in retail or supply chain data, I have not used PySpark, Databricks or Power BI, and I have not applied optimisation methods such as linear programming professionally. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Veghel'),
 ],
},
{
 'folder': '06_JustEatTakeaway_JuniorPlatformEngineer_Amsterdam_NL',
 'co_slug': 'JustEatTakeaway', 'role_slug': 'JuniorPlatformEngineer', 'lang': 'en',
 'jd_id': '4488268847',
 'roleline': 'Software Engineer, Data and ML Platforms',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['rag', 'research', 'metrics', 'comm'],
 'projects': ['prod_ai', 'langgraph', 'retail', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Platform Engineer position in the new developer and agentic experience team for Mobius, JET's Data and ML Platform in Amsterdam. Making a platform easy to use for engineers, and accessible to AI agents as first-class users, is a problem I care about after building agents myself.",
  AGENT + r" " + HPC + r" " + DATA + r" I work in Python on Linux with Docker, Git and CI/CD.",
  r"I would bring the view of a platform user: I know what makes tooling and documentation frustrating, and I care about clear docs and onboarding. At ESA I explained technical work to engineers from other teams.",
  r"I have not worked on cloud-native platforms in AWS or GCP, and my cloud experience is limited to Azure OpenAI. I have not used Kubernetes or GitOps tools, and I have not worked with streaming systems. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Amsterdam'),
 ],
},
{
 'folder': '07_Deloitte_JuniorConsultantAIStrategy_Amsterdam_NL',
 'co_slug': 'Deloitte', 'role_slug': 'JuniorConsultantAIStrategy', 'lang': 'en',
 'jd_id': '4488693274',
 'roleline': 'AI Consultant, AI Strategy and Adoption',
 'toyota': ['features', 'cv', 'gnn', 'spotweld'],
 'esa': ['lead', 'rag', 'comm', 'metrics'],
 'projects': ['prod_ai', 'langgraph', 'galileo', 'retail'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Consultant position in the AI Strategy team at Deloitte in Amsterdam. Helping organisations decide where AI creates real value, and then guiding executives through the technology and governance choices, is a role where my technical background would make the advice concrete.",
  ESA_RAG + r" At ESA I also led a team of interns on a Prognostics and Health Management system, defining guidelines and requirements for the modules they then implemented. " + AGENT + r" " + THESIS,
  r"I would bring a builder's view of what AI can and cannot do today, which helps when a roadmap has to be realistic, and the ability to explain it to non-technical audiences. At ESA and Toyota I presented results to interdisciplinary teams and wrote technical documentation.",
  r"I have not worked as a consultant, and I have not designed AI operating models or governance frameworks for a client. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Amsterdam'),
 ],
},
{
 'folder': '08_Statista_JuniorSoftwareDeveloperPython_Hamburg_DE',
 'co_slug': 'Statista', 'role_slug': 'JuniorSoftwareDeveloperPython', 'lang': 'en',
 'jd_id': '4488682607',
 'roleline': 'Python Developer, Data Applications',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['gptneo', 'retail', 'prod_ai', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Software Developer position for Python and web applications at Statista R in Hamburg. Building the tools your analysts and clients use to work with data, and making sure the data underneath is clean and validated, is work I enjoy.",
  DATA + r" " + AGENT + r" " + THESIS + r" I work in Python and SQL with FastAPI, Flask, Pandas and Docker, and I also know R.",
  r"I would bring a habit of checking data quality before building on it, readable code and Git workflows that make teamwork easy, and an interest in turning analysts' questions into features. At ESA I wrote technical documentation and presented results to colleagues from other fields.",
  r"I have not built web applications with Django or Streamlit, I have not worked with AWS, and I have not used PostgreSQL in a project. I do not speak German.",
  END_EN + eu('Germany', 'Hamburg'),
 ],
},
{
 'folder': '09_THRYVE_SoftwareEngineer_Hamburg_DE',
 'co_slug': 'THRYVE', 'role_slug': 'SoftwareEngineer', 'lang': 'en',
 'jd_id': '4489919573',
 'roleline': 'Software Engineer, Python and Machine Learning',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['prod_ai', 'gptneo', 'hpc_llm', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Software Engineer position with your client in Hamburg. I like that they hire for engineering fundamentals and let people grow from small feature sets to owning a codebase, and working on large platforms from requirements through to roll-out is the experience I want.",
  r"I hold a BSc in Computer Science from Florence and an MSc in Artificial Intelligence from Bologna, both 110/110 with honours. " + DATA + r" " + AGENT + r" " + TOYOTA + r" I program mainly in Python, and I also know C/C++, Java and SQL.",
  r"I would bring solid fundamentals, the curiosity to learn a new language or stack quickly, and machine learning and data science, which your client lists as a bonus. " + HPC,
  r"I have not worked with Go, Kotlin, TypeScript or a front-end framework, and I have not built distributed systems in the cloud. I do not speak German.",
  END_EN + eu('Germany', 'Hamburg') .replace(r"Thank you", r"I am available on site five days a week. Thank you"),
 ],
},
{
 'folder': '10_UtrechtUniversity_SoftwareDeveloperGeoFAIR_Utrecht_NL',
 'co_slug': 'UtrechtUniversity', 'role_slug': 'SoftwareDeveloperGeoFAIR', 'lang': 'en',
 'jd_id': '4488262510',
 'roleline': 'Software Developer, Research Data and Metadata',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['gptneo', 'retail', 'prod_ai', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Software Developer position for the GeoFAIR project at the Faculty of Geosciences. Building an integration layer that harvests and searches metadata from existing research data platforms, so that data becomes easier to find and reuse, is close to the data work I enjoyed most.",
  r"I built a Python pipeline for more than 250,000 scientific metadata entries with cleaning, normalisation and validation, served through a FastAPI microservice, and I built an end-to-end data pipeline with SQL aggregation that I containerised with Docker. " + ESA_RAG + r" " + THESIS + r" I work in Python and SQL with FastAPI, Docker, Git and CI/CD on Linux, and I have used vector databases such as ChromaDB for retrieval.",
  r"I would bring careful handling of messy research metadata, REST APIs that others can build on, and documentation for people who will maintain the code after me. At ESA I worked with scientists and engineers and explained technical results in practical terms.",
  r"I have not used Solr or Elasticsearch, and I have not worked with metadata standards such as DataCite or GeoDCAT or with OAI-PMH harvesting. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Utrecht'),
 ],
},
]
