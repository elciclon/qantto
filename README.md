# 📦 Qantto - Inventory & Invoicing API

Qantto is a robust, professional-grade API designed to manage inventory and invoicing workflows for existing frontends. It provides a complete CRUD implementation to handle stock, track sales, and manage billing data, ensuring reliable data delivery for operational systems.

## 🚀 Overview
Qantto serves as the backend engine for inventory and invoicing management. It streamlines core business operations by exposing a structured API, enabling seamless integration with existing frontends for real-time inventory tracking and financial recording.

* **API First:** Built with Django REST Framework to ensure a scalable and secure CRUD interface for inventory and invoice data.
* **Business Logic:** Facilitates the creation, reading, updating, and deletion of key operational records, from stock levels to customer billing.
* **Payment Integration:** Securely integrated with **Stripe** as the primary payment gateway to handle invoicing and transaction processing.
* **Scalable Data Layer:** Utilizes PostgreSQL, optimized for reliable data integrity and fast performance in business-critical environments.

## 🧱 Architecture
* **Backend:** Python 3.11, Django REST Framework, PostgreSQL 16.
* **Data Layer:** Full CRUD implementation for inventory management, products, customers, and invoicing.
* **Payments:** Integrated Stripe API for secure transaction and payment processing.
* **Integrations:** Designed for seamless connectivity with external frontend services.
* **Authentication:** Integrated Google OAuth2.

## ⚙️ Bootstrap
To get the development environment up and running:

```bash
# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py migrate

# 4. Create an admin user
python manage.py createsuperuser

# 5. Launch the server
python manage.py runserver
