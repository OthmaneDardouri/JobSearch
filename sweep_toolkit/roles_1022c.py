# -*- coding: utf-8 -*-
# 24h sweep 2026-10-22, run 3 (night).
def eu(country, city):
    return r"As an Italian and therefore EU citizen I can work in %s without a permit, and I can relocate to %s. Thank you for your consideration." % (country, city)
END_EN = r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. "
ROLES = [
{
 'folder': '19_Ericsson_AIResearcher6GRadioNetworks_Kista_SE',
 'co_slug': 'EricssonResearch', 'role_slug': 'AIResearcher', 'lang': 'en',
 'jd_id': '4481378531',
 'roleline': 'AI Researcher',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'lead', 'comm'],
 'projects': ['galileo', 'transformer_music', 'hpc_llm', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the AI Researcher position at Ericsson Research in Kista, closing on 5 November 2026. Researching, designing and evaluating AI for future radio access networks and autonomous, large-scale telecom networks, as an early-career researcher next to experienced mentors, is the kind of research role I am looking for.",
  r"At the European Space Agency I did applied research on AI for operational spacecraft telemetry, and my MSc thesis built a semi-supervised autoencoder on five years of data from 31 Galileo satellites, reaching a mean per-satellite F1 of 0.94 and flagging anomalies that ESTEC engineers later confirmed. I raised anomaly detection precision from 94.3 to 98.1 percent and cut false alarms by 22 percent. At Toyota Motor Europe I evaluated graph neural networks, and I trained a Transformer with ablation studies that beat LSTM and GRU baselines by 18 percent. I ran LLM experiments on the Leonardo supercomputer at Cineca. I work in Python and PyTorch.",
  r"I would bring deep learning, graph-based methods and careful evaluation of models on real operational data, and I can explain AI concepts clearly to specialists from other fields such as radio and hardware.",
  r"I have not worked on telecommunications, radio access networks or signal processing, I have not used reinforcement learning professionally, and I have no publications or patents yet. I do not speak Swedish.",
  END_EN + eu('Sweden', 'Stockholm'),
 ],
},
]
