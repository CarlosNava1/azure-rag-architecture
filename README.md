\# Azure RAG System (Architecture-First)



This project presents a cloud-based Retrieval-Augmented Generation (RAG) system

designed for Microsoft Azure, following an architecture-first and

Infrastructure-as-Code (IaC) approach.


The focus of this project is on \*\*design, automation,

and integration\*\*, 



---



\## Project Goals



\- Design a scalable RAG architecture on Azure

\- Define infrastructure using Infrastructure as Code (Bicep)

\- Integrate Azure services via Python SDKs

\- Demonstrate enterprise-ready cloud design under governance constraints



---



\## High-Level Architecture



Documents

↓

Azure Blob Storage

↓

Azure AI Search (Vector Index)

↓

RAG Backend (Python)

↓

Client / API





---



\## Infrastructure as Code



The infrastructure layer is defined using \*\*Bicep templates\*\*, describing:



\- Azure Blob Storage for document ingestion

\- Azure AI Search for vector-based retrieval

\- Resource grouping and regional configuration



The IaC templates are production-ready and reflect real-world Azure environments.



---



\## RAG Design



The Retrieval-Augmented Generation pipeline follows three explicit stages:



1\. \*\*Ingestion\*\* – documents uploaded to Blob Storage

2\. \*\*Retrieval\*\* – semantic search using Azure AI Search

3\. \*\*Generation\*\* – LLM-based answer generation using retrieved context



This separation ensures modularity, interpretability, and reduced hallucinations.



---





---

---

## Architecture Overview

### Document Storage
Documents are stored in **Azure Blob Storage**, acting as the ingestion layer for
the system.

### Retrieval Layer
Semantic retrieval is performed using **Azure AI Search**, which enables vector-
based search over document embeddings.

### Generation Layer
The generation stage consumes retrieved context and produces grounded responses
using a Large Language Model (LLM). The design is compatible with **Azure OpenAI**.

---

## Infrastructure as Code (IaC)

All Azure resources are defined using **Bicep templates**, following best
practices:

- Modular infrastructure definition
- Parameterized resource names and regions
- Secure defaults (private access, TLS enforcement)

### Defined Resources
- Azure Blob Storage (document ingestion)
- Azure AI Search (semantic retrieval)

> ⚠️ **Deployment Note**  
> Due to Azure for Students subscription governance policies, live resource
> deployment may be restricted. The infrastructure templates are nevertheless
> production-ready and reflect real enterprise Azure environments.

---

## Python Application Design

The application layer uses **Python** and Azure SDKs and is structured into clear,
independent modules:

### Ingestion
Uploads documents to Azure Blob Storage (executed in dry-run mode when deployment
is restricted).

### Retrieval
Represents semantic search queries to Azure AI Search.

### RAG Pipeline
Combines retrieval and generation stages into a single, interpretable pipeline.

---

## Execution

The RAG pipeline can be executed locally in mock mode:

```bash
python -m app.rag_pipeline



\## Deployment Constraints



This project intentionally reflects realistic enterprise constraints.



Due to Azure for Students subscription policies, resource deployment may be

restricted. In such cases, the infrastructure is defined declaratively and

validated conceptually, mirroring governance-controlled enterprise workflows.



---



\## Technologies Used



\- Microsoft Azure (Architecture)

\- Bicep (Infrastructure as Code)

\- Python

\- Azure SDKs

\- Retrieval-Augmented Generation (RAG)



---

Why Architecture-First?

This project reflects how cloud systems are designed in professional environments:

Infrastructure defined declaratively

Code developed independently of deployment permissions

Governance and policy constraints explicitly considered

This approach is commonly used in enterprise, regulated, and large-scale cloud
deployments.

\## Author



Carlos Navarro  

M.Sc. Artificial Intelligence  

Polytechnic University of Madrid





