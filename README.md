# MICROSYSTEMS – Retail Field Operations Platform

A Streamlit-based Retail Field Operations Management Application designed to manage Business Development Managers (BDMs), retail outlets, field visits, and operational activities.

## Project Overview

The Microsystems Retail Field Operations Platform provides a centralized application with separate Admin and BDM portals.

It helps management monitor field operations, manage BDM accounts, maintain outlet information, track visits, and review operational performance.

---

## 1. Admin Portal – Login Credentials

**Role:** Admin / Management

| Field | Credentials |
|---|---|
| Username | `admin_test` |
| Password | `Admin@12345` |

**Note:** These are development test credentials. They will work in the deployed application only if the corresponding Admin account has been initialized in its database.

### Admin Functionalities

- Management Dashboard
- BDM Management
- Outlet Management
- Visit Monitoring
- Billing Management
- User Management
- Operational Performance Monitoring

---

## 2. BDM Portal – Example Login Credentials

**Role:** Business Development Manager

BDM accounts are created by the Admin through the User Management section.

The initial login credentials follow this format:

- **Username:** Full BDM name
- **Password:** First name followed by `@12345`

### Example Credentials

| BDM Username | Example Password |
|---|---|
| `Dhanush P` | `Dhanush@12345` |
| `Ilango M` | `Ilango@12345` |
| `Vetri S` | `Vetri@12345` |
| `Prakash M` | `Prakash@12345` |
| `Sundar R` | `Sundar@12345` |

**Important:** The above are examples illustrating the initial credential format. They are not confirmation that these accounts already exist in the deployed application. The Admin must create the corresponding BDM accounts before they can log in.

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

## 3. Live Application

**Access the deployed application here:**

https://microsystems-6dhvzemnht4byevxptjy9s.streamlit.app/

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

