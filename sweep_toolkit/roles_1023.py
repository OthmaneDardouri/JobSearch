# -*- coding: utf-8 -*-
# 2026-10-23, single link from the user (Roche pRED internship, Basel).
import io, json, os
_JD = json.load(io.open(os.path.join(r"C:\Users\othma\Documents\JobSearching\sweep_toolkit", 'jd_4482715336.json'), encoding='utf-8'))
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
# Roche asks for a CV section with 2-3 sentences on relevant skills plus example bullets.
ROCHE_SKILLS = (
 r"AI engineer who connects large language models to external tools and software: tool-calling agents with retries and memory, "
 r"retrieval pipelines and structured outputs, built in Python with FastAPI, Docker and Git. "
 r"I test what I build with clear metrics and failure analysis, and I am used to working with engineers and scientists from other fields."
 r"\begin{itemize}[leftmargin=0.2in, label=$\vcenter{\hbox{\tiny$\bullet$}}$, itemsep=0pt, topsep=2pt]"
 r"\item \textbf{LLMs connected to tools:} built an agentic assistant with LangGraph (tool use, retries, memory across turns) and shipped a multi-step AI workflow with structured outputs behind FastAPI."
 r"\item \textbf{Planning and tool use under constraints:} on the Leonardo supercomputer at Cineca, designed reasoning setups with tool-use patterns and integrated external tools and simulated environments to test structured tasks and changing inputs."
 r"\item \textbf{Testing reliability:} added tracing, latency tracking and quality monitoring to agent workflows; at ESA raised anomaly detection precision from 94.3\% to 98.1\% and cut false alarms by 22\%."
 r"\item \textbf{Working with domain experts:} at ESA, built AI for spacecraft operations with engineers and communicated results through presentations and technical documentation; ESTEC engineers confirmed anomalies my thesis model found."
 r"\end{itemize}"
)
ROLES = [
{
 'folder': '01_Roche_InternshipAILaboratoryAutomation_Basel_CH',
 'co_slug': 'Roche', 'role_slug': 'AILaboratoryAutomation', 'lang': 'en',
 'jd_id': '4482715336', 'jd_body': _JD['body'], 'jd_title': _JD['title'],
 'roleline': 'AI Engineer - LLM Agents and Tool Integration',
 'summary_head': 'Relevant Skills',
 'summary': ROCHE_SKILLS,
 'toyota': ['spotweld', 'cv', 'features', 'gnn'],
 'esa': ['rag', 'metrics', 'research', 'comm'],
 'projects': ['langgraph', 'prod_ai', 'hpc_llm', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Internship in AI for Laboratory Automation in the tDMPK/PD department of Roche pRED in Basel. Connecting large language models to real laboratory equipment through software interfaces, and then testing honestly where that works and where it fails, is the kind of applied AI work I want to do.",
  r"I built an agentic research assistant with LangGraph that uses tools, retries failed steps and keeps memory across turns, with tracing, latency tracking and quality monitoring, and I shipped a multi-step AI workflow with tool use and structured outputs for internal automation through FastAPI and Docker. On the Leonardo supercomputer at Cineca I designed reasoning and planning setups with tool-use patterns and integrated external tools and simulated environments to see how models handled structured tasks, constraints and changing inputs. At the European Space Agency I built RAG workflows that cut reporting time by 70 percent and raised anomaly detection precision from 94.3 to 98.1 percent while cutting false alarms by 22 percent. I work in Python with Git, FastAPI and MCP.",
  r"I can compare the existing frameworks for connecting LLMs to external software quickly, build a working proof of concept against the liquid handler's interface, and design tests that measure reliability and accuracy, including the failure cases that matter in a lab. At ESA I worked closely with spacecraft engineers, so I am used to learning a workflow from the people who run it before automating any of it.",
  r"I have not worked with laboratory instruments, liquid handling systems or laboratory automation software, I have not worked in robotics, and I have no background in drug metabolism or pharmacokinetics.",
  END_EN + r"As an Italian and therefore EU citizen I can work in Switzerland under the free movement agreement, so the confirmation required from non-EU/EFTA nationals does not apply to me, and I can relocate to Basel. Thank you for your consideration.",
 ],
},
]
