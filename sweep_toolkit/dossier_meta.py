# -*- coding: utf-8 -*-
"""Verified metadata for the 2026-09-12 direct-source batch.

Everything here was read off the live advertisement on 2026-09-12, not inferred
from a title. `verdict` records why the role was accepted, and `gaps` records what
the cover letter admits to.
"""

ACCEPTED = [
 {'folder': 'ESA_Space/01_Thales_ArtificialIntelligenceSpaceEngineer_Rome_IT',
  'role': 'Artificial Intelligence Space Engineer',
  'employer': 'Thales',
  'city': 'Rome', 'country': 'Italy',
  'deadline': 'None stated',
  'url': 'https://www.space-careers.com/job_display/295294/Artificial_Intelligence_Space_Engineer_Thales_Rome_Italy',
  'auth': 'Italian citizen, no authorisation needed',
  'rank': 1,
  'verdict': ('Best fit in the batch. A genuine AI role (machine learning, NLP/NLU, '
              'symbolic AI) explicitly advertised in the junior band, asking for a '
              "master's degree with a PhD only as a plus, in the country where he holds "
              'citizenship. His MSc thesis was an AI project on spacecraft telemetry.'),
  'gaps': ['No symbolic AI, ontology or semantic web experience',
           'No cybersecurity background',
           'No experience with space norms/standards (ECSS)',
           'No PhD and no peer-reviewed publications',
           'About one year of professional experience'],
  'apply': 'Apply via the Space-Careers listing; mention Space-Careers in the application.'},

 {'folder': 'ESA_Space/05_Starion_AIEngineer_Darmstadt_DE',
  'role': 'AI Engineer (reference 0547)',
  'employer': 'Starion Group',
  'city': 'Darmstadt', 'country': 'Germany',
  'deadline': '14 September 2026',
  'url': 'https://www.stariongroup.eu/career/ai-engineer/',
  'auth': 'EU citizen, no permit needed',
  'rank': 0,
  'verdict': ('The best space-sector match found anywhere, and it was missed on the first '
              "pass because only four of Starion's 41 live vacancies were read. The advert "
              'names RAG, GraphRAG, LLMs and the "langraph ecosystem" alongside TensorFlow '
              'and PyTorch, and lists High Performance Computing as desirable, which is his '
              'Leonardo/Cineca work. On-site in Darmstadt, where he worked at ESA/ESOC.'),
  'gaps': ['Asks a minimum of 2 years applying AI/ML to build applications; he has about 1',
           'No GraphRAG and no "vectorless" retrieval experience',
           'No ECSS or space standards knowledge',
           'No familiarity with the Exploitation Platform programme',
           'Has the HPC half of the desirable trio but not the cloud half (no AWS/GCP)',
           'No publications'],
  'apply': ('Online form on the Starion careers page, CV plus supporting documents. '
            'Recruiter: Kiri Wood. CLOSES 14 SEPTEMBER 2026.')},

 {'folder': 'ESA_Space/02_Starion_DataProcessingEngineer_Darmstadt_DE',
  'role': 'Data Processing Engineer',
  'employer': 'Starion Group (supporting EUMETSAT)',
  'city': 'Darmstadt', 'country': 'Germany',
  'deadline': '28 September 2026',
  'url': 'https://www.stariongroup.eu/career/data-processing-engineer/',
  'auth': 'EU citizen, no permit needed',
  'rank': 2,
  'verdict': ('No years-of-experience bar stated anywhere in the advertisement, English '
              'only, on-site in Darmstadt where he already worked at ESA/ESOC. The work '
              'is operational data processing rather than ML.'),
  'gaps': ['C/C++ is academic, not production, and the role is C/C++ on Linux',
           'No operational Earth Observation data processing experience',
           'PostgreSQL/MySQL only at ordinary application level',
           'No Fortran, no TCP/IP or UDP/IP network programming',
           'No RPM packaging, no DOORS'],
  'apply': 'Online form on the Starion careers page, CV plus supporting documents.'},

 {'folder': 'ESA_Space/03_CSGroupHESpace_DataProcessingOperationsEngineer_Darmstadt_DE',
  'role': 'Data Processing Operations Engineer (m/f/d) [26157]',
  'employer': 'CS GROUP, with HE Space / Sopra Steria',
  'city': 'Darmstadt', 'country': 'Germany',
  'deadline': '15 September 2026',
  'url': 'https://www.hespace.com/vacancies/data-processing-operations-engineer-mfd-26157',
  'auth': 'EU citizen, no permit needed',
  'rank': 3,
  'verdict': ('No explicit years bar. Asks for a Bachelor or Master degree, UNIX/Linux, '
              'Python and shell, PostgreSQL, all of which he has. Darmstadt, his former '
              'ESOC location.'),
  'gaps': ['No Perl and no IDL',
           'No operational Earth Observation processing or product-level experience',
           'C/C++ from degree only',
           'No ECSS standards or formal space configuration control',
           'Has never held an operations role'],
  'apply': ('SmartRecruiters portal, CV in English (Word or PDF), quote reference 26157. '
            'NOTE: the page carries TWO dates. The listing header says "Closing: March 12, '
            '2027"; the recruiter line in the body says "Application deadline: 15/09/2026". '
            'Treat 15 September as the deadline, but both fields are genuine.')},

 {'folder': 'ESA_Space/04_CSGroupHESpace_SpacecraftOperationsEngineer_Darmstadt_DE',
  'role': 'Spacecraft Operations Engineer for LEO and/or GEO satellites [26130]',
  'employer': 'CS GROUP, with HE Space / Sopra Steria',
  'city': 'Darmstadt', 'country': 'Germany',
  'deadline': '30 September 2026',
  'url': 'https://www.hespace.com/vacancies/spacecraft-operations-engineer-leo-andor-geo-satellites-26130-0',
  'auth': 'EU citizen, explicitly satisfies the stated work-permit condition',
  'rank': 4,
  'verdict': ('STRETCH, included deliberately. The advertisement names "performance '
              'monitoring and anomaly analysis", which is exactly his ESA telemetry work, '
              'and sets no years bar. But the core of the job is spacecraft operations he '
              'has never done. The cover letter says so in its first paragraph.'),
  'gaps': ['Has never performed spacecraft operations',
           'No SCOS 2000, no APEX',
           'No LEOP or commissioning background',
           'Has not prepared or validated operational procedures',
           'No shift or on-call rota experience'],
  'apply': ('Apply now button, or contact michaela.stevenson@hespace-soprasteria.com. '
            'CV in English.')},

 {'folder': 'Bosch_PhD/01_Bosch_PhDAgenticAIforASICDevelopment_Dresden_DE',
  'role': 'PhD - Agentic AI for ASIC Development Acceleration (REF292240Q)',
  'employer': 'Robert Bosch GmbH',
  'city': 'Dresden', 'country': 'Germany',
  'deadline': 'Rolling: open while advertised',
  'url': 'https://jobs.bosch.de/en/job/PhD-Agentic-AI-for-ASIC-Development-Acceleration-Dresden?id=6b2db6df-8415-4cb0-9438-28710b9032f8',
  'auth': 'EU citizen, no permit needed',
  'rank': 1,
  'doctoral': True,
  'verdict': ('Strongest of the three Bosch posts. The advertisement makes "fundamental '
              'experience in the use of AI tools, agent development and prompting" '
              'MANDATORY, and that is precisely his LangChain/LangGraph multi-agent and '
              'RAG work. German is beneficial, not required. 3-year programme.'),
  'gaps': ['No VHDL and no Verilog',
           'No ASIC design methodology, verification or wafer testing',
           'No semiconductor domain experience at all',
           'No peer-reviewed publications',
           'Does not speak German (listed as beneficial only)'],
  'apply': ('Bosch application portal only. Applications by email or post are not '
            'accepted. Submit CV and certificates.')},

 {'folder': 'Bosch_PhD/02_Bosch_PhDPredictiveOccupancyWorldModels_Hildesheim_DE',
  'role': 'PhD - Predictive Occupancy World Models for End-to-End Autonomous Driving (REF293064X)',
  'employer': 'Robert Bosch GmbH, Bosch Research Computer Vision and AI Lab',
  'city': 'Hildesheim', 'country': 'Germany',
  'deadline': 'Rolling: open while advertised',
  'url': 'https://jobs.bosch.de/en/job/PhD-Predictive-Occupancy-World-Models-for-End-to-End-Autonomous-Driving-Hildesheim?id=0682e57e-4f3c-4a79-ae8f-0bc7a4747773',
  'auth': 'EU citizen, no permit needed',
  'rank': 2,
  'doctoral': True,
  'verdict': ('Required skills are deep learning, computer vision, PyTorch and Python, '
              'all of which he genuinely has. The specialised items (3D CV, occupancy '
              'networks, world models, sensor fusion) are listed as highly desirable '
              'rather than required, so they do not bar the application.'),
  'gaps': ['No 3D computer vision, occupancy networks, world models or sensor fusion',
           'Never used CARLA or any autonomous driving dataset',
           'No automotive perception experience beyond Toyota inspection work',
           'No peer-reviewed publications, and the role expects top-tier publication',
           'Does not speak German (listed as an advantage only)'],
  'apply': 'Bosch application portal. Submit CV and certificates.'},

 {'folder': 'Bosch_PhD/03_Bosch_PhDNeural3DSceneRepresentations_Hildesheim_DE',
  'role': 'PhD - Neural 3D Scene Representations for the Automotive Cabin (REF290841D)',
  'employer': 'Robert Bosch GmbH, Bosch Research',
  'city': 'Hildesheim', 'country': 'Germany',
  'deadline': 'Rolling: open while advertised',
  'url': 'https://jobs.bosch.de/en/job/PhD-Neural-3D-Scene-Representations-for-the-Automotive-Cabin-Hildesheim?id=0290a089-61a9-45a0-a163-59c7eaf3f045',
  'auth': 'EU citizen, no permit needed',
  'rank': 3,
  'doctoral': True,
  'verdict': ('Weakest of the three but genuinely open: PyTorch and vision experience are '
              'the stated requirement, and NeRF/Gaussian splatting familiarity is only '
              '"strongly preferred". His BSc project on Neural ODEs and his Toyota work on '
              'rotation-invariant features over 3D mesh geometry are the honest points of '
              'contact.'),
  'gaps': ['No NeRF, Gaussian splatting, implicit or occupancy networks',
           'No differentiable rendering, no articulated human pose estimation',
           '3D geometry is coursework, not practice; applied CV work has been 2D',
           'No diffusion model experience',
           'No publications'],
  'apply': 'Bosch application portal. Submit CV and certificates.'},
]

REJECTED = [
 ('Starion', 'Systems Engineering & IV&V Specialist', 'Darmstadt', '15 Sep 2026',
  'https://www.stariongroup.eu/career/systems-engineering-ivv-specialist/',
  'HARD BAR: "Minimum 3 years\' experience in Systems Engineering and IV&V activities". '
  'Also not AI/ML work.'),
 ('Starion', 'DevOps Engineer', 'Darmstadt or Diegem', '30 Sep 2026',
  'https://www.stariongroup.eu/career/devops-engineer/',
  'HARD BAR: "At least 5 years of experience in a DevOps, Site Reliability Engineering '
  '(SRE) or similar role". Requires Kubernetes, Helm, ArgoCD which he does not have, and '
  'DevOps/SRE is excluded by hard filter 10.'),
 ('Starion', 'C# Developer (listed by you as "C++ Developer")', 'Leiden', '25 Sep 2026',
  'https://www.stariongroup.eu/career/c-developer/',
  'FOUR independent blockers: it is C#/.NET not C++; "3-5 years of experience"; '
  '"Fluency in Dutch and English"; and "Candidates must hold Dutch nationality to be '
  'eligible for the role" due to Dutch Ministry of Defence security requirements.'),
 ('European Space Agency', 'Space Weather System Engineer, ESOC', 'Darmstadt', '22 Sep 2026',
  'https://jobs.esa.int/job/Darmstadt-Space-Weather-System-Engineer/1432492733/',
  'HARD BAR: "5 years of relevant professional experience", grade A2-A4. Space weather '
  'domain he does not have. Italy is an eligible member state, but the years bar is firm.'),
 ('CS GROUP / HE Space', 'IV&V (m/w/d) [26158]', 'Darmstadt', '25 Sep 2026',
  'https://www.hespace.com/vacancies/ivv-mwd-26158',
  'HARD BAR: "3+ years of experience in Systems Engineering and IV&V for Earth '
  'Observation missions". Deadline is 25 Sep 2026, not March 2027 as listed.'),
 ('EUMETSAT', 'VN 26/37 Copernicus Data Processing Operations Engineer (2 posts)',
  'Darmstadt', '14 Sep 2026',
  'https://eumetsat.onlyfy.jobs/en/job/kiquya8udo4a3lcpqzi7czrmag3h94j',
  'Asks for "Significant experience in the real- or near real-time acquisition and/or '
  'processing of data from space-borne imaging and/or sounding instruments", plus a 24/7 '
  'on-call rota. Not AI/ML. The other four EUMETSAT posts are Contracts Officer, '
  'Programme Management Officer, Mission Planning and Flight Dynamics, none junior or AI.'),
 ('Bosch', 'PhD position - Satellite-to-Vehicle Communication in 6G Networks (REF289896F)',
  'Hildesheim', 'rolling',
  'https://jobs.bosch.de/en/job/PhD-position-Satellite-to-Vehicle-Communication-in-6G-Networks-Hildesheim?id=dbcb2994-3e94-4662-ae63-6c5beaa427f0',
  'LANGUAGE BAR: "Languages: good English and German skills". Also requires PHY/MAC layer '
  'and 3GPP knowledge he does not have.'),
 ('Bosch', 'PhD - Development of a Novel Lab-on-a-Chip Component / PhD - Lab on Chip Sample '
  'Preparation', 'Renningen', 'rolling', 'https://jobs.bosch.de/en?search=PhD',
  'Microfluidics and molecular diagnostics. Not AI/ML, and the clinical/biomedical domain '
  'is one he does not have.'),
 ('Bosch', 'PhD - A Generator of Optimized Winding Schemes in Electrical Machines',
  'Renningen', 'rolling', 'https://jobs.bosch.de/en?search=PhD',
  'Electrical machines domain. Not AI/ML.'),
 ('Bosch', 'PhD inertial MEMS wafer level test and design', 'Reutlingen-Kusterdingen',
  'rolling', 'https://jobs.bosch.de/en?search=PhD',
  'MEMS hardware domain. Not AI/ML.'),
 ('Telespazio Germany', 'Data Scientist (AI)', 'Darmstadt', 'window closes ~1 Oct 2026',
  'https://www.telespazio.de/en/careers/job-opportunities',
  'COULD NOT VERIFY: Glassdoor and the Workday portal are both Cloudflare-blocked to '
  'automated fetching. Tagged "Expert", which is a seniority bar under hard filter 4. '
  'Recommend the direct approach to recruitment@telespazio.de.'),
 ('Solenix', 'Darmstadt ML Engineer and Python roles', 'Darmstadt', 'unknown',
  'https://solenix.ch/career',
  'COULD NOT VERIFY: solenix.ch returns HTTP 403 to both WebFetch and a real browser. '
  'Spontaneous applications to career@solenix.ch are confirmed as accepted.'),
]

ALREADY_APPLIED = [
 ('Bosch', 'PhD - Safety Contracts for Physical AI', 'Renningen',
  'Applied 2026-09-11 evening, folder 25_Bosch_PhDSafetyContractsPhysicalAI_Renningen_DE'),
 ('Bosch', 'PhD - Generative Models for Closed-loop Synthesis (REF206677I)', 'Renningen',
  'Same post as your "Generative Models for Simulation" application of 2026-09-11. '
  'Confirmed by reading the sent cover letter against the live JD, not by title.'),
 ('Bosch', 'PhD - Scalable and Efficient Reinforcement Learning Methods for Physical AI '
  '(REF289745J)', 'Renningen',
  'Same post as your "Efficient Physical AI" application of 2026-09-11: the JD contains '
  'the exact phrase "efficient autonomous decision-making" used in your letter. It would '
  'now also fail on merit, since it demands "extensive hands-on experience ... of '
  'reinforcement learning".'),
]

REFEREES = [
 ('Prof. Michele Lombardi', 'Associate Professor, DISI, University of Bologna',
  'michele.lombardi2@unibo.it',
  'Advised his MSc thesis and taught "AI in Industry". His letter states outright that '
  'Othmane "would make an excellent candidate for either an industrial position or a PhD '
  'program".'),
 ('Prof. Michele Boreale', 'Professor, DISIA, University of Florence',
  'disia@disia.unifi.it (department only), +39 055 2751599',
  'Supervised his BSc project on Neural Ordinary Differential Equations. ACTION NEEDED: '
  'his direct email is not in the letter and must be obtained before submitting to any '
  'portal that requires a personal referee address.'),
]
