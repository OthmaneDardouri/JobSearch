# -*- coding: utf-8 -*-
# 2026-11-09: ESA-contractor roles from the LinkedIn ESA collector (collect_esa.py, 30-day window, user request).
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
ESOC = (r"From February to July 2025 I worked at ESA's European Space Operations Centre in Darmstadt on AI for operational spacecraft telemetry: "
        r"I designed and evaluated anomaly detection and RAG workflows in live systems, cutting reporting time by 70 percent, and raised precision "
        r"from 94.3 to 98.1 percent while reducing false alarms by 22 percent.")
THESIS = (r"My MSc thesis there was a semi-supervised autoencoder on five years of telemetry from 31 Galileo satellites, reaching a mean F1 of 0.94; "
          r"it flagged anomalies that ESTEC engineers later confirmed.")
ROLES = [
{
 'folder': '15_VisionSpace_MissionPlanningGroundStationSystemsEngineer_Darmstadt_DE',
 'co_slug': 'VisionSpace', 'role_slug': 'MissionPlanningGroundStationSystemsEngineer', 'lang': 'en',
 'jd_id': '4485527044',
 'roleline': 'Software Engineer, Ground Segment and Operations',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['galileo', 'langgraph', 'gptneo', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Mission Planning and Ground Station Systems Engineer position supporting the CGSS project at EUMETSAT in Darmstadt. Developing and maintaining the application that generates ground station pass schedules, in close contact with the operations teams who rely on it, is the kind of operational software work I want to do.",
  ESOC + r" " + THESIS + r" I built a FastAPI microservice with structured logging and validation checks in front of a Python data pipeline, and a LangGraph workflow with tracing and quality monitoring, packaged with Docker. I work in Python on Linux with Git and CI/CD.",
  r"I would bring experience of working with operations engineers at ESOC, careful verification before anything reaches an operational system, and clear documentation that end users and other developers can follow.",
  r"I have not worked on mission planning or ground station scheduling systems, and I have not used ground station monitoring and control systems. My web development experience is limited to Python services rather than full web applications. I do not speak German.",
  END_EN + r"As an Italian and therefore EU citizen I can work in Germany without a permit, and I can relocate to Darmstadt. Thank you for your consideration.",
 ],
},
{
 'folder': '16_VisionSpace_SoftwareEngineerOPSPREP_Darmstadt_DE',
 'co_slug': 'VisionSpace', 'role_slug': 'SoftwareEngineerOPSPREP', 'lang': 'en',
 'jd_id': '4483018164',
 'roleline': 'Software Engineer, Operational Ground Software',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['research', 'rag', 'metrics', 'comm'],
 'projects': ['galileo', 'retail', 'gptneo', 'langgraph'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Software Engineer position on the OPSPREP service at EUMETSAT in Darmstadt. Maintaining and improving the software that operations engineers use to prepare procedures and databases, and troubleshooting it with them, is close to the operational environment I worked in at ESOC.",
  ESOC + r" " + THESIS + r" I built an end-to-end data pipeline with cleaning, validation and SQL aggregation, containerised with Docker, and a Python pipeline for more than 250,000 metadata entries served through a FastAPI microservice. I work mainly in Python and SQL, I learned Java and C/C++ during my degrees, and I use Git, CI/CD and Linux.",
  r"I would bring a solid software foundation, willingness to learn existing and legacy code and improve it step by step, and an understanding of how operations engineers at a European space agency work day to day.",
  r"My Java comes from university rather than professional work, and I have not used TypeScript. I have not worked with procedure management systems or the OPSPREP tools. I do not speak German.",
  END_EN + r"As an Italian and therefore EU citizen I can work in Germany without a permit, and I can relocate to Darmstadt. Thank you for your consideration.",
 ],
},
]
