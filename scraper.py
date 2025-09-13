from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import random
import time
from db_connector import get_db_connection

def insert_job_data(cursor, job_details):
    sql = """
          INSERT IGNORE INTO jobs (title, company, location, job_url) 
          VALUES (%s, %s, %s, %s)
          """
          
    try:
        cursor.execute(sql, (
            job_details['title'], 
            job_details['company'], 
            job_details['location'], 
            job_details['url']
        ))
        
    except Exception as e:
        print(f"Error executing insert: {e}")

def main():
    
    db_conn = get_db_connection()
    if not db_conn:
        print("Could not connect to database. Exiting.")
        return

   
    cursor = db_conn.cursor()
    driver = None 
    
    PAGES_TO_SCRAPE = 5
    
    base_url = 'https://www.naukri.com/python-developer-jobs-in-pune'

    try:
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        
        for page_num in range(1, PAGES_TO_SCRAPE+1):
            if page_num == 1:
                 url = base_url
            else:
                url = f"{base_url}-{page_num}"   
        
            print(f"\n--- Scraping Page {page_num} : {url}")
            driver.get(url)
            time.sleep(random.uniform(5,10))

            job_listings = driver.find_elements(By.CSS_SELECTOR, 'div.srp-jobtuple-wrapper')
            print(f"Found {len(job_listings)} job listings on this page.")

            for job in job_listings:
                try:
                    title = job.find_element(By.CSS_SELECTOR, 'a.title').text
                    company = job.find_element(By.CSS_SELECTOR, 'a.comp-name').text
                    location = job.find_element(By.CSS_SELECTOR, 'span.loc-wrap').text
                    job_url = job.find_element(By.CSS_SELECTOR, 'a.title').get_attribute('href')

                    job_details = {
                        "title": title,
                        "company": company,
                        "location": location,
                        "url": job_url
                    }
                    
                    insert_job_data(cursor, job_details)

                except Exception as e:
                    print(f"Could not parse a job listing. Skipping.")
        
        print("Scraping finished. Committing data to the database...")
        db_conn.commit()
        print("Data successfully committed.")

    except Exception as e:
        print(f"An error occurred during the scraping process: {e}")

        db_conn.rollback()
        
        print("Database transaction rolled back.")
        
    finally:
        print("\n Closing resources.")
        if cursor:
            cursor.close()
        if db_conn and db_conn.is_connected():
            db_conn.close()
            print("Database connection closed.")
        if driver:
            driver.quit()

if __name__ == "__main__":
    main()