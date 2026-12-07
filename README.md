# Investigation Management System

Live Application

Public URL:(https://investigation-management-system-config-1ty7qyyqf-jill24.vercel.app/)

## Project Overview

The Investigation Management System is a web-based application designed for law enforcement agencies. It assists detectives, investigators, and police administrators in organizing and managing criminal investigation records in one centralized system.

The application manages cases, investigators, evidence, witnesses, investigator assignments, and case progress updates.

## Technologies Used

- Python
- Django
- PostgreSQL / Neon 
- HTML
- CSS
- Bootstrap 5
- GitHub

## Database Design

This application uses a PostgreSQL database with seven main tables:

1. Cases
2. Investigators
3. Case Assignments
4. Evidence
5. Witnesses
6. Case Witnesses
7. Case Updates

The database uses primary keys and foreign keys to connect related records. It also uses unique constraints to prevent duplicate records, such as duplicate case numbers and duplicate investigator assignments to the same case.

The database schema is included in `config/schema.sql`. 

The Entity Relationship Diagram is provided separately.

## Application Features

- Dashboard displaying total cases, open cases, closed cases, and investigators
- Cases organized by status
- View investigation cases and their details
- Create, edit, and delete cases
- View investigator information
- View evidence and witness records
- View case updates and investigator assignments
- Create investigator assignments and automatically record a related case update
- Input validation when creating or editing cases

## Database Operations

The application reads information from PostgreSQL. It creates, updates, and deletes case records through the website. Related information is retrieved using foreign-key relationships. 

The dashboard uses database aggregation to count cases by status.

## Database Transaction

When a new investigator assignment is created, the application uses Django's `transaction.atomic()` to save both the assignment record and a related case update as one transaction.

If an error occurs during the transaction, the database can roll back the changes so that incomplete related records are not saved.

## Running the Project Locally

1. Clone the GitHub repository.
2. Create and activate a Python virtual environment.
3. Navigate to the config directory, where manage.py is located.
4. Install the required packages:
pip install django psycopg[binary] dj-database-url python-dotenv
5. Create a .env file in the main project folder.
6. Add your PostgreSQL connection string using the variable DATABASE_URL.
7. Run database migrations:
python manage.py migrate
8. Start the development server:
python manage.py runserver

The `.env` file is excluded from GitHub to protect database credentials.

## AI Usage Disclosure

AI tools were used as a learning and development aid during this project. They assisted with database configuration, debugging, and HTML/CSS. 

## Author

Developed as an individual course project by Jillian Fay