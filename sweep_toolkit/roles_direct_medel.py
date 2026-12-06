# -*- coding: utf-8 -*-
# 2026-09-14, Othmane asked for this one specifically after I had rejected it during
# the sweep read (core role is test-automation engineering, LLM/agents is one bullet
# among several, not the job's substance). jd_id already in jds.json from the sweep.
ROLES = [
{
 'folder': 'LinkedIn/25_MEDEL_AIQualityAutomationEngineer_Innsbruck_AT',
 'co_slug': 'MEDEL', 'role_slug': 'AIQualityAutomationEngineer', 'lang': 'en',
 'jd_id': '4460189745',
 'roleline': 'AI Quality Automation Engineer',
 'toyota': ['cv', 'gnn', 'features', 'spotweld'],
 'esa': ['rag', 'metrics', 'research', 'comm', 'lead'],
 'projects': ['langgraph', 'anomaly', 'edge', 'hpc_llm'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Quality Automation Engineer position in Innsbruck. What drew me specifically is the framing of building tools and agents that generate and execute tests, inspect behaviour, analyse failures and highlight release risks, rather than writing individual test cases by hand. That is closer to agent engineering than to traditional QA, and it is the part of the role I can speak to with real evidence.",
  r"I have built a multi-agent system with LangChain and LangGraph covering planning, tool use and memory, and I added tracing and quality monitoring deliberately so I could inspect what the agent had actually done and diagnose a failure rather than guess at it, which is the same discipline your automation needs applied to release risk instead of agent behaviour. At the European Space Agency I built evaluation into two systems rather than bolting it on afterwards: a retrieval-augmented generation (RAG) pipeline where I measured retrieval quality separately from answer quality so I knew which stage was actually failing, and an anomaly detection system where I raised precision from 94.3 percent to 98.1 percent while cutting false alarms by 22 percent, work that only counted because the evaluation was honest about both kinds of error. In a separate project I quantized and benchmarked a vision model across configurations, measuring the real trade-offs rather than assuming them. Python is my primary language, and I use CI/CD and Git as normal practice.",
  r"I have to be direct about the stack, because it is central to the role rather than a detail. I have not applied C#/.NET or Dart/Flutter professionally, and I have not built REST or gRPC API test automation, contract testing or mobile app testing infrastructure; my testing habits are around my own Python code and data pipelines, not a dedicated automation framework serving other engineers across a mixed stack. That is a real gap against your profile, and I would rather name it plainly than let it surface in a first technical conversation.",
  r"I hold an MSc in Artificial Intelligence from the University of Bologna, 110/110 with honours, after a BSc in Computer Science in Florence with the same result. I am an Italian and therefore EU citizen, so no work permit is required, and I am willing to relocate to Innsbruck. Thank you for your consideration.",
 ],
},
]
