# MICROSYSTEMS – Retail Field Operations Platform

A Streamlit-based Retail Field Operations Management Application designed to manage Business Development Managers (BDMs), retail outlets, field visits, and operational activities.

## Live Application

**Live URL:**  
https://microsystems-6dhvzemnht4byevxptjy9s.streamlit.app/

### Admin Login Credentials

| Field | Value |
|---|---|
| Username | `admin_test` |
| Password | `Admin@12345` |

**Note:** These are development test credentials. Admin login works when the corresponding account is initialized in the deployed application's database.

---

## 1. Project Overview

The Microsystems Retail Field Operations Platform provides a centralized application with separate Admin and BDM portals.

It enables management to manage BDM accounts, maintain outlet information, monitor field visits, review billing information, and track operational performance.

---

## 2. Admin Portal

The Admin accesses the Management Portal using the administrator credentials.

### Admin Functionalities

- Management Dashboard
- BDM Management
- Outlet Management
- Visit Monitoring
- Billing Management
- User Management
- Operational Performance Monitoring

---

## 3. BDM Account Creation and Login Process

BDM accounts are created and authorized by the Admin through the User Management module.

### Account Creation Process

1. The Admin logs in to the application.
2. The Admin navigates to the User Management section.
3. The Admin creates a BDM user account and assigns the corresponding BDM details.
4. The system creates the user account with login credentials.
5. The authorized BDM can log in using the assigned credentials.
6. After successful authentication, the BDM is redirected to the BDM Portal.

### Initial BDM Login Credential Format

- **Username:** Full BDM name.
- **Initial Password:** First name followed by `@12345`.

**Example:**

| BDM Username | Initial Password |
|---|---|
| `Dhanush P` | `Dhanush@12345` |
| `Ilango M` | `Ilango@12345` |

These are examples of the credential format. The Admin must create the corresponding accounts before BDMs can log in.

### BDM Functionalities

- BDM Dashboard
- My Outlets
- Outlet Details
- Weekly Beat Plan
- Visit Management
- GPS-based Check-in and Check-out
- Visit Checklist
- Visit History
- Field Activity Tracking

---

## 4. Key Features

### Management Operations

- Centralized management dashboard
- BDM account creation and management
- Outlet information management
- Field visit monitoring
- Billing data overview
- User account activation and deactivation

### Field Operations

- Individual BDM dashboard
- Outlet-level information
- Weekly beat planning
- Visit recording and tracking
- GPS-based location verification
- Check-in and check-out tracking
- Visit checklist and action tracking

### Data and Performance

- CSV-based business datasets
- SQLite-based application database
- Operational summaries and visualizations
- Historical visit information

---

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Application Framework | Streamlit |
| Data Processing | Pandas |
| Database | SQLite |
| Data Storage | CSV |
| Visualization | Plotly |
| Location Verification | Browser-based GPS |

---

## 6. Project Structure

```text
MICROSYSTEMS/
│
├── app/
│   ├── main.py
│   ├── pages/
│   ├── services/
│   ├── database/
│   └── ...
│
├── data/
│   ├── bdms.csv
│   ├── outlets.csv
│   ├── billing-monthly.csv
│   └── visit-log.csv
│
├── database/
│   └── SQLite database
│
├── requirements.txt
├── README.md
└── ai_usage.md
```

---

## 7. Local Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/K-Maneesha/MICROSYSTEMS.git
```

### Step 2: Navigate to the Project

```bash
cd MICROSYSTEMS
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python -m streamlit run app/main.py
```

The application will open in your default browser.

---

## 8. Deployment

The application is deployed using Streamlit Community Cloud.

**Live URL:**  
https://microsystems-6dhvzemnht4byevxptjy9s.streamlit.app/

---

## 9. GitHub Repository

https://github.com/K-Maneesha/MICROSYSTEMS

---

## 10. Author

**Maneesha K**  
B.Tech – Information Technology