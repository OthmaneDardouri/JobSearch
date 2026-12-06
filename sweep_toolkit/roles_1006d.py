# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-06 (fourth pass).
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '19_Siemens_PhDLLMInferenceIndustrialEdge_Garching_DE',
 'co_slug': 'SiemensEdgeLLM', 'role_slug': 'PhDLLMInferenceEdge', 'lang': 'en',
 'jd_id': '4474987193',
 'roleline': 'PhD Candidate - Optimization of LLM / FM Inference in Industrial Edge Networks',
 'toyota': ['spotweld', 'gnn', 'features', 'cv'],
 'esa': ['research', 'metrics', 'rag', 'comm'],
 'projects': ['hpc_llm', 'edge', 'langgraph', 'transformer_music'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD thesis position on optimizing LLM and foundation model inference in industrial edge networks at Siemens in Garching. Splitting models across heterogeneous, memory-limited devices while keeping communication overhead low is a problem that sits exactly between my two main areas of work: LLM efficiency and edge deployment.",
  r"On the Leonardo supercomputer at Cineca I ran LLM experiments on distributed GPUs and used quantization and model routing to reduce inference cost. I trained a compact vision model and optimized it for edge deployment with ONNX export and quantization, benchmarking latency, memory and accuracy. At Toyota Motor Europe I worked in an industrial manufacturing setting, and at the European Space Agency I took ML systems into live operational use.",
  r"I can start quickly on the experimental side: profiling models on real edge hardware, building the benchmarking setup for partitioning and compression strategies, and making results reproducible. That gives the thesis a solid measurement base before the scheduling and partitioning methods are designed.",
  r"I have not applied pipeline or tensor parallelism to edge clusters yet, my C++ is weaker than my Python, and I have no publications.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen. Thank you for your consideration.",
 ],
},
]
