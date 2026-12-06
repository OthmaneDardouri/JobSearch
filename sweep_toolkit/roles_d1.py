# -*- coding: utf-8 -*-
# 2026-09-12 direct-source batch (not from the LinkedIn sweep):
#   Bosch_PhD/   3 doctoral posts still open on jobs.bosch.de that he has NOT applied to
#   ESA_Space/   4 space-sector posts supplied by Othmane, verified against the live ads
# Each entry carries jd_body inline because these never went through jds.json.

JD_ASIC = ("PhD agentic AI software solutions to accelerate ASIC development cycles, digital design "
           "and verification, mixed-signal verification and testing. Research state-of-the-art AI "
           "platforms and tools. Analysis and integration of multi-modal sources: XML register maps, "
           "VHDL code files, Python test descriptions, converting into machine readable formats such "
           "as Markdown. Automated VHDL code generation, automated test item generation for wafer "
           "testing, coverage-driven regression testing and optimization, AMS testbench generation, "
           "closed-loop evaluation and optimization of test cases. Architectural choice of scalable "
           "portable AI concepts, human in the loop versus fully automated AI agents. Integration via "
           "GIT. Scientific publications. Mandatory: fundamental experience in the use of AI tools, "
           "agent development and prompting. Strong expertise in Python scripting, general "
           "understanding in VHDL, Verilog, efficient handling of various data formats. Basic "
           "understanding of ASIC design methodologies. Proficient English, advanced German "
           "beneficial. M.Sc. electrical engineering or computer science. 3-year PhD program.")

JD_OCC = ("PhD candidate, Bosch Research Computer Vision and AI Lab Hildesheim. Develop a generic "
          "predictive occupancy model as the core representation of the driving scene, architectures "
          "capturing geometry and semantics of all objects for explicit understanding of 4D world "
          "dynamics. Research novel end-to-end E2E driving architectures based on predictive occupancy "
          "world models. Develop perception systems transforming raw sensor data into rich spatial "
          "representations and driving actions. Test models in simulation and with real-world data, "
          "publish at leading AI and robotics conferences. Excellent master's degree in Computer "
          "Science, Robotics, Artificial Intelligence or Data Science. Strong expertise in Deep "
          "Learning and Computer Vision, hands-on experience with PyTorch, proven Python programming. "
          "Experience in 3D Computer Vision, Occupancy Networks, End-to-End Driving, World Models or "
          "Sensor Fusion highly desirable. Autonomous driving datasets and simulation environments "
          "such as CARLA an advantage. Excellent English, German an advantage.")

JD_3D = ("PhD project on neural 3D scene representations including neural radiance fields, Gaussian "
         "splatting and implicit occupancy models, adapted to in-cabin perception. Detect occupant "
         "position, posture and movement. Reconstruct occupants from one to three fixed camera "
         "viewpoints. Unified representation of vehicle interior and exterior for end-to-end ADAS "
         "training and validation. 3D-aware diffusion models as learned priors. Excellent Master's "
         "degree in Computer Science. Experience in machine learning using PyTorch ideally with "
         "vision-based models and neural scene representation. Good programming skills in Python, "
         "solid foundations in computer vision and 3D geometry including camera models, projective "
         "geometry and multi-view constraints. Familiarity with NeRF, Gaussian splatting, implicit "
         "occupancy networks or depth and 3D estimation strongly preferred. Differentiable rendering "
         "or articulated human pose estimation a plus. Good English.")

JD_THALES = ("Artificial Intelligence Space Engineer, Thales, Rome. Junior to advanced. Design and "
             "develop artificial intelligence solutions for space systems. In-depth knowledge in "
             "mathematics, algorithms, experiment planning, continuous iterations and Agility. "
             "Proficiency in AI approaches: Data-driven AI, Symbolic AI or Hybrid AI. Systems "
             "analysis. Understanding of norms, laws and standards. Cybersecurity knowledge. Natural "
             "Language Processing NLP and Natural Language Understanding NLU. Machine learning "
             "expertise. Symbolic AI, ontology, semantic web capabilities. Master's degree from an "
             "engineering school, a PhD is a plus.")

JD_STARION = ("Data Processing Engineer supporting EUMETSAT in Darmstadt. C/C++ programming in Linux. "
              "PostgreSQL and/or MySQL. Software debugging, memory analysis and profiling. Git and "
              "GitLab. Bash and shell scripting. Make and CMake build tools. Operational Earth "
              "Observation data processing. Linux system operation and maintenance. Software testing, "
              "unit testing, automated testing, verification and validation. Quality Assurance and "
              "Configuration Management. Desirable: Fortran, TCP/IP and UDP/IP network programming, "
              "RPM packaging, DOORS, change management tools. Fluent in English, written and spoken.")

JD_HEDPO = ("Data Processing Operations Engineer, Darmstadt, on-site. Data processing operations. "
            "UNIX and Linux operating systems. Scripting languages Perl, Python, shell. Databases "
            "PostgreSQL. Data processing systems and processors. Configuration control. IT security, "
            "network systems, computer systems. ECSS standards preferred. Programming languages C, "
            "C++, IDL preferred. Integration and verification activities. Bachelor's or Master's "
            "degree in a relevant discipline is required. Fluency in English is mandatory, knowledge "
            "of another European language is an advantage.")

JD_HEOPS = ("Spacecraft Operations Engineer for LEO and/or GEO satellites, Darmstadt, at EUMETSAT "
            "premises. Spacecraft operations on LEO and GEO platforms. Operations preparation and "
            "validation. Performance monitoring and anomaly analysis. Ground segment facility "
            "operation and development. SCOS 2000 proficiency. APEX tool experience, LEOP and "
            "commissioning background valued. Technical problem solving. University degree or "
            "equivalent in experience in a relevant discipline. Applicants must be a citizen of a "
            "European Union state or eligible to obtain a work permit for Germany.")

ROLES = [
# ---------------------------------------------------------------- Bosch doctoral
{
 'folder': 'Bosch_PhD/01_Bosch_PhDAgenticAIforASICDevelopment_Dresden_DE',
 'co_slug': 'Bosch', 'role_slug': 'PhDAgenticAIforASICDevelopment', 'lang': 'en',
 'jd_body': JD_ASIC,
 'roleline': 'Doctoral Candidate, Agentic AI',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['rag', 'research', 'comm', 'metrics', 'lead'],
 'projects': ['langgraph', 'hpc_llm', 'vlqa', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on Agentic AI for ASIC Development Acceleration in Dresden, reference REF292240Q. You list fundamental experience in AI tools, agent development and prompting as mandatory, and that is the part of the field I have actually built in. What attracts me is that the project is not about demonstrating an agent, it is about putting one inside a real development flow where a wrong answer has a measurable cost, which is a much harder and more interesting problem.",
  r"I have built agentic systems end to end. In a multi-agent project on LangChain and LangGraph I implemented planning, tool use, memory, tracing and quality monitoring, so I have dealt with the parts that decide whether an agent is usable rather than merely impressive: how it recovers, and how you observe what it did. At the European Space Agency I built a retrieval-augmented generation (RAG) pipeline over technical documentation, doing the chunking, embeddings and vector indexing, and evaluating retrieval quality separately from answer quality. That is close to what you describe as converting XML register maps, VHDL files and Python test descriptions into machine-readable form: the difficulty is the heterogeneous source material and knowing whether the retrieval step is what failed. On the Leonardo supercomputer at Cineca I worked on large language model inference efficiency through quantization and model routing, which is the human-in-the-loop versus fully-automated trade-off you raise, expressed as cost. Python is my primary language and I use Git daily.",
  r"I should be straightforward about where I do not meet the profile. I have no VHDL and no Verilog. I have no background in ASIC design methodology, digital or mixed-signal verification, or wafer testing, and no semiconductor experience of any kind, so the whole application domain would be new to me and I would be learning it from the beginning. I also have no peer-reviewed publications. My C and C++ come from my degree and are not production-grade. I do not speak German, though I understand it is beneficial rather than required here.",
  r"I hold a master's degree in Artificial Intelligence from the University of Bologna with 110/110 cum laude, following a Computer Science degree in Florence with the same result. Both are complete. I am an Italian and therefore EU citizen, so I need no work permit for Germany, and I am willing to relocate to Dresden. Two academic referees have already written for me and their letters are available immediately: Professor Michele Lombardi of the University of Bologna, who advised my master's thesis, and Professor Michele Boreale of the University of Florence, who supervised my bachelor's project. Thank you for your consideration.",
 ],
},
{
 'folder': 'Bosch_PhD/02_Bosch_PhDPredictiveOccupancyWorldModels_Hildesheim_DE',
 'co_slug': 'Bosch', 'role_slug': 'PhDPredictiveOccupancyWorldModels', 'lang': 'en',
 'jd_body': JD_OCC,
 'roleline': 'Doctoral Candidate, Computer Vision and Deep Learning',
 'toyota': ['cv', 'gnn', 'features', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag', 'lead'],
 'projects': ['edge', 'product_recog', 'vlqa', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on Predictive Occupancy World Models for End-to-End Autonomous Driving at the Bosch Research Computer Vision and AI Lab in Hildesheim, reference REF293064X. You ask for strong expertise in deep learning and computer vision with PyTorch and proven Python, which is the core of what I have done for the last two years, and the project itself sits on the question I find most interesting in perception: whether a single learned representation can carry both geometry and semantics well enough to be acted on directly.",
  r"My computer vision work has been industrial rather than academic. At Toyota Motor Europe I worked on computer vision for production quality inspection and on spot weld inspection, where the failure cases are subtle and the cost of a false negative is real. In a separate project I took a compact vision model for defect detection onto constrained hardware through ONNX export and quantization, benchmarking latency, memory and accuracy against each other, which taught me what a perception model costs when it has to run on a device rather than a workstation. Also at Toyota I evaluated graph neural network (GNN) architectures as surrogate models predicting structural values directly on car mesh geometry, and engineered rotation-invariant per-node features so the models respected the physics rather than the coordinate frame. That is the closest I have come to reasoning about learned representations of 3D structure, and it is genuinely automotive. At the European Space Agency I raised anomaly detection precision on live spacecraft telemetry from 94.3 percent to 98.1 percent while cutting false alarms by 22 percent. PyTorch is my main framework.",
  r"The gaps are specific and I would rather name them. I have not worked on 3D computer vision, occupancy networks, world models, end-to-end driving or sensor fusion. You list these as highly desirable rather than required, but I want to be clear that I would be starting each of them from scratch. I have never used CARLA or any autonomous driving dataset, and I have no automotive perception experience beyond the Toyota work described above, which was inspection rather than driving. I have no peer-reviewed publications, and the role expects publication at leading conferences. I do not speak German.",
  r"I hold a completed master's degree in Artificial Intelligence from the University of Bologna, 110/110 cum laude, after Computer Science in Florence with the same result, which I believe meets the excellent master's degree you require. I am an Italian and therefore EU citizen and need no permit for Germany. I am willing to relocate to Hildesheim. Two academic referees have already provided written letters: Professor Michele Lombardi of the University of Bologna, who advised my master's thesis on industrial anomaly detection, and Professor Michele Boreale of the University of Florence. Both can be contacted directly and I can send their letters with the application. Thank you for your consideration.",
 ],
},
{
 'folder': 'Bosch_PhD/03_Bosch_PhDNeural3DSceneRepresentations_Hildesheim_DE',
 'co_slug': 'Bosch', 'role_slug': 'PhDNeural3DSceneRepresentations', 'lang': 'en',
 'jd_body': JD_3D,
 'roleline': 'Doctoral Candidate, Computer Vision',
 'toyota': ['gnn', 'cv', 'features', 'spotweld'],
 'esa': ['research', 'comm', 'metrics', 'rag', 'lead'],
 'projects': ['edge', 'product_recog', 'vlqa', 'galileo'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the PhD position on Neural 3D Scene Representations for the Automotive Cabin in Hildesheim, reference REF290841D. The framing caught my attention: that the cabin inverts the usual reconstruction problem, with a known fixed structure and the occupants supplying all the motion, and that the known geometry can therefore be turned into supervision rather than treated as a nuisance. That is a genuinely different way to approach the problem and I would like to work on it.",
  r"I meet the machine learning and vision foundations you ask for. PyTorch is my main framework and Python my primary language. At Toyota Motor Europe I worked with geometry directly: I evaluated graph neural network (GNN) architectures as surrogate models predicting structural values on car mesh geometry using PyTorch Geometric (PyG), and engineered rotation-invariant per-node features so that the model's predictions did not depend on how the mesh happened to be oriented. Reasoning about what a representation should be invariant to, and enforcing it, is the part of that work most relevant here. I also did computer vision for production quality inspection and spot weld inspection at Toyota, and separately took a compact defect-detection vision model to constrained hardware through ONNX export and quantization, benchmarking latency, memory and accuracy. At the European Space Agency I improved anomaly detection precision on live spacecraft telemetry from 94.3 percent to 98.1 percent, cutting false alarms by 22 percent.",
  r"I want to be honest about the distance between my background and this topic, because it is real. I have not worked with neural radiance fields, Gaussian splatting, implicit or occupancy networks, or depth and 3D estimation, and you list familiarity with these as strongly preferred. I have no experience with differentiable rendering or articulated human pose estimation. My foundations in 3D geometry are the camera models, projective geometry and multi-view constraints from my degree rather than from applied work, so that is textbook knowledge, not practice: my applied computer vision has been two-dimensional. I have no publications, and I do not have experience with diffusion models. If a candidate with hands-on neural scene representation work is available, they are better matched than I am, and I would rather state that plainly.",
  r"What I would bring is a strong, completed foundation and a habit of working on problems where the model has to hold up outside a benchmark. I hold a master's degree in Artificial Intelligence from the University of Bologna with 110/110 cum laude, following Computer Science in Florence with the same result. I have good written and spoken English, I am an Italian and therefore EU citizen requiring no permit for Germany, and I am willing to relocate to Hildesheim. Two academic referees have already written for me: Professor Michele Boreale of the University of Florence, who supervised my bachelor's project on Neural Ordinary Differential Equations, a continuous-depth model family not far in spirit from the implicit representations this project builds on, and Professor Michele Lombardi of the University of Bologna, who advised my master's thesis. Their letters are ready to send. Thank you for your consideration.",
 ],
},
# ---------------------------------------------------------------- space sector
{
 'folder': 'ESA_Space/01_Thales_ArtificialIntelligenceSpaceEngineer_Rome_IT',
 'co_slug': 'Thales', 'role_slug': 'ArtificialIntelligenceSpaceEngineer', 'lang': 'en',
 'jd_body': JD_THALES,
 'roleline': 'Artificial Intelligence Engineer',
 'toyota': ['gnn', 'features', 'cv', 'spotweld'],
 'esa': ['research', 'rag', 'metrics', 'comm', 'lead'],
 'projects': ['galileo', 'langgraph', 'anomaly', 'vlqa'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Artificial Intelligence Space Engineer position in Rome. The combination is an unusually exact fit for my background: my master's thesis was an artificial intelligence project on spacecraft telemetry, and my professional experience is at the European Space Agency. I am an Italian citizen based in Italy, so Rome is where I would most like to build this work.",
  r"My thesis analysed telemetry across 31 Galileo spacecraft and surfaced anomalies that engineers at ESTEC later confirmed were real, which remains the result I am most confident about because it was validated by the people who operate the system. At the European Space Agency I built time-series anomaly detection on live operational spacecraft telemetry, raising precision from 94.3 percent to 98.1 percent and cutting false alarms by 22 percent, and I had to explain both the results and the limits of the models to operations engineers who were not machine learning specialists. On the natural language side, which you list explicitly, I built a retrieval-augmented generation (RAG) pipeline over technical documentation at ESA, covering chunking, embeddings, vector indexing and the separate evaluation of retrieval quality against answer quality, and I have built a multi-agent system on LangChain and LangGraph with planning, tool use, memory and tracing. The mathematics and algorithms you ask for are the foundation of both degrees.",
  r"On the parts of your profile I do not cover: my machine learning is data-driven, and I have not worked with symbolic artificial intelligence, ontologies or the semantic web, so the symbolic and hybrid approaches you mention would be new to me. I have no cybersecurity background. I have no experience with space norms, laws and standards such as the ECSS series, beyond what I encountered indirectly at ESA. I have no PhD, which I note you list as a plus rather than a requirement, and no peer-reviewed publications. My professional experience is about one year, gained alongside my master's.",
  r"I hold a master's degree in Artificial Intelligence from the University of Bologna with 110/110 cum laude, and a Computer Science degree from Florence with the same result. Both are complete. I am an Italian citizen, so there is no work authorisation question for this role, and I am a native Italian speaker with C1 English. Thank you for your consideration.",
 ],
},
{
 'folder': 'ESA_Space/02_Starion_DataProcessingEngineer_Darmstadt_DE',
 'co_slug': 'Starion', 'role_slug': 'DataProcessingEngineer', 'lang': 'en',
 'jd_body': JD_STARION,
 'roleline': 'Data Processing Engineer',
 'toyota': ['features', 'gnn', 'cv', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag', 'lead'],
 'projects': ['galileo', 'anomaly', 'hpc_llm', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Processing Engineer position supporting EUMETSAT in Darmstadt, closing 28 September. I have worked in Darmstadt in the ground segment environment already: my time with the European Space Agency was on operational spacecraft telemetry, so the setting, the pace and the consequences of getting a processing chain wrong are familiar to me rather than abstract.",
  r"At the European Space Agency I built time-series anomaly detection on live operational spacecraft telemetry and raised precision from 94.3 percent to 98.1 percent while cutting false alarms by 22 percent, and I presented the results and the limits of the models to operations engineers who were not specialists. My master's thesis processed telemetry across 31 Galileo spacecraft and surfaced anomalies that ESTEC engineers later confirmed were genuine. I work in Linux daily and have used high performance computing schedulers on the Leonardo supercomputer at Cineca, where I ran distributed GPU workloads and had to care about how a job actually behaves on shared infrastructure. I use Git and GitLab daily and have built continuous integration pipelines, and I have written the automated tests and validation around a model rather than treating them as an afterthought. I have SQL and have worked with relational and vector databases.",
  r"I need to be direct about the core requirement, because it is the one that matters most for this role. You ask for C and C++ programming in Linux. My C and C++ come from my degree and are not production-grade: my professional work has been in Python. I have not worked on operational Earth Observation data processing, and I do not know the specific product chains. My PostgreSQL and MySQL experience is ordinary application-level use, not the depth of a data processing system. I have no Fortran, no TCP/IP or UDP/IP network programming, no RPM packaging and no DOORS. If production C and C++ from day one is the hard requirement, I am not the strongest candidate you will see, and I would rather say that now than have it emerge later.",
  r"What I would bring is a genuine ground-segment background, strong Linux and Python, and a record of being careful with operational data that other people depend on. I hold a completed master's degree in Artificial Intelligence from the University of Bologna with 110/110 cum laude, after Computer Science in Florence with the same result. I am fluent in English, I am an Italian and therefore EU citizen requiring no work permit for Germany, and I already know Darmstadt. Thank you for your consideration.",
 ],
},
{
 'folder': 'ESA_Space/03_CSGroupHESpace_DataProcessingOperationsEngineer_Darmstadt_DE',
 'co_slug': 'CSGroupHESpace', 'role_slug': 'DataProcessingOperationsEngineer', 'lang': 'en',
 'jd_body': JD_HEDPO,
 'roleline': 'Data Processing Operations Engineer',
 'toyota': ['features', 'cv', 'gnn', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag', 'lead'],
 'projects': ['galileo', 'anomaly', 'hpc_llm', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Data Processing Operations Engineer position in Darmstadt, reference 26157. I have worked in the Darmstadt ground segment environment before, at the European Space Agency on live operational spacecraft telemetry, so I know what it means for a processing chain to be something people are actively depending on rather than a development artefact.",
  r"At the European Space Agency I built time-series anomaly detection on operational spacecraft telemetry, raising precision from 94.3 percent to 98.1 percent and cutting false alarms by 22 percent, and a large part of that work was reporting anomalies clearly to operations engineers who were not machine learning specialists. My master's thesis processed telemetry across 31 Galileo spacecraft and surfaced anomalies ESTEC engineers later confirmed were real. On the systems side, I work in UNIX and Linux daily, Python is my primary language and I am comfortable in shell, and I used high performance computing schedulers on the Leonardo supercomputer at Cineca for distributed GPU workloads. I have used PostgreSQL and other databases, I use Git and GitLab with continuous integration, and in an industrial anomaly detection project I built the monitoring and drift detection layers that tell you when a deployed system has quietly stopped behaving.",
  r"The honest gaps: I have no Perl. I have not worked on operational Earth Observation data processing or with the specific processors and product levels involved, and I have no IDL. My C and C++ are from my degree rather than production work. I have no experience with ECSS standards or with formal configuration control in a space project, and I have not held an operations role, so the operations discipline itself would be new to me. My professional experience is roughly one year, gained alongside my master's degree.",
  r"I hold a completed master's degree in Artificial Intelligence from the University of Bologna with 110/110 cum laude, following Computer Science in Florence with the same result, which meets the degree requirement. English is fluent. I am an Italian and therefore EU citizen and need no work permit for Germany, and I already know Darmstadt. I am aware the application window closes on 15 September and I am ready to submit immediately. Thank you for your consideration.",
 ],
},
{
 'folder': 'ESA_Space/04_CSGroupHESpace_SpacecraftOperationsEngineer_Darmstadt_DE',
 'co_slug': 'CSGroupHESpace', 'role_slug': 'SpacecraftOperationsEngineer', 'lang': 'en',
 'jd_body': JD_HEOPS,
 'roleline': 'AI Engineer, Spacecraft Telemetry and Anomaly Analysis',
 'toyota': ['features', 'cv', 'gnn', 'spotweld'],
 'esa': ['research', 'metrics', 'comm', 'rag', 'lead'],
 'projects': ['galileo', 'anomaly', 'hpc_llm', 'edge'],
 'salutation': EN_HI, 'signoff': EN_BYE,
 'letter': [
  r"I am applying for the Spacecraft Operations Engineer position for LEO and GEO satellites in Darmstadt, reference 26130. I should say at the outset that I am not a spacecraft operations engineer by training. I am applying because one specific line of your profile, performance monitoring and anomaly analysis, describes precisely what I did at the European Space Agency, and because I already know the Darmstadt ground segment environment.",
  r"At the European Space Agency I worked on live operational spacecraft telemetry, building time-series anomaly detection that raised precision from 94.3 percent to 98.1 percent and cut false alarms by 22 percent. False alarm rate was the point: an anomaly detector that cries wolf is worse than useless to a team on console, and reducing that while improving sensitivity was the whole engineering problem. My master's thesis analysed telemetry across 31 Galileo spacecraft and surfaced anomalies that ESTEC engineers subsequently confirmed were real, which is the closest thing I have to evidence that my anomaly analysis holds up against operational reality. A large part of the ESA role was communicating findings and model limitations to operations engineers who were not machine learning specialists. I work in Linux daily and Python is my primary language.",
  r"I must be equally clear about what I have not done, because it is most of the mandatory profile. I have never performed spacecraft operations. I have no experience with SCOS 2000, no LEOP or commissioning background, no APEX, and I have not prepared or validated operational procedures. I have not worked shifts or an on-call rota for a live mission. My contribution to the spacecraft world has been analytical, sitting alongside operations rather than inside it. If you need someone who can take a console position with limited training, I am not that person, and I would rather be honest about it than waste your time. What I could offer is genuine telemetry and anomaly-analysis depth, a strong engineering foundation, and familiarity with the environment.",
  r"I hold a completed master's degree in Artificial Intelligence from the University of Bologna with 110/110 cum laude, after Computer Science in Florence with the same result, which meets the university degree requirement. I am an Italian and therefore European Union citizen, so I satisfy the work permit condition stated in your advertisement without needing sponsorship. English is fluent. Thank you for your consideration.",
 ],
},
]
