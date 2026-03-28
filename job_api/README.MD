# Job Application API - Odoo Custom Module

**Technical Test - Odoo Developer**  
API Integration + HR Recruitment Menu

---

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Module Structure](#module-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [API Documentation](#api-documentation)
- [Testing with Postman](#testing-with-postman)
- [Postman Collection](#postman-collection)
- [HR Menu Integration](#hr-menu-integration)
- [Screenshots](#screenshots)
- [Author](#author)

---

## Overview

This module provides a custom REST API endpoint for Odoo that allows external systems to submit job applications programmatically. The submitted data is automatically saved to Odoo's native recruitment system (`hr.applicant`) and is immediately accessible through the standard HR Recruitment menu — including Kanban View, List View, and Form View.

This module was developed as part of a technical test for an Odoo Developer position.

---

## Tech Stack

- Odoo 16 / 17 (Community or Enterprise)
- Python 3.10+
- PostgreSQL
- Postman (for API testing)

---

## Module Structure

```
job_api/
├── docs/
│   ├── postman/
│   └── screenshots/
├── __init__.py
├── __manifest__.py
├── README.md
└── controllers/
    ├── __init__.py
    └── main.py
```

| File | Description |
|------|-------------|
| `__manifest__.py` | Module metadata and dependency declaration |
| `__init__.py` | Root package initializer, imports the controllers package |
| `controllers/__init__.py` | Controllers package initializer, imports main.py |
| `controllers/main.py` | Core logic — defines the HTTP route and handles API requests |
| `docs/postman/` | Postman collection for API testing |
| `docs/screenshots/` | Screenshots for documentation |

---

## Requirements

### Odoo Modules (Built-in)

The following Odoo built-in module must be installed before installing this custom module:

| Module Name | Technical Name | Purpose |
|-------------|----------------|---------|
| Recruitment | `hr_recruitment` | Manages job positions and applicant records |
| Employees | `hr` | Core HR module — installed automatically as a dependency |
| Discuss | `mail` | Messaging and chatter — installed automatically as a dependency |

> Installing the **Recruitment** module is sufficient. Odoo will automatically resolve and install `hr` and `mail` as dependencies.

---

## Installation

### Step 1 - Clone or Copy the Module

Place the `job_api` folder inside your Odoo custom addons directory.

```bash
git clone https://github.com/daffautomo23/job_api.git /path/to/odoo/custom_addons/job_api
```

### Step 2 - Register the Addons Path

Open your Odoo configuration file (`odoo.conf`) and ensure the custom addons path is registered:

```ini
addons_path = /usr/lib/python3/dist-packages/odoo/addons,/path/to/odoo/custom_addons
```

### Step 3 - Install the Recruitment Module

1. Open Odoo in your browser: `http://localhost:8069`
2. Go to **Apps**
3. Search for `Recruitment`
4. Click **Install**

### Step 4 - Activate Developer Mode

1. Go to **Settings**
2. Scroll to the bottom and click **Activate the Developer Mode**
3. The URL will change to include `?debug=1`

### Step 5 - Update the App List

1. Go to **Apps**
2. Click **Update Apps List**
3. Click **Update** on the confirmation dialog

### Step 6 - Install the Job Application API Module

1. In the **Apps** menu, remove the "Apps" filter if present
2. Search for `Job Application API`
3. Click **Install**

### Step 7 - Restart the Odoo Server

```bash
# If running manually
python odoo-bin -u job_api -d your_database_name

# If running as a service
sudo systemctl restart odoo
```

---

## API Documentation

### Endpoint

```
POST /api/job/apply
```

### Base URL

```
http://localhost:8069
```

### Authentication

```
auth: public (no authentication required)
```

### Request Format

The endpoint uses Odoo's JSON-RPC format. All request parameters must be placed inside the `params` object.

#### Headers

```
Content-Type: application/json
```

#### Request Body

```json
{
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "name": "Budi Santoso",
        "email": "budi@mail.com",
        "phone": "08123456789",
        "job_id": 1,
        "cover_letter": "Saya tertarik dengan posisi ini"
    }
}
```

#### Request Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Full name of the applicant |
| `email` | string | Yes | Email address of the applicant |
| `phone` | string | Yes | Phone number of the applicant |
| `job_id` | integer | Yes | ID of the job position in Odoo |
| `cover_letter` | string | Yes | Cover letter or motivation statement |

### Field Mapping to Odoo Model `hr.applicant`

| API Input Field | Odoo Field | Description |
|----------------|------------|-------------|
| `name` | `partner_name` | Applicant's full name |
| `email` | `email_from` | Applicant's email |
| `phone` | `partner_phone` | Applicant's phone number |
| `job_id` | `job_id` | Related job position (Many2one) |
| `cover_letter` | `description` | Application description / cover letter |

### Success Response

```json
{
    "jsonrpc": "2.0",
    "id": null,
    "result": {
        "status": "success",
        "message": "Application submitted successfully",
        "data": {
            "applicant_id": 5,
            "applicant_name": "Budi Santoso",
            "job": "Chief Executive Officer"
        }
    }
}
```

### Error Response

```json
{
    "jsonrpc": "2.0",
    "id": null,
    "result": {
        "status": "error",
        "message": "Missing required fields: email, phone"
    }
}
```

### Error Scenarios

| Scenario | Response Message |
|----------|-----------------|
| Missing required fields | `Missing required fields: [field_name]` |
| Invalid job_id format | `job_id must be an integer` |
| job_id not found in database | `Job position with ID {id} not found` |
| Server/database error | `Failed to save application: [error detail]` |

---

## Testing with Postman

### Step 1 - Check Available Job Positions

Before testing, retrieve the job ID from Odoo:

1. Open Odoo and go to **Recruitment**
2. Click **Job Positions**
3. Open any position and check the URL — the number after `id=` is the `job_id`

Example: `http://localhost:8069/web#id=1&model=hr.job` — so `job_id` is `1`

### Step 2 - Configure Postman

| Setting | Value |
|---------|-------|
| Method | POST |
| URL | `http://localhost:8069/api/job/apply` |
| Header | `Content-Type: application/json` |
| Body type | raw - JSON |

### Step 3 - Enter the Request Body

```json
{
    "jsonrpc": "2.0",
    "method": "call",
    "params": {
        "name": "Budi Santoso",
        "email": "budi@mail.com",
        "phone": "08123456789",
        "job_id": 1,
        "cover_letter": "Saya tertarik dengan posisi ini"
    }
}
```

### Step 4 - Send the Request

Click **Send** and verify the response shows `"status": "success"`.

---

## Postman Collection

A ready-to-use Postman collection is provided for testing the API endpoint.

### Import Instructions

1. Open Postman
2. Click **Import** (top left)
3. Select the file: `docs/postman/Job Application API - Odoo.postman_collection.json`
4. Click **Import**
5. The collection `Job Application API - Odoo` will appear in your sidebar
6. Open the request **POST - Submit Job Application**
7. Adjust the `job_id` value to match an existing job position in your Odoo instance
8. Click **Send**

### Environment Setup (Optional)

If you want to switch between environments (local, staging, production), create a Postman Environment with the following variable:

| Variable | Initial Value |
|----------|---------------|
| `base_url` | `http://localhost:8069` |

Then replace the URL in the request with:
```
{{base_url}}/api/job/apply
```

---

## HR Menu Integration

Once the API call is successful, the application data is immediately available in the Odoo HR Recruitment menu without any additional configuration.

### Accessing the Data

Navigate to: **Recruitment -> Applications -> All Applications**

The submitted application will appear in all three views:

**Kanban View**  
Applications are displayed as cards grouped by recruitment stage. Newly submitted applications appear in the first stage (New Application).

**List View**  
Click the list icon in the top-right corner. Applications are displayed in a tabular format with columns for applicant name, job position, email, and stage.

**Form View**  
Click any application record to open the full form, showing all submitted fields including name, email, phone, job position, and cover letter.

---

## Screenshots

### 1. Module Installation

![Module Installation](docs/screenshots/01_module_install.png)

### 2. Postman - Request Configuration

![Postman Request](docs/screenshots/02_postman_request.png)

### 3. Postman - Success Response

![Postman Response](docs/screenshots/03_postman_response.png)

### 4. Recruitment - Kanban View

![Kanban View](docs/screenshots/04_kanban_view.png)

### 5. Recruitment - List View

![List View](docs/screenshots/05_list_view.png)

### 6. Recruitment - Form View

![Form View](docs/screenshots/06_form_view.png)


---

## Author

**Daffa Utomo**  
ERP Developer (Odoo)
Email: daffautomo54@gmail.com 
GitHub: github.com/daffautomo23 
LinkedIn: linkedin.com/in/daffautomo

---

## License

This project is developed for technical assessment purposes.