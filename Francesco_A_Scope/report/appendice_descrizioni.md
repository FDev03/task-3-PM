# Appendix. Task descriptions

This appendix gives the task description of every WP and milestone, as the textual form of the WBS (decision [[DEC-A7]]). Each row has the name and a short description of the task and the fields a plan needs for each task: duration, resources and relationships with the other tasks, plus the deliverable and the completion criterion used for monitoring and the effort used for the bottom-up check. Durations are in working days and are those of the baseline after leveling. Resources are given as role and average share of a full-time person: PM is the project manager, ARC an architect or analyst, DEV a developer and TST the tester, so DEV 188% means almost two developers on average. Predecessors are finish-to-start unless marked SS (start-to-start) or FF (finish-to-finish), and +n is a lag of n working days. Milestones are in italics and have no effort or duration, and coloured codes mark the WPs of the optional blocks, orange for booking and light orange for news and sponsors. The table is generated from the same files as the plan, so it always matches it.

## Inception agrees the objectives and E1 sets up the environment

The first table covers Inception and the start of E1, all planned in detail. Two WPs are already complete: the requirements and the functional size measurement were Task 1, and the effort estimate was Task 2. LCO closes the phase when the board signs the contract. E1 then opens with its management WP, which also produces the detailed plan of E2, and with the installation of the development environment.

[[Table: rows of descrizioni_task.csv for this group]]

## E1 baselines the requirements and chooses the front-end framework

E1 turns the Task 1 processes of each module into use cases with acceptance criteria. There is one WP per module, so each module has one analyst responsible and a size that fits within two weeks, and the tester writes the acceptance criteria. In parallel, the team evaluates the front-end frameworks. The choice is a milestone. The review of platform volatility promised in Task 2 starts from it. The request for the booking service credentials takes one day of work, but the provider's reply takes longer. So we send it early, and the arrival of the credentials is a milestone, as an acquisition from a third party.

[[Table: rows of descrizioni_task.csv for this group]]

## E1 tests the provider interfaces and E2 builds the architecture

E1 ends by testing the two external integrations, the booking service and the payment provider, before the architecture depends on them. It also defines the data model of the 16 logical files and drafts the architecture. An inspection of the requirements and of the draft finds defects while they are still cheap to fix. From E2 onwards the WPs are planning packages, detailed at the end of E1. E2 builds the components where a failure would cost most, payments and medical certificates, tests the architecture on them and runs the Post-Architecture re-estimate promised in Task 2.

[[Table: rows of descrizioni_task.csv for this group]]

## LCA approves the architecture and C1 builds the base modules

E2 closes with the deployment plan and with the detailed Construction plan, which turns the Construction packages into WPs of at most ten working days and feeds the LCA package. LCA approves the architecture and the plan. C1 then builds module A, configuration and access, and module B, members and certificates, because every other module reads users and members. The integration WP collects the two modules into the alpha 1 release, which is shown to the association. Each module WP is complete when all its Task 1 processes are coded, unit tested, reviewed and merged.

[[Table: rows of descrizioni_task.csv for this group]]

## C2 and C3 complete the modules and keep the optional blocks apart

C2 adds teams and sports activity and fees and payments, and closes with alpha 2. C3 builds facilities and the public portal. The booking service integration and news and sponsors have their own WPs, marked in orange, so the client can drop them without changing the rest. The same iteration prepares the Transition with user manuals, data migration scripts and training material, and details the Transition plan. IOC closes Construction when the beta release is installed for the pilot.

[[Table: rows of descrizioni_task.csv for this group]]

## The Transition installs the product, runs the pilot and releases it

T1 installs the beta release in production, migrates the association's data from its spreadsheets and runs a pilot with the secretariat. This beta test is why the Transition has two iterations. T2 corrects the defects found in the pilot, trains the secretariat, the coaches and the facility managers and checks the final release. PRR closes the project before the season, when the product is released, the users are trained and the platform is handed over to maintenance.

[[Table: rows of descrizioni_task.csv for this group]]
