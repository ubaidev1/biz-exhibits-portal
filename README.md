# PropertyBiz

PropertyBiz is a robust, Django-based business directory and exhibition platform designed to help users discover, filter, and save profiles of registered businesses and exhibitors. The application empowers event organizers, users, and business owners to manage and view comprehensive business information, including product details, contact logic, exhibition histories, awards, and more. 

## Features

- **Business Directory:** View a comprehensive list of businesses and exhibitors. Complete details including company history, product lists, keywords, and awards (Innovation Award, CF Award, Green Award Exhibitor, etc) are available for each business.
- **Search & Filter:** Advanced search features combined with tag-based filtering.
- **User Authentication:** Complete user management system including user registration, sign in, email verification, password reset flows, and profile management.
- **Favorites:** Authenticated users can save their favorite businesses for quick reference.
- **Stripe Payments Integration:** Built-in support for processing payments using Stripe via a payment modal system.
- **Database Driven:** Powered by Django's ORM mapped to robust schemas specifically modeling enterprise scales, trade forms, registered capitals, and more.

## Tech Stack

- **Backend:** Python, Django 5.0.6
- **Database:** PostgreSQL (via psycopg2-binary)
- **Payments:** Stripe 9.9.0
- **Data processing:** Pandas and Openpyxl
- **Environment Management:** django-environ

## Prerequisites

Before setting up the project locally, please ensure you have the following installed on your machine:
- Python (3.10+)
- PostgreSQL server (running locally or remotely)
- Pip (Python Package Installer)
- Virtual Environment tool (such as venv)

## Local Setup Instructions

Follow these steps to set up the project on your local machine:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/propertybiz.git
   cd propertybiz
   ```

2. **Create and Activate a Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Linux/MacOS
   # venv\Scripts\activate   # On Windows
   ```

3. **Install Dependencies:**
   Install required Python packages listed in `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration:**
   Create a `.env` file in the project base directory based on the provided `.env.example`.
   ```bash
   cp .env.example .env
   ```
   Open the `.env` file and set the required variables including your Postgres Database credentials, Stripe API keys, and Email Configuration keys for local testing.

5. **Database Setup:**
   Make sure your PostgreSQL server is running, and create a database matching the `DATABASE_NAME` value in your `.env`. 
   Apply the Django migrations properly:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a Superuser (Optional but Recommended):**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to configure an admin account for backend management.

7. **Run the Development Server:**
   ```bash
   python manage.py runserver
   ```
   Your application will now run at `http://127.0.0.1:8000/`.

## License

All rights reserved. Use of this codebase is restricted as per the repository's licensing terms.