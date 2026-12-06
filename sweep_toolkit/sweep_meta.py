# -*- coding: utf-8 -*-
"""Per-role notes for the LinkedIn 24h sweep of 2026-09-12: why each role was
accepted, and the work-authorisation position. Keyed by folder number."""

EU = {'IT', 'CH', 'DE', 'AT', 'SE'}
AUTH = {
    'UK': 'Visa sponsorship needed',
    'SG': 'Employment Pass needed',
    'CA': 'Work permit needed',
}
AUTH_EU = 'EU citizen, none needed'

NOTES = {
 1: 'Advert asks for new graduates or up to 2 years, MSc STEM, and names LLMs, AI agents, chatbots, RAG and MLOps. Closest match in the batch, and in Italian.',
 2: 'Salary band explicitly quoted for candidates with no experience. Asks for ML, NLP and computer vision with PyTorch/TensorFlow/Keras.',
 3: 'Junior title, 1 year minimum, and "curiosity about LLM-based extraction is mandatory". Gap is production orchestrators and deep SQL.',
 4: 'Entry level, 1 year. AI product engineering at an AI-first consultancy, in his home city.',
 5: 'Entry level. Advanced modelling role; his telemetry and Galileo thesis are the strongest quantitative evidence he has.',
 6: 'Neural retrieval and agentic systems are the stated ground, which is exactly his RAG and LangGraph work. No years bar, Zurich office, EU citizen.',
 7: 'Names Langfuse explicitly, which he has used. Junior title, ships ML end to end, LLM-based and agentic work. Kubernetes only nice-to-have.',
 8: 'LangChain, LangGraph, LlamaIndex and RAG are required and he has all of them. React and Next.js are a genuine gap, disclosed in the letter.',
 9: 'DOCTORAL. 4 years, EUR 3,776.10/month paid 14 times, full-time. Asks for an MSc, and lists his VLQA and efficiency work as advantageous. Robotics and ROS are the honest gap.',
 10: 'Names MCP, agent orchestration, LLM evaluation and cost optimisation. Contract and tagged mid-senior, which is above his experience line.',
 11: 'Vector-native, lean, rigorous evaluation: three of four stated qualities are his actual habits. FAISS specifically is new.',
 12: 'Wants ML in a scientific environment across physics and engineering, which is what both his roles were. Asks 2+ years and he has about 1.',
 13: 'ML at scale and programmatic LLM querying. LLM post-training is a stated must-have he does not have.',
 14: 'LLM APIs, agents, RAG and workflow automation, with explicit emphasis on judging where AI does not belong. No years bar.',
 15: 'Williams F1. ML pipelines for simulation and surrogate modelling on vehicle performance: his Toyota GNN-on-mesh work is the nearest possible analogue.',
 16: 'Graduate scheme, bachelor-level bar, and asks for structured prompt improvement plus LLM and agent interest. Power BI is the gap.',
 17: 'Turning messy documents into something agents can reason over, with quality and lineage standards. His RAG pipeline is the direct precedent.',
 18: 'Forecasting on time series with end-to-end ownership. Commercial and consumer modelling is the real gap and the letter says so.',
 19: 'Junior, SQL plus Python with pandas, real-world data validation and communicating to non-technical audiences. Lower ceiling than his profile.',
 20: 'Smart inspection with edge devices: his Toyota inspection work plus the ONNX and quantization project map onto it almost line for line.',
 21: 'Advert offers a Master plus 1 year route, and asks for industrial computer vision inspection. He meets the stated minimum exactly.',
 22: 'States "finance experience is not required" and asks for at least 1 year of ML and deep learning research in any domain. He has exactly that.',
 23: 'Associate level, generative AI prototypes, prompt design and reviewing AI output before production. Insurance domain and React are gaps.',
}

TOP = {1, 6, 7, 9, 11, 15, 20, 21, 22}
