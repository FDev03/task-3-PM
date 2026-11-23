#!/usr/bin/env python3
"""Parte A (Francesco): genera la WBS del Task 3 e le verifiche della dimensione dei WP.

Uso, dalla cartella principale della repo:
    python Francesco_A_Scope/script/wbs.py

Scrive:
    Francesco_A_Scope/dati/wbs.csv                  file di scambio (colonne di comune/INTERFACCE.md)
    Francesco_A_Scope/dati/mappa_tabella57.csv      quali celle fase x attivita x modulo copre ogni WP (per Marco, B1)
    Francesco_A_Scope/dati/dimensione_wp.csv        effort e durata INDICATIVI, solo per verificare A5

L'effort indicativo divide le celle della matrice top-down di Marco
(Marco_B_Time/dati/matrice_topdown.csv) tra i WP che le coprono, in proporzione
ai pesi della mappa. Serve solo a controllare le regole sulla dimensione dei WP
(8/80, reporting period): la stima ufficiale di ogni WP e' di Marco (stime.csv, B1)
e le persone nominali sono sue (B8).
Solo libreria standard.
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Francesco_A_Scope/dati"
TOPDOWN = ROOT / "Marco_B_Time/dati/matrice_topdown.csv"

ORE_GIORNO = 7.6          # K2: giornata effettiva, 20 giorni lavorativi = 152 h = 1 PM
REPORTING_GG = 10         # K7: status meeting ogni 2 settimane = 10 giorni lavorativi
ORE_PM = 152.0
MODULI = "ABCDEF"
UFP = {"A": 74, "B": 86, "C": 117, "D": 89, "E": 59, "F": 65}
# Blocchi opzionali del Task 1 (UFP dentro il modulo)
BOOKING_D, NEWS_F = 13, 41

# Livello di dettaglio (A5): orizzonte vicino dettagliato, il resto pacchetti di pianificazione
DETTAGLIATO = {"1.1", "2.1"}          # Inception e prima iterazione dell'Elaboration
# chi dettaglia i pacchetti, e quando
DETTAGLIO_A = {"2.2": "fine di E1 (2.1.1)", "3.1": "LCA (2.2.8)", "3.2": "LCA (2.2.8)",
               "3.3": "LCA (2.2.8)", "4.1": "IOC (3.3.8)", "4.2": "IOC (3.3.8)"}

S, W, M = "summary", "wp", "milestone"

# ---------------------------------------------------------------------------
# WBS. Ogni WP: (id, nome, tipo, fase, modulo, opzionale, deliverable, criterio,
#                ruoli, descrizione, celle, persone_ipotesi)
# celle = lista di (attivita, moduli, peso, ore_fisse)
#   moduli: "-" trasversale, "*" tutti i moduli A-F, oppure una stringa di lettere
#   peso: quota della cella rispetto agli altri WP che la coprono
#   ore_fisse: ore tolte alla cella prima della divisione per pesi (WP piccoli e fissi)
# persone_ipotesi: solo per la verifica A5 della durata (non e' B8)
# ---------------------------------------------------------------------------
WBS = []


def node(i, nome, tipo, fase, modulo="-", opz="core", deliv="", crit="", ruoli="", descr="",
         celle=(), pers=None):
    WBS.append(dict(wbs_id=i, nome=nome, tipo=tipo, fase=fase, modulo=modulo, opzionale=opz,
                    deliverable=deliv, criterio_completamento=crit, ruoli=ruoli,
                    descrizione=descr, celle=list(celle), pers=pers))


# ======================= 1 INCEPTION ======================================
node("1", "Inception", S, "I", descr="Objectives, requirements, estimate and plan of the project. Ends with LCO.")
node("1.1", "Iteration I1", S, "I", descr="Single iteration, since there is no existing system to analyse.")
node("1.1.1", "Operational concept and stakeholder negotiation", W, "I",
     deliv="Operational Concept Description with goals, users and business processes of the association",
     crit="Concept reviewed with the association board and its comments recorded",
     ruoli="ARC+PM",
     descr="Describes how the association works today with spreadsheets and paper and how the platform will change it. Negotiates the priorities with the board.",
     celle=[("Requirements", "*", 1, 0)], pers=2)
node("1.1.2", "Requirements definition and functional size measurement", W, "I",
     deliv="Top-level requirements with the 99 elementary processes of modules A to F and their IFPUG count of 490 UFP",
     crit="Count reviewed by the team and delivered (done as Task 1)",
     ruoli="ARC",
     descr="Defines the functions of the six modules and the two optional blocks, and measures their functional size.",
     celle=[("Requirements", "*", 1, 0)], pers=2)
node("1.1.3", "Top-level architecture and provider evaluation", W, "I",
     deliv="Top-level architecture description and evaluation of the payment provider, the booking service and the email service",
     crit="Architecture and provider choices documented and reviewed by the team",
     ruoli="ARC+DEV",
     descr="Sketches the web architecture (Java back end, TypeScript front end, PostgreSQL) and checks that the three external systems offer the interfaces the requirements need.",
     celle=[("Design", "*", 1, 0)], pers=2)
node("1.1.4", "Prototype of the main screens", W, "I",
     deliv="Clickable prototype of the member record, the sports calendar and the online payment",
     crit="Prototype shown to the board and feedback recorded",
     ruoli="DEV",
     descr="Makes the requirements concrete for volunteers with little IT experience before the commitment at LCO.",
     celle=[("Implementation", "*", 1, 0)], pers=1)
node("1.1.5", "Effort estimate and feasibility rationale", W, "I",
     deliv="COCOMO II estimate of 82.9 PM with its range, levers and business case",
     crit="Estimate delivered (done as Task 2)",
     ruoli="PM+ARC",
     descr="Turns the functional size into effort, duration and cost, and checks that one release on the nominal schedule meets the season.",
     celle=[("Assessment", "*", 1, 0)], pers=2)
node("1.1.6", "Environment and configuration management scoping", W, "I",
     deliv="Environment plan with repository, continuous integration, test, staging and production environments and configuration rules",
     crit="Environment plan approved by the project manager",
     ruoli="DEV",
     descr="Chooses the development environment and the rules for versioning and storing the artifacts, before the team grows in Elaboration.",
     celle=[("Environment/CM", "-", 1, 0)], pers=1)
node("1.1.7", "Life cycle plan and risk management plan", W, "I",
     deliv="Life cycle plan with WBS, schedule, resources and budget (Task 3), risk management plan (Task 4) and first deployment plan",
     crit="Plan and risk plan delivered and accepted as the baseline",
     ruoli="PM",
     descr="Plans the whole project end to end at the level of phases and iterations, and in detail only up to the end of the first Elaboration iteration.",
     celle=[("Management", "-", 1, 0), ("Deployment", "-", 1, 0)], pers=1)
node("1.1.8", "LCO package and review", W, "I",
     deliv="LCO package with operational concept, requirements, top-level architecture, plan and feasibility rationale",
     crit="Package reviewed with the board and contract signed",
     ruoli="PM+ARC",
     descr="Collects the Inception results for the client's commitment decision.",
     celle=[("Management", "-", 1, 0)], pers=1)
node("1.1.9", "LCO - Life Cycle Objectives", M, "I",
     deliv="Objectives, requirements, estimate and plan agreed", crit="Contract signed")

# ======================= 2 ELABORATION ====================================
node("2", "Elaboration", S, "E", descr="Requirements baseline, technology choices and architecture. Ends with LCA.")
node("2.1", "Iteration E1 - Technology choices and requirements baseline", S, "E",
     descr="Planned in detail now. Removes the technology risks before the architecture is built on them.")
node("2.1.1", "E1 management and control", W, "E",
     deliv="E1 iteration plan, status report every two weeks and detailed plan of E2",
     crit="Detailed plan of E2 approved at the end of E1",
     ruoli="PM",
     descr="Runs the status meetings of E1 and plans the next iteration in detail once the framework is chosen.",
     celle=[("Management", "-", 1, 0)], pers=1)
node("2.1.2", "Development environment installation", W, "E",
     deliv="Repository, continuous integration pipeline and test and staging servers in an EU cloud region",
     crit="First build deployed automatically on the staging server",
     ruoli="DEV",
     descr="Installs the environment planned in Inception, so that spikes and prototypes run where the product will run.",
     celle=[("Environment/CM", "-", 1, 0)], pers=2)
for m, nm, nproc, extra in [
        ("A", "Configuration and access", 17, ""),
        ("B", "Members and certificates", 17, " Includes the rules on health data of the medical certificates."),
        ("C", "Teams and sports activity", 22, ""),
        ("D", "Facilities", 18, " The booking service integration is marked as an optional block."),
        ("E", "Fees and payments", 11, " Includes the payment flow with the provider."),
        ("F", "Public portal", 14, " News and sponsors are marked as an optional block.")]:
    i = "2.1." + str(3 + MODULI.index(m))
    pers = 2 if UFP[m] > 80 else 1
    node(i, f"Requirements baseline, module {m}", W, "E", modulo=m,
         deliv=f"Baselined requirements of module {m} {nm}: use cases of its {nproc} elementary processes and acceptance criteria",
         crit="Requirements inspected and approved by the board's contact person",
         ruoli="ARC+TST",
         descr=f"Details the Task 1 processes of module {m} into use cases. The tester writes the acceptance criteria.{extra}",
         celle=[("Requirements", m, 1, 0)], pers=pers)
node("2.1.9", "Front-end framework evaluation", W, "E",
     deliv="Comparison of the candidate TypeScript frameworks on release cadence, team skills and licence, with the choice",
     crit="Choice approved by the project manager and the architect",
     ruoli="ARC+DEV",
     descr="Closes the main technology choice left open by Task 2. Its result drives the platform volatility review and the team training.",
     celle=[("Design", "*", 1, 0)], pers=2)
node("2.1.10", "Front-end framework chosen", M, "E",
     deliv="Framework chosen", crit="Choice recorded in the decision log")
node("2.1.11", "Platform volatility review", W, "E",
     deliv="PVOL rating revised for the chosen framework and its effect on the estimate",
     crit="New rating and effect on effort recorded in the decision log",
     ruoli="PM+ARC",
     descr="Keeps the promise of Task 2 to rate PVOL again once the framework is known.",
     celle=[("Assessment", "*", 0, 16)], pers=1)
node("2.1.12", "Booking API test credentials request", W, "E", modulo="D", opz="booking",
     deliv="Request to the booking service provider with the interface needs",
     crit="Request sent and acknowledged by the provider",
     ruoli="ARC",
     descr="One day of work followed by the provider's waiting time. Sent early because the wait can delay the end of E1.",
     celle=[("Design", "*", 0, 8)], pers=1)
node("2.1.13", "Booking API test credentials received", M, "E", modulo="D", opz="booking",
     deliv="Test access to the booking service interface", crit="Credentials work in the test environment")
node("2.1.14", "Booking service API spike", W, "E", modulo="D", opz="booking",
     deliv="Prototype that reads public bookings and sends facility assignments in the test environment",
     crit="Reading and sending work end to end with the provider's test account",
     ruoli="DEV",
     descr="Checks the assumption of Task 1 that the booking service offers an API.",
     celle=[("Implementation", "*", 1, 0)], pers=1)
node("2.1.15", "Payment provider spike", W, "E", modulo="E",
     deliv="Prototype of an online payment and of the outcome notification in the provider sandbox",
     crit="A sandbox payment and its outcome are recorded end to end",
     ruoli="DEV",
     descr="Tests the riskiest external integration before the architecture depends on it.",
     celle=[("Implementation", "*", 1, 0)], pers=1)
node("2.1.16", "Data model of the logical files", W, "E",
     deliv="Logical and physical PostgreSQL schema of the 16 logical files of Task 1, with the privacy class of every field",
     crit="Schema reviewed and created in the test database",
     ruoli="ARC+DEV",
     descr="Turns the logical files measured in Task 1 into the database and marks the health data that need special protection.",
     celle=[("Design", "*", 1.25, 0)], pers=2)
node("2.1.17", "Candidate architecture description", W, "E",
     deliv="Draft architecture description with components, interfaces, security and deployment view",
     crit="Draft reviewed in a walkthrough with the team",
     ruoli="ARC+DEV",
     descr="Puts the choices of E1 together into the architecture that E2 will build and test.",
     celle=[("Design", "*", 1.25, 0)], pers=2)
node("2.1.18", "Inspection of requirements and candidate architecture", W, "E",
     deliv="Inspection reports on the six requirements baselines and the candidate architecture, and a first test model",
     crit="All major defects found are closed",
     ruoli="TST+ARC",
     descr="Finds defects in the documents of E1 while they are still cheap to fix.",
     celle=[("Assessment", "*", 1, 0)], pers=2)

node("2.2", "Iteration E2 - Architecture baseline", S, "E",
     descr="Planning package, detailed at the end of E1. Builds and tests the architecture and ends with LCA.")
node("2.2.1", "E2 management and control", W, "E",
     deliv="E2 iteration plan and status report every two weeks", crit="E2 closed with its iteration assessment",
     ruoli="PM",
     descr="Runs the status meetings of E2.",
     celle=[("Management", "-", 1, 0)], pers=1)
node("2.2.2", "E2 environment and configuration management", W, "E",
     deliv="Environment kept up to date and configuration baselines of requirements and architecture",
     crit="LCA baseline tagged in the repository",
     ruoli="DEV",
     descr="Maintains the environment and versions the artifacts that LCA approves.",
     celle=[("Environment/CM", "-", 1, 0)], pers=1)
node("2.2.3", "Architecture baseline", W, "E",
     deliv="Architecture description, LCA version",
     crit="Architecture approved at the LCA review",
     ruoli="ARC+DEV",
     descr="Completes the architecture with the lessons of the critical components and of their tests.",
     celle=[("Design", "*", 5, 0)], pers=2)
node("2.2.4", "Critical components: payments and medical certificates", W, "E",
     deliv="Working components for online payments and for medical certificates with their privacy controls, on the reference architecture",
     crit="Components pass the architecture test scenarios",
     ruoli="DEV",
     descr="Builds first the parts where a failure would cost most: money and health data.",
     celle=[("Implementation", "*", 6, 0)], pers=2)
node("2.2.5", "Architecture assessment", W, "E",
     deliv="Architecture test scenarios run on the critical components, and an updated feasibility rationale",
     crit="Scenarios passed or their defects planned for Construction",
     ruoli="TST+DEV",
     descr="Checks with tests that the architecture works before the Construction commitment.",
     celle=[("Assessment", "*", 2, 0)], pers=2)
node("2.2.6", "Post-Architecture re-estimate", W, "E",
     deliv="COCOMO II Post-Architecture estimate with the 17 multipliers, compared with the Early Design estimate of 70.3 PM",
     crit="New estimate and its effect on the plan presented at the LCA review",
     ruoli="PM+ARC",
     descr="Keeps the promise of Task 2 to estimate again once the architecture is known.",
     celle=[("Assessment", "*", 0.5, 0)], pers=1)
node("2.2.7", "Deployment plan, LCA version", W, "E",
     deliv="Plan for hosting, data migration from the association's spreadsheets and training",
     crit="Plan agreed with the association secretariat",
     ruoli="ARC+DEV",
     descr="Prepares the Transition early, because it needs the association's volunteers.",
     celle=[("Deployment", "-", 1, 0)], pers=1)
node("2.2.8", "Detailed Construction plan and LCA package", W, "E",
     deliv="Life cycle plan, LCA version, with Construction work packages of at most ten working days, and the LCA package",
     crit="Plan and package reviewed at LCA",
     ruoli="PM+ARC",
     descr="Details the Construction planning packages using the re-estimate and the architecture.",
     celle=[("Management", "-", 1, 0)], pers=1)
node("2.2.9", "LCA - Life Cycle Architecture", M, "E",
     deliv="Architecture approved and main risks resolved", crit="LCA review passed")

# ======================= 3 CONSTRUCTION ===================================
node("3", "Construction", S, "C", descr="Modules built and tested in three increments. Ends with IOC.")
ITER_C = [("3.1", "C1", "A", "B", "Alpha 1"), ("3.2", "C2", "C", "E", "Alpha 2"), ("3.3", "C3", "D", "F", "Beta")]
NOMI = {"A": "Configuration and access", "B": "Members and certificates", "C": "Teams and sports activity",
        "D": "Facilities", "E": "Fees and payments", "F": "Public portal"}
PROC = {"A": 17, "B": 17, "C": 22, "D": 18, "E": 11, "F": 14}
for cid, it, m1, m2, rel in ITER_C:
    node(cid, f"Iteration {it} - Modules {m1} and {m2}", S, "C",
         descr=f"Planning package, detailed at LCA. Ends with the {rel} release.")
    node(cid + ".1", f"{it} management and control", W, "C",
         deliv=f"{it} iteration plan and status report every two weeks", crit=f"{it} closed with its iteration assessment",
         ruoli="PM", descr=f"Runs the status meetings of {it} and the demo to the association.",
         celle=[("Management", "-", 1, 0)], pers=1)
    k = 2
    for m in (m1, m2):
        if m == "D":
            node(f"{cid}.{k}", "Module D Facilities, core", W, "C", modulo="D",
                 deliv="Facilities, locker rooms, opening hours, maintenance and facility assignment without overlaps",
                 crit="The 17 core processes of module D coded, unit tested, reviewed and merged",
                 ruoli="ARC+DEV",
                 descr="Component design, coding and stand-alone testing. Progress is the share of the 17 processes done.",
                 celle=[(a, "D", UFP["D"] - BOOKING_D, 0) for a in ("Requirements", "Design", "Implementation")],
                 pers=3)
            k += 1
            node(f"{cid}.{k}", "Booking service integration", W, "C", modulo="D", opz="booking",
                 deliv="Reading of public bookings and sending of facility assignments through the booking service API",
                 crit="Process D18 and the reading of public bookings coded, unit tested, reviewed and merged",
                 ruoli="DEV",
                 descr="Optional block of Task 1, 13 UFP. Kept apart so the client can drop it without touching the rest.",
                 celle=[(a, "D", BOOKING_D, 0) for a in ("Requirements", "Design", "Implementation")], pers=1)
        elif m == "F":
            node(f"{cid}.{k}", "Module F Public portal, core", W, "C", modulo="F",
                 deliv="Public website with association profile and public events",
                 crit="The 5 core processes of module F coded, unit tested, reviewed and merged",
                 ruoli="ARC+DEV",
                 descr="Component design, coding and stand-alone testing. Progress is the share of the 5 processes done.",
                 celle=[(a, "F", UFP["F"] - NEWS_F, 0) for a in ("Requirements", "Design", "Implementation")], pers=2)
            k += 1
            node(f"{cid}.{k}", "News and sponsors", W, "C", modulo="F", opz="news",
                 deliv="Publication of news and sponsors and their public pages",
                 crit="The 9 news and sponsor processes coded, unit tested, reviewed and merged",
                 ruoli="ARC+DEV",
                 descr="Optional block of Task 1, 41 UFP. Kept apart so the client can drop it without touching the rest.",
                 celle=[(a, "F", NEWS_F, 0) for a in ("Requirements", "Design", "Implementation")], pers=2)
        else:
            node(f"{cid}.{k}", f"Module {m} {NOMI[m]}", W, "C", modulo=m,
                 deliv=f"Module {m} {NOMI[m]} working on the reference architecture",
                 crit=f"The {PROC[m]} processes of module {m} coded, unit tested, reviewed and merged",
                 ruoli="ARC+DEV",
                 descr=f"Component design, coding and stand-alone testing. Progress is the share of the {PROC[m]} processes done.",
                 celle=[(a, m, 1, 0) for a in ("Requirements", "Design", "Implementation")], pers=3)
        k += 1
    node(f"{cid}.{k}", f"{rel} integration, assessment and release", W, "C",
         deliv=f"{rel} release with modules {m1} and {m2} integrated{' with those of the previous increments' if it != 'C1' else ''}, test report and release description",
         crit=f"Integration and regression tests passed and the {rel} release installed on staging",
         ruoli="TST+DEV",
         descr=f"Makes the integration work explicit. Integrates the modules, runs inspections and integration tests and builds the release.",
         celle=[("Assessment", m1 + m2, 1, 0), ("Environment/CM", "-", 1, 0)], pers=2)
    k += 1
    if it == "C3":
        node(f"{cid}.{k}", "Transition preparation", W, "C",
             deliv="User manuals, data migration scripts and training material",
             crit="Manuals and material reviewed and migration scripts tested on a copy of the association's data",
             ruoli="ARC+DEV",
             descr="Prepares what the Transition needs, so that the pilot can start at IOC.",
             celle=[("Deployment", "-", 1, 0)], pers=2)
        k += 1
        node(f"{cid}.{k}", "Detailed Transition plan and IOC package", W, "C",
             deliv="Life cycle plan with detailed Transition plan and the IOC package",
             crit="Plan and package reviewed at IOC",
             ruoli="PM",
             descr="Details the Transition planning packages when the beta release is known.",
             celle=[("Management", "-", 0.5, 0)], pers=1)
        k += 1
        node(f"{cid}.{k}", "IOC - Initial Operational Capability", M, "C",
             deliv="Beta release complete and installed for the pilot", crit="IOC review passed")
    else:
        node(f"{cid}.{k}", f"{rel} release", M, "C",
             deliv=f"{rel} release on staging", crit="Demo to the association done")

# ======================= 4 TRANSITION =====================================
node("4", "Transition", S, "T", descr="Installation, pilot, data migration and training. Ends with PRR.")
node("4.1", "Iteration T1 - Installation and pilot", S, "T", descr="Planning package, detailed at IOC.")
node("4.1.1", "T1 management and control", W, "T",
     deliv="T1 iteration plan and status report every two weeks", crit="Pilot assessment accepted",
     ruoli="PM", descr="Runs the status meetings of T1 and coordinates the association's people.",
     celle=[("Management", "-", 1, 0)], pers=1)
node("4.1.2", "Production installation and data migration", W, "T",
     deliv="Production environment running and the association's data migrated from spreadsheets",
     crit="Migrated data checked by the secretariat",
     ruoli="DEV",
     descr="Installs the beta release in production and moves members, teams, fees and facilities into it.",
     celle=[("Deployment", "-", 1, 0), ("Environment/CM", "-", 1, 0)], pers=2)
node("4.1.3", "Pilot with the secretariat", W, "T",
     deliv="Beta test report with the defects and change requests of the secretariat",
     crit="Pilot run for the planned period and its report accepted",
     ruoli="TST+ARC",
     descr="Beta test with real users, the reason for two Transition iterations.",
     celle=[("Assessment", "*", 1, 0), ("Requirements", "*", 1, 0)], pers=2)
node("4.2", "Iteration T2 - Training and release", S, "T", descr="Planning package, detailed at IOC.")
node("4.2.1", "Corrections from the pilot", W, "T",
     deliv="Corrected release", crit="All blocking and major defects of the pilot closed",
     ruoli="DEV",
     descr="Fixes the defects found in the pilot.",
     celle=[("Implementation", "*", 1, 0), ("Design", "*", 1, 0)], pers=2)
node("4.2.2", "Training of secretariat and volunteers", W, "T",
     deliv="Training sessions for the secretariat, coaches and facility managers",
     crit="Planned sessions held and attendance recorded",
     ruoli="ARC+DEV",
     descr="Trains the volunteers before the season, using the material prepared in Construction.",
     celle=[("Deployment", "-", 1, 0)], pers=2)
node("4.2.3", "Product release assessment", W, "T",
     deliv="Release assessment and release description of the final version",
     crit="Acceptance tests passed",
     ruoli="TST",
     descr="Final check of the release that goes into service.",
     celle=[("Assessment", "*", 1, 0)], pers=2)
node("4.2.4", "T2 management, PRR package and review", W, "T",
     deliv="Status reports, PRR package and handover to maintenance",
     crit="PRR review passed",
     ruoli="PM",
     descr="Closes the project and hands the product over.",
     celle=[("Management", "-", 1, 0)], pers=1)
node("4.2.5", "PRR - Product Release Review", M, "T",
     deliv="Product released and users trained", crit="PRR review passed")


# ---------------------------------------------------------------------------
# Testi brevi di deliverable e criterio: sono quelli che vanno in wbs.csv e nella
# tabella delle descrizioni del deck (A7). La versione lunga resta nella descrizione.
PROC_RIGA = {"A": 17, "B": 17, "C": 22, "D": 18, "E": 11, "F": 14}
BREVI = {
    "1.1.1": ("Operational concept with goals, users and business processes", "Reviewed with the board and comments recorded"),
    "1.1.2": ("Top-level requirements of 99 processes and their count of 490 UFP", "Count reviewed and delivered (Task 1, done)"),
    "1.1.3": ("Top-level architecture and evaluation of the three providers", "Choices documented and reviewed by the team"),
    "1.1.4": ("Clickable prototype of member record, calendar and payment", "Shown to the board and feedback recorded"),
    "1.1.5": ("COCOMO II estimate of 82.9 PM with range and business case", "Estimate delivered (Task 2, done)"),
    "1.1.6": ("Environment plan with repository, CI, environments and versioning", "Approved by the project manager"),
    "1.1.7": ("Life cycle plan (Task 3) and risk management plan (Task 4)", "Accepted as the baseline"),
    "1.1.8": ("LCO package for the client's commitment", "Reviewed with the board and contract signed"),
    "1.1.9": ("Objectives, requirements, estimate and plan agreed", "Contract signed"),
    "2.1.1": ("E1 iteration plan, status reports and detailed plan of E2", "Plan of E2 approved at the end of E1"),
    "2.1.2": ("Repository, CI pipeline and test and staging servers in the EU", "First build deployed automatically on staging"),
    "2.1.9": ("Comparison of TypeScript frameworks and the choice", "Choice approved by project manager and architect"),
    "2.1.10": ("Front-end framework chosen", "Choice recorded in the decision log"),
    "2.1.11": ("PVOL rating for the chosen framework and its effect on effort", "Rating and effect recorded in the decision log"),
    "2.1.12": ("Request for test access to the booking service API", "Request acknowledged by the provider"),
    "2.1.13": ("Test access to the booking service API", "Credentials work in the test environment"),
    "2.1.14": ("Prototype that reads bookings and sends facility assignments", "Works end to end with the test account"),
    "2.1.15": ("Prototype of an online payment and its outcome in the sandbox", "A sandbox payment recorded end to end"),
    "2.1.16": ("PostgreSQL schema of the 16 logical files with health data marked", "Reviewed and created in the test database"),
    "2.1.17": ("Draft architecture with components, interfaces and security", "Reviewed in a walkthrough with the team"),
    "2.1.18": ("Inspection reports and a first test model", "All major defects closed"),
    "2.2.1": ("E2 iteration plan and status reports", "E2 closed with its iteration assessment"),
    "2.2.2": ("Environment kept current and baselines of requirements and architecture", "LCA baseline tagged in the repository"),
    "2.2.3": ("Architecture description, LCA version", "Approved at the LCA review"),
    "2.2.4": ("Payment and medical certificate components with privacy controls", "Pass the architecture test scenarios"),
    "2.2.5": ("Architecture test scenarios run and feasibility rationale updated", "Passed, or defects planned for Construction"),
    "2.2.6": ("Post-Architecture estimate compared with the 70.3 PM of Task 2", "Presented at the LCA review"),
    "2.2.7": ("Plan for hosting, data migration and training", "Agreed with the association secretariat"),
    "2.2.8": ("Life cycle plan, LCA version, and the LCA package", "Reviewed at LCA"),
    "2.2.9": ("Architecture approved and main risks resolved", "LCA review passed"),
    "3.3.2": ("Facilities, opening hours, maintenance and facility assignment", "17 core processes coded, tested, reviewed and merged"),
    "3.3.3": ("Bookings read and assignments sent through the booking API", "D18 and the booking reads coded, tested and merged"),
    "3.3.4": ("Public website with association profile and events", "5 core processes coded, tested, reviewed and merged"),
    "3.3.5": ("Publication of news and sponsors and their public pages", "9 processes coded, tested, reviewed and merged"),
    "3.3.7": ("User manuals, data migration scripts and training material", "Reviewed, scripts tested on a copy of the data"),
    "3.3.8": ("Life cycle plan with detailed Transition plan, and the IOC package", "Reviewed at IOC"),
    "3.3.9": ("Beta release complete and installed for the pilot", "IOC review passed"),
    "4.1.1": ("T1 iteration plan and status reports", "Pilot assessment accepted"),
    "4.1.2": ("Production running and association data migrated", "Migrated data checked by the secretariat"),
    "4.1.3": ("Beta test report with defects and change requests", "Pilot completed and report accepted"),
    "4.2.1": ("Corrected release", "Blocking and major pilot defects closed"),
    "4.2.2": ("Training for secretariat, coaches and facility managers", "Sessions held and attendance recorded"),
    "4.2.3": ("Release assessment and release description", "Acceptance tests passed"),
    "4.2.4": ("Status reports, PRR package and handover to maintenance", "PRR review passed"),
    "4.2.5": ("Product released and users trained", "PRR review passed"),
}
for m in MODULI:
    BREVI["2.1." + str(3 + MODULI.index(m))] = (
        f"Use cases and acceptance criteria of the {PROC_RIGA[m]} processes of module {m}",
        "Inspected and approved by the board's contact person")
for cid, it, m1, m2, rel in ITER_C:
    BREVI[cid + ".1"] = (f"{it} iteration plan, status reports and demo to the association", f"{it} closed with its iteration assessment")
    nuovi = f"{m1} and {m2} integrated" if it == "C1" else f"{m1} and {m2} added"
    BREVI[cid + ".4" if it != "C3" else cid + ".6"] = (f"{rel} release with {nuovi}, and its test report",
                                                       "Integration and regression tests passed, release on staging")
    if it != "C3":
        BREVI[cid + ".5"] = (f"{rel} release on staging", "Demo to the association done")
        for k, m in ((2, m1), (3, m2)):
            BREVI[f"{cid}.{k}"] = (f"Module {m} working on the reference architecture",
                                   f"{PROC_RIGA[m]} processes coded, tested, reviewed and merged")
for n in WBS:
    if n["wbs_id"] in BREVI:
        n["deliverable"], n["criterio_completamento"] = BREVI[n["wbs_id"]]


def livello(i):
    return i.count(".") + 1


def leggi_topdown():
    celle = {}
    with TOPDOWN.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            celle[(r["fase"], r["attivita"], r["modulo"])] = float(r["effort_ore"])
    return celle


def espandi(moduli):
    if moduli == "-":
        return ["-"]
    if moduli == "*":
        return list(MODULI)
    return list(moduli)


def effort_indicativo(celle_td):
    """Divide ogni cella (fase, attivita, modulo) tra i WP che la coprono."""
    claims = defaultdict(list)        # cella -> [(wbs_id, peso, ore_fisse_quota)]
    for n in WBS:
        if n["tipo"] != W:
            continue
        for att, mod, peso, fisse in n["celle"]:
            mods = espandi(mod)
            tot = sum(celle_td.get((n["fase"], att, x), 0) for x in mods)
            for x in mods:
                c = (n["fase"], att, x)
                quota_fisse = fisse * (celle_td.get(c, 0) / tot) if tot else 0
                claims[c].append((n["wbs_id"], peso, quota_fisse))
    eff = defaultdict(float)
    for c, lst in claims.items():
        ore = celle_td.get(c)
        if ore is None:
            raise SystemExit(f"cella {c} non esiste nella matrice top-down")
        fisse = sum(q for _, _, q in lst)
        resto = ore - fisse
        pesi = sum(p for _, p, _ in lst)
        for i, p, q in lst:
            eff[i] += q + (resto * p / pesi if pesi else 0)
    mancanti = [c for c in celle_td if c not in claims and celle_td[c] > 0]
    return eff, mancanti, claims


def main():
    ids = [n["wbs_id"] for n in WBS]
    assert len(ids) == len(set(ids)), "codici ripetuti"
    OUT.mkdir(parents=True, exist_ok=True)

    campi = ["wbs_id", "nome", "livello", "tipo", "fase", "modulo", "opzionale",
             "deliverable", "criterio_completamento", "ruoli", "descrizione"]
    with (OUT / "wbs.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campi)
        w.writeheader()
        for n in WBS:
            w.writerow({k: (livello(n["wbs_id"]) if k == "livello" else n[k]) for k in campi})

    with (OUT / "mappa_tabella57.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["wbs_id", "fase", "attivita", "moduli", "peso", "ore_fisse"])
        for n in WBS:
            for att, mod, peso, fisse in n["celle"]:
                w.writerow([n["wbs_id"], n["fase"], att, mod, peso, fisse])

    celle_td = leggi_topdown()
    eff, mancanti, claims = effort_indicativo(celle_td)
    tot_td = sum(celle_td.values())
    tot = sum(eff.values())

    righe = []
    for n in WBS:
        if n["tipo"] != W:
            continue
        i = n["wbs_id"]
        it = i.rsplit(".", 1)[0]
        det = it in DETTAGLIATO
        e = eff[i]
        p = n["pers"]
        d = e / (p * ORE_GIORNO)
        mgmt = n["ruoli"] == "PM" and "management" in n["nome"].lower()
        righe.append(dict(
            wbs_id=i, nome=n["nome"], iterazione=it,
            livello_dettaglio="dettagliato" if det else "pacchetto di pianificazione",
            dettagliato_a="-" if det else DETTAGLIO_A[it],
            effort_ore_indicativo=round(e, 1), persone_ipotesi=p, durata_gg_indicativa=round(d, 1),
            regola_8_80="si" if 8 <= e <= 80 else ("sotto 8" if e < 8 else "oltre 80"),
            reporting_period=("livello di attivita (gestione)" if mgmt else ("si" if d <= REPORTING_GG else "no"))))
    with (OUT / "dimensione_wp.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(righe[0]))
        w.writeheader()
        w.writerows(righe)

    # ---------------- riepilogo ----------------
    n_wp = sum(n["tipo"] == W for n in WBS)
    n_ms = sum(n["tipo"] == M for n in WBS)
    n_sum = sum(n["tipo"] == S for n in WBS)
    print(f"WBS: {len(WBS)} righe = {n_sum} summary, {n_wp} WP, {n_ms} milestone")
    print(f"Copertura Tabella 57: {tot:,.1f} h assegnate su {tot_td:,.1f} h ({tot / tot_td:.4%}), celle scoperte: {mancanti or 'nessuna'}")
    per_fase = defaultdict(float)
    for n in WBS:
        if n["tipo"] == W:
            per_fase[n["fase"]] += eff[n["wbs_id"]]
    t2 = {"I": 4.2, "E": 16.9, "C": 53.4, "T": 8.4}
    for fz in "IECT":
        print(f"  fase {fz}: {per_fase[fz]:8.1f} h = {per_fase[fz] / ORE_PM:5.2f} PM (Task 2: {t2[fz]} PM)")
    print(f"8/80 su tutto: {tot:,.1f} h / 80 = almeno {tot / 80:.1f} WP")
    for liv in ("dettagliato", "pacchetto di pianificazione"):
        rr = [r for r in righe if r["livello_dettaglio"] == liv]
        e = [r["effort_ore_indicativo"] for r in rr]
        print(f"{liv}: {len(rr)} WP, {sum(e):,.0f} h, da {min(e):.0f} a {max(e):.0f} h, media {sum(e) / len(e):.0f} h")
    det = [r for r in righe if r["livello_dettaglio"] == "dettagliato"]
    viol = [r for r in det if r["reporting_period"] == "no"]
    print(f"WP dettagliati oltre il reporting period ({REPORTING_GG} gg): {[(r['wbs_id'], r['durata_gg_indicativa']) for r in viol] or 'nessuno'}")
    sotto = [r["wbs_id"] for r in righe if r["regola_8_80"] == "sotto 8"]
    print(f"WP sotto le 8 ore: {sotto or 'nessuno'}")
    for o in ("booking", "news"):
        e = sum(eff[n["wbs_id"]] for n in WBS if n["tipo"] == W and n["opzionale"] == o)
        print(f"blocco {o}: {sum(1 for n in WBS if n['opzionale'] == o and n['tipo'] != S)} righe, {e:.1f} h nei WP marcati")
    per_iter = defaultdict(int)
    for n in WBS:
        if n["tipo"] == W:
            per_iter[n["wbs_id"].rsplit(".", 1)[0]] += 1
    print("WP per iterazione:", dict(per_iter))


if __name__ == "__main__":
    main()
