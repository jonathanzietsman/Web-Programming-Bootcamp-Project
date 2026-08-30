# 🖥️ IT Helpdesk & Asset Ticketing System

A full-stack enterprise web application built with **Django** to streamline internal company IT support requests. The platform enables employees to report technical issues while empowering IT technicians to track, assign, prioritize, and resolve tickets efficiently.

---

# 📖 Table of Contents

- [Project Overview](#-project-overview)
- [Use Case](#-use-case)
- [High-Level Technical Design](#-high-level-technical-design)
- [Implementation Progress](#-implementation-progress)
- [User Guide](#-user-guide)
- [License](#-license)

---

# 📋 Project Overview

Modern businesses rely heavily on technology. When hardware fails, software crashes, or employees lose access to company systems, productivity suffers.

This application provides a centralized IT Helpdesk where employees can report issues while IT technicians manage, prioritize, assign, and resolve requests through a structured workflow.

The system maintains a complete audit trail from ticket creation through to resolution.

---

# 🎯 Use Case

## Purpose & Real-World Value

Instead of relying on emails, phone calls, or instant messaging, organizations require a centralized support platform that records every IT issue.

The system allows employees to submit support requests while enabling IT technicians to efficiently manage, prioritize, assign, and resolve tickets. This improves communication, reduces downtime, and creates an auditable history of all technical support activities.

---

## 👥 User Roles

### 👤 Employee (Standard User)

**Goal**

Report technical problems and monitor their progress.

**Capabilities**

- Register and securely log in
- View a personal dashboard
- Submit new IT support tickets
- Select categories:
  - Hardware
  - Software
  - Network
  - Access
- Set urgency:
  - Low
  - Medium
  - High
  - Critical
- Add comments to tickets they created
- Monitor ticket status (Open, In Progress, Resolved)

---

### 🛠️ IT Technician (Staff User)

**Goal**

Manage and resolve all company IT requests.

**Capabilities**

- Log into the staff dashboard
- View all submitted tickets with real-time KPI metrics
- Filter tickets by Category, Status, and Urgency
- Assign tickets to IT staff members
- Update ticket status and urgency levels
- Add internal resolution notes invisible to standard users
- Resolve and close completed tickets

---

# 🏗️ High-Level Technical Design

## Technology Stack

### Backend
- Python 3.x
- Django Framework

### Frontend
- HTML5 & CSS3
- Bootstrap 5 & Bootstrap Icons
- Django Templates

### Database
- SQLite3

### Authentication & Authorization
- Django Authentication Engine
- Django Groups & Permissions
- Role-Based Access Control (RBAC)

---

## System Architecture

The application follows Django's **Model-View-Template (MVT)** architecture.
