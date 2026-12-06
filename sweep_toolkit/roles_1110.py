# -*- coding: utf-8 -*-
# 2026-11-10 sweep: 48h window (covers everything since the 9 Nov 7-day run), DE/CH/NL/BE, high-likelihood roles only.
# 01 EUMETSAT comes from eumetsat.onlyfy.jobs (the LinkedIn post 4487152934 only lists the four ECEP vacancies).
import io
_EUM = io.open(r"C:\Users\othma\Documents\JobSearching\Applications_24hSweep\2026-11-10\pm_run_state_1\extra\eumetsat_ml.txt", encoding='utf-8').read()
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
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
       r"and automated experiment orchestration and log collection on distributed GPU infrastructure.")
VISION = (r"I built an industrial visual anomaly detection pipeline end to end, comparing FastFlow and PatchCore at an AUROC above 97 percent "
          r"and adding monitoring and drift detection after deployment.")
DATA = (r"I built a Python pipeline for more than 250,000 scientific metadata entries with cleaning, normalisation and validation, served through "
        r"a FastAPI microservice, and an end-to-end data pipeline with cleaning, validation and SQL aggregation that I containerised with Docker.")

ROLES = [
{
 'folder': '01_EUMETSAT_JuniorMachineLearningEngineerEarthObservation_Darmstadt_DE',
 'co_slug': 'EUMETSAT', 'role_slug': 'JuniorMachineLearningEngineerEO', 'lang': 'en',
 'jd_id': 'eumetsat-vn2654', 'jd_body': _EUM,
 'jd_title': 'VN 26/54 Junior Machine Learning Engineer for Earth Observation',
 'roleline': 'Machine Learning Engineer, Satellite Data',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'hpc_llm', 'retail'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for VN 26/54, Junior Machine Learning Engineer for Earth Observation, in the Digital Solutions and SAF division in Darmstadt. Prototyping machine learning for satellite data, testing whether an idea holds up, and then turning the ones that work into operational services is exactly the work I did at ESOC and want to keep doing.",
  r"From February to July 2025 I worked at ESA's European Space Operations Centre on AI for operational spacecraft telemetry: I designed and evaluated anomaly detection and RAG workflows in live systems, cutting reporting time by 70 percent, and raised precision from 94.3 to 98.1 percent while reducing false alarms by 22 percent. " + THESIS + r" " + VISION + r" " + HPC + r" I work in Python with PyTorch, TensorFlow, Keras, scikit-learn, Pandas and NumPy, on Linux with Docker, Git and CI/CD.",
  r"I would bring an experimental habit with a clear end point: compare approaches honestly, measure them on real and imbalanced data, and only push forward what survives evaluation. At ESOC I worked side by side with operations engineers and explained results through presentations and documentation, which is how I would work with your remote sensing scientists.",
  r"I have not worked with geospatial or meteorological data formats, data cubes or atmospheric remote sensing, and my cloud experience is limited to Azure OpenAI. I am learning French.",
  END_EN + r"As an Italian national I am eligible for EUMETSAT posts, and I can relocate to Darmstadt. Thank you for your consideration.",
 ],
},
{
 'folder': '02_Allianz_AIDataScientistDigitalSolutionsInvestment_Munich_DE',
 'co_slug': 'Allianz', 'role_slug': 'AIDataScientist', 'lang': 'en',
 'jd_id': '4489467392',
 'roleline': 'AI and Data Scientist, GenAI and Analytics',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['rag', 'metrics', 'comm', 'lead'],
 'projects': ['langgraph', 'prod_ai', 'galileo', 'retail'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI and Data Scientist position in the Digital Solutions for Investment team at Allianz Investment Management in Munich. Taking a business need from investment teams, building the GenAI or analytics solution, and then helping people actually use it is the mix of engineering and stakeholder work I enjoy most.",
  ESA_RAG + r" " + AGENT + r" " + THESIS + r" " + DATA + r" I work in Python and SQL with LangChain, LangGraph and vector databases, and use Azure OpenAI, Docker and Git.",
  r"I would bring working GenAI experience with retrieval, agents and evaluation, and the ability to explain what a model can and cannot do. At ESA I led a team of interns on a Prognostics and Health Management system, defining requirements for each module, and I presented results to interdisciplinary teams, which fits the workshops and enablement formats in this role.",
  r"I have not worked in investment or risk management, I have not used Kubernetes or Terraform, and my cloud experience is limited to Azure OpenAI. I do not speak German.",
  END_EN + eu('Germany', 'Munich'),
 ],
},
{
 'folder': '03_PwC_ConsultantAdvancedAnalyticsTransactionServices_Duesseldorf_DE',
 'co_slug': 'PwC', 'role_slug': 'ConsultantAdvancedAnalytics', 'lang': 'en',
 'jd_id': '4487922338',
 'roleline': 'Data Scientist, Advanced Analytics',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['metrics', 'rag', 'comm', 'research'],
 'projects': ['retail', 'galileo', 'prod_ai', 'gptneo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Consultant Advanced Analytics Transaction Services position in the PwC Deals division, in D\"usseldorf or Munich. Analysing large and messy datasets to find what drives the value of a target company, and turning that into something a deal team can act on, is a good use of the data science skills I have built so far.",
  DATA + r" " + THESIS + r" " + ESA_RAG + r" " + AGENT + r" I work in Python and SQL with Pandas, scikit-learn and PyTorch, and I also know R.",
  r"I would bring careful, reproducible analysis, the habit of checking data quality before drawing conclusions, and experience presenting results to technical and non-specialist colleagues at ESA. I can also add AI and automation to repetitive steps of the due diligence process.",
  r"I have not worked in M\&A, transaction services or financial due diligence, and I have not used Alteryx or built dashboards in a BI tool. I do not speak German.",
  END_EN + eu('Germany', r"D\"usseldorf or Munich"),
 ],
},
{
 'folder': '04_ScreenPoint_ClinicalValidationEngineer_Nijmegen_NL',
 'co_slug': 'ScreenPoint', 'role_slug': 'ClinicalValidationEngineer', 'lang': 'en',
 'jd_id': '4489477011',
 'roleline': 'Machine Learning Engineer, Model Validation',
 'toyota': ['cv', 'features', 'gnn', 'spotweld'],
 'esa': ['metrics', 'research', 'rag', 'comm'],
 'projects': ['galileo', 'anomaly', 'retail', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Clinical Validation Engineer position at ScreenPoint Medical in Nijmegen. Validating Transpara on independent datasets, building the tooling that makes the evaluation reproducible, and monitoring performance after release is the part of machine learning I care most about: knowing whether a model really works.",
  THESIS + r" " + VISION + r" " + ESA_RAG + r" " + HPC + r" I work in Python with PyTorch, scikit-learn, Pandas and NumPy, on Linux with Docker and Git.",
  r"I would bring rigorous evaluation habits: per-satellite evaluation and careful threshold selection on heavily imbalanced data, analysis of false-positive trade-offs, and reproducible preprocessing and validation workflows. At ESA I wrote technical documentation for engineers who had to rely on the results.",
  r"I have not worked in medical imaging or under a Quality Management System, and I have not prepared submissions for regulatory bodies such as the FDA. I have not used Slurm, although I ran experiments on the Leonardo supercomputer. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Nijmegen'),
 ],
},
{
 'folder': '05_AWS_AssociateDeliveryConsultantAIML_Amsterdam_NL',
 'co_slug': 'AWS', 'role_slug': 'AssociateDeliveryConsultantAIML', 'lang': 'en',
 'jd_id': '4489117423',
 'roleline': 'AI/ML Engineer, Delivery and Deployment',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['rag', 'metrics', 'comm', 'lead'],
 'projects': ['prod_ai', 'langgraph', 'hpc_llm', 'retail'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Associate Delivery Consultant AI/ML position in the AWS Professional Services Shared Delivery Team in Amsterdam. Working with customers to turn an AI idea into a solution that runs reliably in their environment is where I want to start my career.",
  AGENT + r" " + ESA_RAG + r" " + HPC + r" " + DATA + r" I program mainly in Python, with C/C++, Java and SQL from my degrees, and I work on Linux with Docker, Git and CI/CD.",
  r"I would bring hands-on experience with the pieces customers ask for in AI projects, from retrieval and agents to evaluation and monitoring, and the ability to explain a technical result clearly. At ESA I worked on joint projects with technical stakeholders from other disciplines and presented the results, which is the core of a delivery role.",
  r"I have not used AWS services such as EC2, S3 or RDS in a project, and I have not worked with infrastructure as code or configuration management tools such as Chef, Puppet or Ansible. My cloud experience so far is with Azure OpenAI. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Amsterdam'),
 ],
},
{
 'folder': '06_GrainsetData_JuniorDataEngineer_Hamburg_DE',
 'co_slug': 'GrainsetData', 'role_slug': 'JuniorDataEngineer', 'lang': 'en',
 'jd_id': '4487955040',
 'roleline': 'Junior Data Engineer, SQL and Python Pipelines',
 'toyota': ['spotweld', 'features', 'cv', 'gnn'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['retail', 'gptneo', 'galileo', 'prod_ai'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Data Engineer position at Grainset Data, working German hours on your projects for companies in Germany. Loading SAP exports and shop data, modelling them into reporting tables that never count a record twice, and documenting where every figure comes from is careful work that I like doing.",
  r"I built an end-to-end data pipeline for large structured datasets with cleaning, transformation, validation and loading, using SQL-based aggregation for reporting, and containerised it with Docker. I also built a Python pipeline for more than 250,000 scientific metadata entries with cleaning, normalisation and validation, served through a FastAPI microservice. " + THESIS + r" I work in Python and SQL with Git.",
  r"I would bring attention to data quality and reconciliation, the habit of checking model output against the source, and clear documentation for each table. Working with a team six hours behind does not worry me: at ESA I worked in an international team and wrote technical documentation that others could pick up.",
  r"I have not used dbt or Airflow, and I have not worked with Snowflake, BigQuery, Databricks or Azure Synapse. I have not handled SAP exports. I do not speak German.",
  END_EN + r"As an Italian and therefore EU citizen I can work in Germany without a permit, and I can move to Germany to work remotely from there. Thank you for your consideration.",
 ],
},
{
 'folder': '07_Palladium_AssociateDataAIGISIIgnite_Amsterdam_NL',
 'co_slug': 'Palladium', 'role_slug': 'AssociateDataAI', 'lang': 'en',
 'jd_id': '4488885741',
 'roleline': 'Data and AI Associate',
 'toyota': ['features', 'cv', 'gnn', 'spotweld'],
 'esa': ['lead', 'rag', 'metrics', 'comm'],
 'projects': ['prod_ai', 'retail', 'langgraph', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Associate, Data and AI position at GISI Ignite, hired through Palladium and based in the Netherlands. Helping engineering and infrastructure companies adopt data and AI tools, from cleaning and analysing their data to supporting the rollout and training, is a role where both my technical work and my communication would count.",
  ESA_RAG + r" I led a team of interns on a Prognostics and Health Management system at ESA, defining requirements for remaining useful life estimation, fault classification and root cause analysis. " + AGENT + r" " + DATA + r" I work in Python, SQL and R.",
  r"I would bring the ability to break a vague need into concrete tasks, build a working prototype quickly and explain it to people with different backgrounds. At ESA I presented results to interdisciplinary teams and wrote technical documentation, which I would also do for training and adoption material.",
  r"I have not worked in construction, infrastructure or global development, and I have not built dashboards in Power BI or worked with digital twins. I have about one year of professional experience, at ESA and Toyota Motor Europe.",
  END_EN + r"As an Italian and therefore EU citizen I can work in the Netherlands without a permit, and I can relocate there. Thank you for your consideration.",
 ],
},
{
 'folder': '08_Xebia_AnalyticsEngineer_Amsterdam_NL',
 'co_slug': 'Xebia', 'role_slug': 'AnalyticsEngineer', 'lang': 'en',
 'jd_id': '4489442470',
 'roleline': 'Analytics Engineer, Data Modelling and Pipelines',
 'toyota': ['features', 'spotweld', 'cv', 'gnn'],
 'esa': ['metrics', 'research', 'comm', 'rag'],
 'projects': ['retail', 'gptneo', 'galileo', 'prod_ai'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Analytics Engineer position at Xebia Data in Amsterdam. I am trained as a data scientist and engineer, and the sweet spot you describe, between business questions and robust, well-modelled data, is where I want to grow.",
  DATA + r" " + THESIS + r" " + ESA_RAG + r" I work in SQL and Python with Git, Docker and CI/CD.",
  r"I would bring curiosity, a pragmatic approach and the habit of documenting and sharing what I build. At ESA I presented results to interdisciplinary teams and wrote technical documentation, and I am happy to give trainings and workshops as part of consulting work.",
  r"I have not used dbt, and I have not worked with a cloud data warehouse such as Snowflake, BigQuery or Databricks. I have not worked as a consultant for external clients. I do not speak Dutch.",
  END_EN + eu('the Netherlands', 'Amsterdam'),
 ],
},
]
