# -*- coding: utf-8 -*-
# 7h sweep, 2026-10-11 (second pass). NTT DATA recovered from title-screen drops.
REFS_EN = (r"My referees are Prof. Michele Lombardi (University of Bologna), who supervised my Master's thesis, "
           r"and Prof. Michele Boreale (University of Florence), who supervised my Bachelor's project on Neural ODEs.")
ROLES = [
{
 'folder': '04_Volkswagen_PhDAgenticAIProcessDesign_Wolfsburg_DE',
 'co_slug': 'VolkswagenPhD', 'role_slug': 'PhDAgenticAIProcessDesign', 'lang': 'en',
 'jd_id': '4477254508',
 'roleline': 'PhD Candidate - Agentic AI for Process Design in Automotive Production',
 'toyota': ['features', 'spotweld', 'gnn', 'cv'],
 'esa': ['rag', 'research', 'metrics', 'comm'],
 'projects': ['langgraph', 'hpc_llm', 'gptneo', 'anomaly'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on Agentic AI Process Design in Automotive Production in Volkswagen Group's Corporate Industrial Engineering, within the IPCEI-AI project. Generating feasible assembly process steps from product and planning data with agentic workflows joins my LLM agent work with my automotive experience at Toyota.",
  r"I built a LangGraph agent with tool calling, retries, fallbacks and tracing, served with FastAPI and Docker. At the European Space Agency I built RAG workflows over technical engineering documents that cut reporting time by 70 percent, used by operations engineers. On the Leonardo supercomputer at Cineca I studied multi-step reasoning and planning in large language models, and at Toyota Motor Europe I worked on structural simulation preparation for car components.",
  r"I can bring experience in evaluating agent outputs against references, which fits the goal of scoring generated process plans against expert plans on quality, completeness, sequence and explainability, and helps industrial users trust the prototypes.",
  r"I have not used LangChain DeepAgents specifically or worked on assembly process planning, I do not speak German, and I have no publications yet.",
  r"I completed my MSc in Artificial Intelligence at the University of Bologna in July 2026, 110/110 with honours. " + REFS_EN + r" I am an Italian and therefore EU citizen. Thank you for your consideration.",
 ],
},
{
 'folder': '05_NTTDATA_NewGraduateITSTEM_Bologna_IT',
 'co_slug': 'NTTDATA', 'role_slug': 'NewGraduateITSTEM', 'lang': 'it',
 'jd_id': '4255722735',
 'roleline': 'Neolaureato IT - AI e Software Engineering',
 'toyota': ['features', 'spotweld', 'gnn', 'cv'],
 'esa': ['rag', 'comm', 'metrics', 'research'],
 'projects': ['langgraph', 'gptneo', 'anomaly', 'galileo'],
 'salutation': IT_HI, 'signoff': IT_BYE,
 'letter': [
  r"Mi candido per il percorso New Graduate Information Technology/STEM di NTT DATA a Bologna. Iniziare la carriera in team strutturati su progetti di sviluppo applicativo, data engineering e cloud, con formazione continua, e il contesto che cerco.",
  r"All'Agenzia Spaziale Europea ho sviluppato workflow RAG su documenti tecnici che hanno ridotto del 70 percento i tempi di reportistica dei team operativi, e modelli di anomaly detection che hanno portato la precisione dal 94,3 al 98,1 percento. Ho realizzato un agente LangGraph con tool calling e tracing, servito con FastAPI e Docker, e uso ogni giorno Python, SQL e Git.",
  r"Posso contribuire da subito a progetti che coinvolgono dati e intelligenza artificiale, e alla scrittura di test e documentazione, mentre imparo gli strumenti e le metodologie dei vostri clienti.",
  r"Non ho lavorato in consulenza IT ne su progetti mobile o di cybersecurity.",
  r"Ho conseguito a luglio 2026 la Laurea Magistrale in Artificial Intelligence all'Universita di Bologna con 110/110 e lode. Sono cittadino italiano e disponibile per Bologna. Grazie per la considerazione.",
 ],
},
]
