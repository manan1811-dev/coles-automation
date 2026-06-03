import mysql.connector
import json

def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="coles"
    )

def fetch_category_url():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT url
    FROM urls
    WHERE status = 'pending'
      AND id BETWEEN 15182 AND 18978
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    return rows

def create_category_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_category (
            id INT AUTO_INCREMENT PRIMARY KEY,
            product_url TEXT,
            category JSON
        )
    """)

    conn.commit()
    conn.close()

def insert_product_category(product_url, category):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO product_category (product_url, category)
    VALUES (%s, %s)
    """

    cursor.execute(
        query,
        (
            product_url,
            json.dumps(category)
        )
    )

    conn.commit()
    conn.close()

def update_url_status(url):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE urls
    SET status = 'success'
    WHERE url = %s
    """

    cursor.execute(query, (url,))
    conn.commit()
    conn.close()
    
def fetch_category():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT category
    FROM product_category
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    return rows

# select the category and count of products in each category, ordered by count descending.
# SELECT
#     JSON_UNQUOTE(JSON_EXTRACT(category, '$[0].subcategory')) AS subcategory,
#     COUNT(*) AS total
# FROM product_category
# GROUP BY subcategory
# ORDER BY total DESC;
