from flask import Flask, render_template
from db_connector import get_db_connection

app = Flask(__name__)

@app.route('/')

def index():
    
    conn = get_db_connection()
    
    if not conn:
        return "<h1> An error occured : Database could not connect !!! </h1>"
    
    cursor = conn.cursor(dictionary=True)
    
    query = 'SELECT title, company, location, job_url FROM jobs ORDER BY scraped_date DESC'
    
    cursor.execute(query)
    
    jobs = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', jobs=jobs)

if __name__ == '__main__':
    app.run(debug=True)