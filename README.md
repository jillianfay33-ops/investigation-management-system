# Investigation Management System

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

1. Clone the GitHub repository
2. Create and activate a Python virtual environment
3. Install Django, psycopg, dj-database-url, and python-dotenv
4. Create a `.env` file in the main project folder
5. Add PostgreSQL connection string to the `.env` file using the variable `DATABASE_URL`
6. Run database migrations
7. Start the Django development server

The `.env` file is excluded from GitHub to protect database credentials.

## AI Usage Disclosure

AI tools were used as a learning and development aid during this project. They assisted with database configuration, debugging, and HTML/CSS. 

## Author

Developed as an individual course project by Jillian Fay