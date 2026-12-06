# -*- coding: utf-8 -*-
# 2026-11-09: ESA vacancies (jobs.esa.int), built ahead of the LinkedIn sweep because of the deadline.
import io
_JPP = io.open(r"C:\Users\othma\Documents\JobSearching\pm_esa\jpp_ops.txt", encoding='utf-8').read()
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
ROLES = [
{
 'folder': '01_ESA_JuniorProfessionalResilientSecureGroundOps_Darmstadt_DE',
 'co_slug': 'ESA', 'role_slug': 'JuniorProfessionalGroundOperations', 'lang': 'en',
 'jd_id': 'esa-1409745033', 'jd_body': _JPP,
 'jd_title': 'Junior Professional in Resilient and Secure Ground Operations Services',
 'roleline': 'Ground Operations and Reliability Engineer',
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['lead', 'metrics', 'rag', 'comm'],
 'projects': ['galileo', 'hpc_llm', 'anomaly', 'langgraph'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Junior Professional post in Resilient and Secure Ground Operations Services at ESOC, closing on 12 November 2026. I worked at ESOC from February to July 2025 on AI for operational spacecraft telemetry, and helping make the ground operations services that missions and external customers rely on more dependable and quicker to recover is work I would be proud to do at ESA.",
  r"At ESOC I designed and evaluated anomaly detection and RAG workflows in live systems, cutting reporting time by 70 percent, and raised anomaly detection precision from 94.3 to 98.1 percent while reducing false alarms by 22 percent. I led a team of interns on a Prognostics and Health Management system, defining the requirements for remaining useful life estimation, fault classification and root cause analysis. My MSc thesis was a semi-supervised autoencoder on five years of telemetry from 31 Galileo satellites, reaching a mean F1 of 0.94 and flagging anomalies that ESTEC engineers later confirmed. I built monitoring and drift detection layers for a deployed model, added tracing, latency tracking and quality monitoring to agent workflows, and automated experiment orchestration and log collection on the distributed GPU infrastructure of the Leonardo supercomputer. I work on Linux with Python, Docker, Git and CI/CD.",
  r"I would bring a monitoring and incident-analysis mindset, the habit of automating repetitive manual work, clear version-controlled documentation, and first-hand knowledge of how operations teams at ESOC work.",
  r"I have not worked in cybersecurity or as a site reliability engineer, I have not used configuration management tools such as Ansible, and I have no hands-on experience with TT\&C standards or ground station equipment.",
  END_EN + r"As an Italian national I am eligible for ESA posts, I can relocate to Darmstadt, and I welcome the developmental assignments at other ESA establishments. Thank you for your consideration.",
 ],
},
]
