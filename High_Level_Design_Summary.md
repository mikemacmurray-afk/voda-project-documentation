# MPESA Documentation: High-Level Design Summary

## Overview
This summary captures the high-level design and architecture themes across the documents in the `Mpesa_Documentation` folder. The files focus on a set of related systems for MPESA streaming, Kafka integration, OntReady release processes, ORDS deployment, operational monitoring, recovery planning, and DIDS alerting.

## Core Systems Covered
- MPESA Kafka merge and message-log based replication
- OntReady release and data processing architecture
- Oracle REST Data Services (ORDS) deployment and installation
- Streaming support tools, team responsibilities, and monitoring
- Data Lakehouse streaming and replication options
- Technical recovery for Apex and Veridata
- DIDS alert evidentiary and work assignment operations
- Entitlement and access control definitions

## Key Architecture Themes
- **Oracle-based source systems** feeding Kafka and staging tables
- **Kafka Message Log** as a central staging/replication point
- **Trigger-driven queue population** for topic-based processing
- **Batch jobs and stored procedures** processing queued data every 5 minutes
- **Replication to downstream systems** including AML, Data Lakehouse, and PostgreSQL
- **Operational monitoring and support** using OGGMon, Grafana, and support team roles
- **Recovery and failover procedures** for Veridata and Apex systems
- **Role-based access and entitlements** for DIDS/APEX support

## File-by-File Design Summary

### `MPESA KAFKA MERGE HLD.pptm`
- Defines a Kafka integration architecture based on Oracle triggers and queue tables.
- Uses `KAFKA_MESSAGE_LOG` as a key staging table.
- Trigger logic routes new records into specialized queues such as:
  - `ORG_OPERATOR_KYC_QUEUE`
  - `SP_OPERATOR_KYC_QUEUE`
  - `CUSTOMER_KYC_QUEUE`
  - `GROUP_KYC_QUEUE`
  - `TRADE_ORDER_QUEUE`
- Batch jobs run regularly to process each queue and invoke stored procedures like:
  - `JS_LAUNCH_TRADE_ORDER_BATCH`
  - `JS_PROCESS_CUSTOMER_KYC_BATCH`
  - `PROCESS_ACCOUNT_INFO_BATCH`
  - `PROCESS_GROUP_KYC_BATCH`
  - `PROCESS_ORG_OPER_KYC_BATCH`
- Design shows schema and topic mapping for customer, account, group, and trade-order data.
- The architecture is a hybrid of trigger-based real-time capture and periodic batch processing.

### `ONTREADY-Release 2.pptx`
- Describes the OntReady ecosystem including:
  - Siebel
  - MSPI
  - ORDS REST API
  - APEX dashboards
  - SDMBot RPA orchestrator
  - Worker bots and application zones
- Contains table definitions for `SDMBOT.ONTREADY`, `RPA_JOB_STATUS`, and `RPA_JOBS`.
- Shows network and infrastructure zones, ports, and on-premises servers.
- Includes integration of DIDS APEX and REST APIs with Siebel and Oracle backend.
- Reflects an interim deployment architecture with worker bots, Oracle 19c, and RHEL 8.9.

### `ONTREADY_Release_process.pptx`
- Shows the OntReady release process data flow.
- Key components:
  - Siebel source tables
  - MSPI staging and target tables
  - Delete, move, and inflight processing paths
  - ETL layers for `ONTREADY`, `MSPI`, and `Siebel`
- Emphasizes staging schemas such as `ONTREADY_MSPI_v2_stg`, `ONTREADY_SIEBEL_MOVE_v2_STG`, and temporary tables.
- Contains a security and physical architecture view, including CRM, ISP, and network layers.
- Notes use of Data Guard for Oracle HA and standby/readonly configuration.

### `ORDS 24.1 Installation guide  -PDVDMAN.docx`
- Provides installation and configuration steps for Oracle REST Data Services 24.1.
- Includes environment variable setup for:
  - `JAVA_HOME`
  - `ORDS_HOME`
  - `PATH`
- Describes shell scripts and aliases to start, stop, and monitor ORDS.
- Defines ORDS runtime configuration and logging.
- Acts as an operational deployment guide rather than functional design.

### `SDM_Ontready_V2.pptx`
- Lists OntReady V2 staging and target tables.
- Shows naming patterns for data migration and ETL flows:
  - `ontready_siebel_v2_temp`
  - `ONTREADY_MSPI_v2_stg`
  - `ONTREADY_SIEBEL_MOVE_v2_STG`
  - `ONTREADY_SIEBEL_DELETE_v2`
  - `ONTREADY_MSPI_v2`
- Reinforces the same data extraction and staging architecture visible in the release process deck.

### `Streaming Project Monitoring and Support Tools and Teams v2.pptx`
- Documents monitoring and support architecture for MPESA streaming projects.
- Key elements:
  - MPESA Hub, Market G2 Live DB, Reporting DB, BigData target
  - OGGHub and Grafana dashboards
  - Support teams: VOIS L1, EOH L2/L3, and other operational stakeholders
  - Monitoring services for GoldenGate process, server status, and storage reports
- Includes operational support requirements, contract handover items, and service management processes.

### `Streaming to Data Lakehouse submission to MTDA.pptx`
- Proposes a streaming architecture for G2 and Fintech 2.0 data into the MPA Data Lakehouse.
- Shows a hybrid architecture with:
  - OGGHub / Oracle Replicat
  - Kafka collectors and message logs
  - `CKENF2` schema for Oracle processing
  - SAS AML and PostgreSQL Data Lakehouse environment
- Presents multiple implementation options:
  - Option 1: Write to Oracle and PostgreSQL from same OnMerge process
  - Option 2: Extract from Oracle tables and replicate to Data Lakehouse
  - Option 3: Replicate trailfiles into the Data Lakehouse
- Highlights tradeoffs between maintenance, performance, and redundancy.
- Includes a cost/manday comparison for proposed work items.

### `TECHNICAL RECOVERY PLAN Apex and Veridata.docx`
- Defines recovery procedures for the Apex and Veridata systems.
- Covers:
  - Purpose, scope, and roles
  - System descriptions for Oracle WebLogic and Veridata
  - Infrastructure details and dependencies
  - Shutdown/startup procedures for source and target agents
  - Sanity checks for application and agent health
  - Risks, single points of failure, and recovery objectives
- This document supports operational resilience and disaster recovery planning.

### `VODACOM - DIDS Alert Evidentiary and Work Assignment Manual.docx`
- Describes DIDS alert workflow and evidence management.
- Includes:
  - Alerting mechanism and task assignment
  - Team member operations screens
  - Management reports and assignment controls
  - Configuration sections for evidentiary categories and snapshot scheduling
  - Apex metadata validation and snapshot backtrace logging
- It is an operational manual for incident and alert handling in the DIDS environment.

### `whitepage entitlements.xlsx`
- Lists entitlement permissions for roles and systems.
- Examples include:
  - `ABM_Dev_OS_RH`
  - `APEX_DIDS_PROD_APP`
- Contains description, category, request date, and profile mappings.
- This supports access governance for the designed platforms.

## Overall Design Narrative
1. **Data capture and staging**
   - Source systems are largely Oracle-based.
   - Kafka message logging is used as a central staging and integration mechanism.
   - Trigger-driven logic writes incoming records into specialized queues and staging tables.

2. **Processing and replication**
   - Batch jobs regularly process queue entries into downstream targets.
   - Merge procedures and ETL flows support customer/KYC, group/KYC, account, and trade-order data.
   - The design supports both Oracle-native replication and eventual replication into PostgreSQL/Data Lakehouse.

3. **Operational tooling and support**
   - Monitoring uses OGGMon, Grafana, and scheduled scripts.
   - Support responsibilities are defined across VOIS, EOH, and internal teams.
   - Recovery, installation, and entitlement documentation support operational readiness.

4. **Supporting systems**
   - OntReady integrates Siebel, MSPI, RPA, APEX, ORDS, and database workflows.
   - DIDS alert operations and evidentiary workflows provide incident management.
   - Technical recovery plans and installation guides provide resilience and deployment best practices.

## Observations and Recommendations
- The overall architecture is strongly Oracle-centric with Kafka as a bridging layer.
- There is a clear separation between data ingestion, staging, queue processing, and downstream replication.
- Operational and recovery documentation is present, which is good for supportability.
- The system would benefit from explicit data flow diagrams linking the Kafka message log to the Data Lakehouse paths, especially across the three proposed replication options.

---

*Note: This summary was derived from extracted text content across the available `.pptx`, `.pptm`, `.docx`, and `.xlsx` files in the folder.*
