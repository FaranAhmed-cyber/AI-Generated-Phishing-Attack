from flask import Flask, render_template, request
import csv
from datetime import datetime  # TimeStamp ke liye import kiya gaya

app = Flask(__name__, template_folder='.')

# CSV file ka naam
CSV_FILENAME = 'submissions.csv'


# CSV headers initialize karne ka function
def initialize_csv():
    """Checks if CSV file exists and writes headers if it is new or empty."""
    try:
        with open(CSV_FILENAME, 'r') as f:
            if f.read(1):
                return
    except FileNotFoundError:
        pass

    with open(CSV_FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        # TimeStamp column add kiya gaya
        writer.writerow(['Timestamp', 'Email', 'Current_Password', 'New_Password', 'Re_type_Password'])


initialize_csv()


# Pehla route jo sirf HTML dikhayega (GET request)
@app.route('/', methods=['GET'])
def show_password_change_ui():
    """Renders the main password change form."""
    return render_template('password_change.html')


# Naya route jo button press hone par run hoga (POST request)
@app.route('/change_password', methods=['POST'])
def process_form_data():
    """Fetches data from the form, validates it, and saves it to a CSV file."""
    if request.method == 'POST':
        # 1. Data fetch karna
        user_email = request.form['user_email']
        current_password = request.form['current_pass']
        new_password = request.form['new_pass']
        retype_password = request.form['retype_pass']

        # NEW VALIDATION 1: Check karna ki koi field khali toh nahi hai
        if not all([user_email, current_password, new_password, retype_password]):
            # Agar koi bhi field khali ho, toh error message return karein
            return "<h2>Validation Error</h2><p>Please fill out all the fields before proceeding.</p>", 400

        # VALIDATION 2: Password Mismatch Check
        if new_password != retype_password:
            # Agar password match nahi hote, toh error message return karein
            return "<h2>Validation Error</h2><p>New password and Re-type new password do not match. Please try again.</p>", 400

        # Agar saari validation theek hain, toh data ko CSV file mein store karna
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current time lein

            with open(CSV_FILENAME, mode='a', newline='') as file:
                writer = csv.writer(file)
                # Timestamp ke saath data store karein
                writer.writerow([user_email, current_password, new_password, retype_password])

            # Success message wapis bhejna
            return f"<h2>Your Password is Successfully Changed!</h2>"

        except Exception as e:
            return f"Error saving data: {e}", 500


if __name__ == '__main__':
    app.run(debug=True)