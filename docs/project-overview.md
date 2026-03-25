# Project Overview

## Objective
Build a compact, portfolio-oriented SOC analyst lab that demonstrates endpoint onboarding, SIEM visibility, a validated detection scenario, local AI-assisted triage, and baseline automation.

## Architecture
- vm-sa-ops: Ubuntu analyst and automation node for Ansible, Python, AutoGen, and local LLM-based triage
- vm-sa-wazuh: Ubuntu Wazuh All-in-One node for manager, indexer, and dashboard
- vm-sa-win: Windows 11 endpoint for Windows Event Logs, Wazuh agent telemetry, and detection testing

## Validated Outcomes
- Wazuh All-in-One deployed and verified
- Windows endpoint connected successfully to Wazuh
- Failed Windows logon detection scenario validated end-to-end
- Local endpoint validation via Windows Security Event ID 4625
- Authentication failure observed in Wazuh Threat Hunting
- Local AI-assisted triage baseline validated with Ollama, AutoGen, and a structured analyst note
- Linux baseline standardization implemented with Ansible and SSH key-based access

## Detection Use Case
A reproducible failed logon scenario was generated on the Windows endpoint with a dedicated test account.
The event was first validated locally in the Windows Security log as Event ID 4625 and then observed in Wazuh as an authentication-failure event.

## AI-assisted Triage
A local LLM workflow was prepared on the analyst VM using Ollama and AutoGen.
A triage prototype generated a structured analyst note with summary, severity, first verification steps, benign vs. suspicious interpretation, and recommended next steps.

## Automation Baseline
Ansible inventories, group variables, and baseline Linux playbooks were created and validated.
Connectivity checks and Wazuh service-state checks were executed successfully against the Linux targets.

## Current MVP Status
The technical MVP is complete: the lab is functional, documented, versioned, and ready for further extension.

## Planned Extensions
- additional detection use cases
- Windows remote automation via WinRM/PSRP
- extended runbooks
- public GitHub refinement
- optional future ticketing/case-management integration
