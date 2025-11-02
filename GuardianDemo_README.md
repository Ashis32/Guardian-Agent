# 🛰️ GuardianDemo — Automated CloudWatch Incident Response System

**GuardianDemo** is an AWS-powered monitoring and automation prototype that detects application errors in real time, sends alerts to Slack, and automatically creates Jira tickets for incidents.  
This system helps DevOps teams reduce manual monitoring efforts and achieve faster incident resolution through automation.

---

## 📘 Table of Contents
1. Overview
2. Key Features
3. Architecture
4. How It Works
5. Setup Guide
6. Environment Variables
7. Testing the System
8. Troubleshooting
9. Security
10. Future Enhancements
11. License

---

## 🧭 Overview
GuardianDemo provides automated incident management by integrating:
- AWS CloudWatch for log monitoring and alarms
- AWS Lambda for automation logic
- Slack for real-time alerts
- Jira for automatic ticket creation

It monitors EC2 application logs, detects `ERROR` patterns, and executes a workflow that alerts teams and logs incidents automatically.

---

## ⚙️ Key Features
✅ Real-Time Error Detection  
✅ Automated Slack Alerts  
✅ Auto Jira Ticketing  
✅ Serverless Design  
✅ Extensible integration

---

## 🏗️ Architecture
```mermaid
graph TD;
    A[EC2 App (app.log)] --> B[CloudWatch Log Group];
    B --> C[Metric Filter (ErrorCount)];
    C --> D[CloudWatch Alarm];
    D --> E[EventBridge Rule];
    E --> F[Lambda Function];
    F --> G[Slack Alert];
    F --> H[Jira Ticket];
```
---

## 🧩 Setup Guide
Step-by-step setup is included to integrate CloudWatch, EventBridge, Lambda, Slack, and Jira.

---

## 🔐 Environment Variables
| Variable | Example |
|-----------|----------|
| `SLACK_WEBHOOK_URL` | `https://hooks.slack.com/services/...` |
| `JIRA_API_TOKEN` | `ATATT3xFfGF0...` |

---

## 📜 License
This project is distributed under the **MIT License**.

---

## 🧑‍💻 Maintainer
**Developer:** Guardian Team   
**Project:** GuardianDemo — Automated Incident Response System
