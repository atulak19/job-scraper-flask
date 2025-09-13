# Automated Job Scraper & Flask Web App

A full-stack web application that automatically scrapes job listings for a specific role and location from Naukri.com and displays them in a clean, user-friendly web interface.

## Tech Stack 💻

- **Backend:** Python, Flask
- **Web Scraping:** Selenium
- **Database:** MySQL
- **Frontend:** HTML, CSS

## Features ✨

- **Automated Scraping:** Scrapes job titles, companies, locations, and URLs.
- **Pagination:** Automatically navigates through multiple search result pages.
- **Database Storage:** Stores all data persistently in a MySQL database.
- **Duplicate Prevention:** Prevents duplicate job listings from being saved.
- **Web Interface:** Displays all scraped jobs in a clean, searchable table.

## Setup and Installation ⚙️

To run this project locally, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
   cd your-repo-name
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the database:**
   - Ensure you have a MySQL server running.
   - Create a database named `job_portal`.
   - Run the SQL command in the `schema.sql` file (or provide it here) to create the `jobs` table.

5. **Configure environment variables:**
   - Create a `.env` file in the root directory.
   - Add your database credentials to the `.env` file:
     ```
     DB_HOST=localhost
     DB_USER=your_mysql_username
     DB_PASSWORD=your_mysql_password
     DB_NAME=job_portal
     ```

6. **Run the application:**
   - To run the scraper: `python scraper.py`
   - To run the web app: `python app.py`

---
