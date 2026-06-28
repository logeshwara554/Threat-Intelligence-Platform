#Threat Intelligence Platform

A web-based Threat Intelligence Platform built with **Python** and **Flask** that helps security analysts collect, manage, and analyze Indicators of Compromise (IOCs). The platform provides a centralized dashboard for monitoring cyber threats and demonstrates how threat intelligence can improve incident response and proactive defense.

---

##Overview

The Threat Intelligence Platform is designed as a prototype SOC tool that allows analysts to store and manage threat intelligence data in one place. It simulates how organizations can track malicious IP addresses, domains, file hashes, URLs, and threat reports to support cybersecurity investigations.

---

##Features

* Interactive Dashboard
* IOC (Indicators of Compromise) Management
* Malicious IP Address Tracking
* Suspicious Domain Monitoring
* Threat Report Management
* Search and Filter Functionality
* SQLite Database Integration
* Responsive Web Interface

---

## Technologies Used

### Backend

* Python
* Flask
* SQLite

### Frontend

* HTML5
* CSS3
* JavaScript

### Database

* SQLite

---

##Project Structure

```
Threat-Intelligence-Platform/
│
├── app.py
├── create_database.py
├── database.db
├── requirements.txt
├── data/
├── static/
├── templates/
├── utils/
└── screenshots/
```

---

##Installation

### Clone the repository

```bash
git clone https://github.com/logeshwara554/Threat-Intelligence-Platform.git
```

### Navigate to the project

```bash
cd Threat-Intelligence-Platform
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

##Dashboard

The dashboard provides a centralized view of threat intelligence, including:

* IOC statistics
* Threat summaries
* Recent threat entries
* Security monitoring information

---

##Project Objectives

* Demonstrate Threat Intelligence concepts
* Build a simple SOC-oriented web application
* Practice Flask web development
* Learn database management using SQLite
* Understand IOC collection and management

---

##Future Improvements

* VirusTotal API Integration
* AlienVault OTX Integration
* AbuseIPDB Integration
* User Authentication
* IOC Severity Scoring
* Threat Feed Automation
* Email Notifications
* REST API Support
* Export Reports (CSV/PDF)

---

##Screenshots

Screenshots of the application are available in the `screenshots/` folder.

---

## Author

Logeshwara

GitHub: https://github.com/logeshwara554

---

##License

This project is developed for educational purposes and cybersecurity portfolio demonstrations.
