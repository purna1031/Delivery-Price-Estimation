import os
import random
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import errorcode, Error


# Load environment variables from .env file
load_dotenv()

# --- Database Setup and Tools ---

def setup_database():
    """Initializes the MySQL database and creates tables."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Create users table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id VARCHAR(255) PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255),
            phone VARCHAR(50)
        )
        ''')

        # Create delivery_requests table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS delivery_requests (
            ticket_id VARCHAR(255) PRIMARY KEY,
            user_id VARCHAR(255),
            inputs TEXT NOT NULL,
            total_price DOUBLE,
            status VARCHAR(50),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
        ''')

        # Create escalation_tickets table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS escalation_tickets (
            escalation_id INT AUTO_INCREMENT PRIMARY KEY,
            ticket_id VARCHAR(255),
            error_message TEXT NOT NULL,
            logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (ticket_id) REFERENCES delivery_requests(ticket_id)
        )
        ''')

        print("Database setup complete.")

    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Invalid MySQL username or password")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("Database does not exist")
        else:
            print(err)
    finally:
        cursor.close()
        conn.close()

def get_db_connection():
    """Returns a MySQL database connection using environment variables."""
    try:
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'your_username'),
            password=os.getenv('DB_PASSWORD', 'your_password'),
            database=os.getenv('DB_NAME', 'your_database')
        )
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        raise
def ensure_user_exists(user_id, name="Unknown", email=None, phone=None):
    """Checks whether the user exists; if not, creates a new user."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users WHERE user_id = %s", (user_id,))
    result = cursor.fetchone()
    if not result:
        cursor.execute(
            "INSERT INTO users (user_id, name, email, phone) VALUES (%s, %s, %s, %s)",
            (user_id, name, email, phone)
        )
        conn.commit()
        print(f"User {user_id} created successfully.")
    cursor.close()
    conn.close()

def create_request_entry(ticket_id, user_id, inputs):
    """Creates an initial record for the delivery request."""
    ensure_user_exists(user_id, name="AutoUser", email="autogen@example.com")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO delivery_requests (ticket_id, user_id, inputs, status) VALUES (%s, %s, %s, %s)",
        (ticket_id, user_id, str(inputs), 'pending')
    )
    conn.commit()
    cursor.close()
    conn.close()


def update_request_status(ticket_id, total_price, status):
    """Updates the request with the final price and status."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE delivery_requests SET total_price = %s, status = %s WHERE ticket_id = %s",
        (total_price, status, ticket_id)
    )
    conn.commit()
    cursor.close()
    conn.close()

def create_escalation_ticket(ticket_id, error_message):
    """Logs a failure in the escalation table."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO escalation_tickets (ticket_id, error_message) VALUES (%s, %s)",
        (ticket_id, error_message)
    )
    cursor.execute(
        "UPDATE delivery_requests SET status = 'failed' WHERE ticket_id = %s",
        (ticket_id,)
    )
    conn.commit()
    cursor.close()
    conn.close()

# --- External API Tools ---

def calculate_distance_api(distance_input):
    """
    Simulates a call to a distance calculation API like Google Maps.
    Returns the distance in km or None if the API fails.
    """
    print(f"-> Calling Distance API for: {distance_input}...")
    if random.random() < 0.1:
        print("-> Distance API call failed.")
        return None
    
    print(f"-> Distance API call successful. Distance: {distance_input} km.")
    return float(distance_input)




if __name__ == '__main__':
    setup_database()
