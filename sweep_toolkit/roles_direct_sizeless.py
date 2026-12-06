# -*- coding: utf-8 -*-
# 2026-09-14, direct application supplied by Othmane (pasted JD, no LinkedIn job id).
# sizeless: construction/utilities reality-capture startup out of ETH Zurich and MIT,
# turning phone video of open trenches into 3D models + CAD/BIM/GIS documentation.

JD_SIZELESS = (
    "AI Engineer, sizeless, Zurich, Switzerland. On-site, full-time. sizeless is building "
    "the data layer for the infrastructure under our streets. A construction crew films an "
    "open trench with a phone, and our system turns that recording into a 3D model, "
    "recognises what is in the ground, and produces the documentation the industry needs, "
    "CAD, BIM, GIS and quantities, in a fraction of the time it takes today. It is a real "
    "problem with real customers: construction and utilities still document reality by "
    "hand, and almost nothing about that process has changed in decades. We are a small "
    "technical team, founded out of ETH Zurich and MIT, and we are looking for engineers "
    "who want to work on frontier AI in a domain where it has barely arrived. Tasks: build "
    "and improve the agents that turn captured reality into finished documentation; work on "
    "the perception and semantic layer that recognises components and structures in 3D; "
    "build the evaluation and verification that tells us when the system is right, and when "
    "it is not; scale the pipelines behind it, video, point clouds, large documents, and a "
    "lot of compute. Requirements: solid engineering fundamentals and strong Python; "
    "hands-on experience with LLMs, agents and the tooling around them; real leverage from "
    "AI-assisted development, whatever your setup; ownership, you take problems personally "
    "and see them through; full working proficiency in English, German is a plus, not a "
    "requirement.")

ROLES = [
{
 'folder': 'Direct/01_sizeless_AIEngineer_Zurich_CH',
 'co_slug': 'sizeless', 'role_slug': 'AIEngineer', 'lang': 'en',
 'jd_body': JD_SIZELESS,
 'jd_title': 'AI Engineer',
 'roleline': 'AI Engineer',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['rag', 'research', 'metrics', 'comm', 'lead'],
 'projects': ['langgraph', 'vlqa', 'hpc_llm', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Engineer position at sizeless in Zurich. Turning a phone recording of an open trench into a 3D model, recognising what is buried in it, and producing CAD, BIM and GIS documentation automatically is a genuinely hard multi-stage problem, and it happens to sit across the exact three areas I have worked in: 3D geometric machine learning, perception, and agentic systems that have to be trustworthy rather than merely impressive.",
  r"On the perception and semantic layer: at Toyota Motor Europe I evaluated graph neural network (GNN) architectures as surrogate models predicting structural values directly on car mesh geometry, and engineered rotation-invariant per-node geometric features, dihedral angle, neighbouring triangle area, so the model reasoned about the 3D structure itself rather than an arbitrary coordinate frame. That is the same category of problem as recognising components and structures in a reconstructed 3D scene. I also built a vision-language pipeline for industrial inspection using CLIP and BLIP-2, with cross-modal retrieval reaching 89 percent top-1 accuracy and grounded visual explanations, which is close to what your semantic layer needs to do: connect what the system sees to what it can say about it. On agents: I built a multi-agent system with LangChain and LangGraph covering planning, tool use, memory and tracing, with quality monitoring so failures were diagnosable rather than silent, which is what building agents that turn captured reality into finished documentation actually requires once a demo has to become a product. On evaluation and scale: at the European Space Agency I built and evaluated RAG-based workflows and anomaly detection systems that cut reporting time by 70 percent, and separately raised anomaly detection precision from 94.3 percent to 98.1 percent while cutting false alarms 22 percent, which is the same discipline as knowing when a system is right and when it is not. On the Leonardo supercomputer at Cineca I orchestrated distributed GPU experiments and applied quantization and model routing to cut inference cost, the kind of pipeline engineering a lot of compute over video and point clouds will need. Python is my primary language, and I use AI-assisted development daily as part of how I build.",
  r"I want to be direct about where my professional experience does not yet cover this domain. I have not applied point clouds, photogrammetry, SLAM or neural 3D reconstruction methods such as NeRF or Gaussian splatting professionally, and I have not produced CAD, BIM or GIS deliverables, or worked in the construction and utilities industry, in a professional capacity. My professional 3D work at Toyota Motor Europe has been on mesh-based structural prediction, which is geometrically adjacent but not the same pipeline as reconstructing a scene from video.",
  r"I hold a master's degree in Artificial Intelligence from the University of Bologna, 110/110 cum laude, after a bachelor's in Computer Science in Florence with the same result, both complete. I have full working proficiency in English and no German, which the posting lists as a plus rather than a requirement. I am an Italian and therefore EU citizen, so no work permit is needed for Switzerland, and I am available to work on-site in Zurich. Thank you for your consideration.",
 ],
},
]
