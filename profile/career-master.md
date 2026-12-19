# Candidate Career Master Profile (Source of Truth)

> **Factual Integrity Rule:** Every resume variant (generic cold/referral or JD-tailored) MUST draw only from verified facts in this file or facts explicitly confirmed by Dharmendra Awasthi. Never fabricate companies, titles, dates, metrics, or unverified technologies.

## Identity & Contact
- **Name:** Dharmendra Awasthi
- **Current Role / Target:** Senior Software Engineer | Targeting Staff Engineer / Technical Lead / Principal Backend Roles
- **Headline Pillars:** Distributed Systems Architecture, High-Throughput Event-Driven Platforms, Technical Leadership
- **Location:** Bengaluru, India (Open to Relocation)
- **Phone:** +91-9454318045
- **Email:** dharamcodes@gmail.com
- **LinkedIn:** linkedin.com/in/dharamcodes
- **GitHub:** github.com/dharamcodes
- **Website:** dharam.codes
- **Total Experience:** Nearly 10 years (since Feb 2017)

## Core Verified Themes & Scale Signals
- **Throughput & Reliability:** 1,500+ TPS e-commerce orchestrator at 99.9% availability using Temporal workflows and the Saga pattern; 1M+ messages/day async leader-worker pipeline on Apache Kafka and ZooKeeper; ~1M daily requests (Airtel Customer Query Management); ~800K daily visitors (e-commerce product induction platform); 10M+ subscribers (Airtel region-sharded billing); 5M+ subscribers and millions of daily CDRs via Spring Batch ETL (CSG).
- **Latency & Efficiency:** Reduced average API response time by 50% while meeting p99.9 latency SLAs (Ness / Pearson edtech engagement via REST-to-gRPC, Redis caching + concurrency); cut peak-load API latency by 35% (Aristocrat via reactive streams/non-blocking execution); cut API latency from 800 ms to under 200 ms (Oracle via SQL optimization + Redis); improved application runtime by 30% (Amdocs); reduced code duplication by 35% (Airtel); raised throughput by 20% (Aristocrat); sped up feature delivery by 25% via reusable UI library across 3 teams (CSG).
- **Operational & Delivery Impact:** Cut monthly production issues from 80–100 to 10–15 via Prometheus, Grafana, and ELK alerting to isolate bottlenecks and ship root-cause fixes (Luxoft); delivered MVP in 3 months owning HLD/LLD for 8+ major features (Luxoft); delivered greenfield Content Processing platform comprising 10+ microservices on Java/Spring Boot, Apache Kafka, ZooKeeper, and Temporal/Saga orchestration in 4 months (Ness); maintained 100% SLA compliance for production system uptime and incident response across Feb 2017–Sep 2018 (Amdocs); 99.5% availability on event-sourced audit trail powered by RabbitMQ (Aristocrat); 95% test coverage via TDD, Testcontainers, and WireMock across 12+ standardized OpenAPI services (Airtel).
- **Staff+ Scope & Cross-Org Leadership:** Owned architecture governance, engineering standards, technical RFCs, capacity planning, SLO/SLI targets, and REST/GraphQL API alignment across 3+ business units (Luxoft); owned cross-team technical strategy and roadmaps across 4 client accounts (Ness); worked with distributed European teams including Poland on banking, e-commerce, and edtech engagements; mentored 4 engineers including 2 trainees converted to full-time offers through ADRs, architecture reviews, and code standards (Ness); led 3 engineers on region-sharded billing microservices serving 10M+ subscribers (Airtel); ran technical and system design interviews (Luxoft).
- **AI & Modern Platform Engineering:** Built Python and Multimodal RAG pipelines with LangChain and Chroma matching new migration tickets to past fixes and suggesting remedies for a large data-migration program; cut manual catalog description writing by 60% using Generative AI on a multi-source e-commerce catalog aggregator; built runtime feature-toggle system on Spring Cloud Config for staged rollouts and A/B testing without rollbacks or production freezes.

## Technical Inventory
- **Architecture & Governance:** Distributed Systems, System Design (HLD/LLD), Platform Engineering, Scalability Engineering, Microservices, Event-Driven Architecture, Event Sourcing, CQRS, Saga, Fault Tolerance, Concurrency, Reactive Streams, OAuth 2.0 (OAuth2), mutual TLS (mTLS)
- **Languages & Frameworks:** Java (17+), Python, Spring Boot, Spring WebFlux, Spring Modulith, Spring Batch, Spring Data JPA (Hibernate), Spring Cloud Config, Resilience4J, Temporal, REST APIs, gRPC, GraphQL, OpenAPI, TM Forum Open APIs, ReactJS
- **Data & Messaging:** Apache Kafka, ZooKeeper, RabbitMQ, Redis, PostgreSQL, MongoDB, SQL Query Optimization
- **Cloud & Infra:** AWS (EKS, ECS, ECR, Fargate, Lambda, API Gateway, SQS, SNS, MSK, RDS, Aurora, DynamoDB, ElastiCache, S3, ALB/NLB, VPC, IAM, Secrets Manager, CloudWatch), Docker, Kubernetes, OpenShift
- **Delivery, Testing & Observability:** Jenkins, Gradle, CI/CD, Testcontainers, WireMock, Prometheus, Grafana, ELK Stack, SLO / SLI, Production Incident Management, Capacity Planning, Distributed Caching, Root-Cause Analysis
- **AI & LLMs:** GenAI Integration, RAG Pipelines, Multimodal RAG, LangChain, Chroma
- **Leadership & Strategy:** Cross-Team Technical Strategy, Technical Roadmaps, Technical RFCs, ADRs, Architecture Governance, Engineering Standards, Architecture Reviews, Mentoring, System Design Interviews, Agile/Scrum, TDD, Code Reviews

## Chronological Experience

### 1. Luxoft — Senior Software Engineer (Jul 2024 – Present | Bengaluru, India)
- Domains: Banking (with distributed European teams including Poland), e-commerce (product induction platform with ~800K daily visitors, high-throughput orchestrator, multi-source e-commerce catalog aggregator), large data-migration program.
- Architected e-commerce orchestrator handling 1,500+ TPS at 99.9% availability using Temporal workflow orchestration and the Saga pattern, with capacity planning tied to SLO/SLI targets.
- Designed asynchronous leader-worker architecture on Apache Kafka and ZooKeeper processing 1M+ messages/day.
- Owned HLD and LLD for 8+ major features and shipped MVP in 3 months.
- Cut monthly production issues from 80–100 to 10–15 on an e-commerce product induction platform serving ~800K daily visitors using Prometheus, Grafana, and ELK alerts to isolate bottlenecks and fix root causes.
- Wrote Python and Multimodal RAG pipelines using LangChain and Chroma during a large data migration to match new tickets with past fixes and suggest remedies.
- Built multi-source e-commerce catalog aggregator and cut manual product-description writing by 60% using Generative AI (GenAI).
- Built OAuth2/mTLS-secured services using Resilience4J for fault tolerance across AWS (EKS, ECS, Lambda, API Gateway, SQS, SNS, RDS, DynamoDB, CloudWatch) and OpenShift with Jenkins and Gradle delivery pipelines.
- Set engineering standards and governed REST and GraphQL API contracts through technical RFCs across 3+ business units.
- Worked with distributed European teams (including Poland) on banking systems; ran technical and system design interviews.

### 2. Ness Digital Engineering — Engineering Lead (May 2023 – May 2024 | Bengaluru, India)
- Domains: Greenfield Content Processing platform (10+ microservices, Apache Kafka), Pearson edtech engagement with European colleagues.
- Architected a greenfield Content Processing platform (10+ microservices) in Java, Spring Boot, Apache Kafka, and ZooKeeper with Temporal and Saga orchestration, and delivered it in 4 months.
- Reduced average API response time by 50% while meeting p99.9 latency SLAs at Pearson through REST-to-gRPC migration, Redis caching, and concurrent processing.
- Mentored 4 engineers (including 2 trainees who earned full-time offers) through ADRs, architecture reviews, and code standards.
- Designed runtime feature-toggle system on Spring Cloud Config so teams could run staged rollouts and A/B tests without rollbacks or production freezes.
- Set up Prometheus, Grafana, and ELK alerting across platform services to support production incident management.
- Owned cross-team technical strategy and roadmaps across 4 client accounts while working with European colleagues on the Pearson edtech engagement.

### 3. Airtel Africa — Senior Software Engineer II (Feb 2022 – May 2023 | Gurugram, India)
- Led a team of 3 engineers building region-sharded distributed billing microservices in Java, Spring Boot, MongoDB, and AWS serving 10M+ subscribers.
- Built features for a centralized Customer Query Management platform handling ~1M daily requests across India and Africa, cutting customer query resolution time by 40%.
- Refactored legacy domain modules into modular RESTful APIs, reducing code duplication by 35%.
- Standardized OpenAPI specifications across 12+ services and maintained 95% test coverage through TDD, Testcontainers, and WireMock.

### 4. Aristocrat Technologies — Senior Software Engineer (Jul 2021 – Feb 2022 | Gurugram, India)
- Domains: Class 2/3 gaming engines (core Java microservices, async RabbitMQ queues/messaging, event-sourced audit trail, reactive pipeline).
- Raised throughput by 20% by performance-tuning core Java microservices and async RabbitMQ queues/messaging behind Class 2/3 gaming engines.
- Implemented a fault-tolerant, event-sourced audit trail using RabbitMQ event messaging, maintaining 99.5% system availability.
- Cut peak-load API response latency by 35% using reactive streams, non-blocking execution, and RabbitMQ async messaging.

### 5. Oracle — Member of Technical Staff (Jan 2021 – Jul 2021 | Bengaluru, India | Project-based role, ended at project completion)
- Designed 20+ TM Forum Open API-aligned Order Management REST APIs in Java and Spring Boot for a large-scale SaaS OMS platform.
- Cut API response latency from 800 ms to under 200 ms through SQL query optimization and Redis caching.

### 6. CSG International — Development Consultant (Sep 2018 – Nov 2020 | Bengaluru, India)
- Developed 3 core Java backend microservices, Spring Batch ETL pipelines processing millions of daily CDRs, and ReactJS modules serving 5M+ subscribers.
- Built a reusable UI component library adopted by 3 development teams, speeding up feature delivery by 25%.

### 7. Amdocs — System Analyst (Feb 2017 – Sep 2018 | Pune, India)
- Improved application runtime by 30% by refactoring legacy Java code and optimizing complex SQL queries.
- Maintained 100% SLA compliance for production system uptime and incident response across Feb 2017 – Sep 2018 through monitoring and root-cause analysis.

## Open-Source Projects
- **smc4j:** Java 17+ trading library implementing Smart Money Concepts (SMC) algorithms (`github.com/smc4j/smc4j`).
- **tragepro-api:** Event-driven Spring Boot REST API built with Spring Modulith and Temporal (`github.com/dharamcodes/tragepro-api`).

## Education
- **Advanced General Management Program (AGMP), General Management** — Institute of Management Technology (IMT), Ghaziabad (2022–2024)
- **PG Diploma in Advanced Computing (PG-DAC)** — Centre for Development of Advanced Computing (C-DAC), Hyderabad (2016–2017)
- **B.Tech, Computer Science & Engineering** — Babu Banarasi Das (BBD) University, Lucknow (2011–2015)

