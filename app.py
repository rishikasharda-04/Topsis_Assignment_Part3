import os
import pandas as pd
from flask import Flask, render_template, request, flash
from flask_mail import Mail, Message

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Email Configuration (Example using Gmail)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-app-password'
mail = Mail(app)

def calculate_topsis(input_file, weights, impacts):
    # Load data
    df = pd.read_csv(input_file)
    data = df.iloc[:, 1:].values
    
    # --- Simplified TOPSIS Logic ---
    # 1. Normalization
    import numpy as np
    norm_data = data / np.sqrt((data**2).sum(axis=0))
    
    # 2. Weighted Normalization
    weighted_data = norm_data * weights
    
    # 3. Best and Worst Ideal
    best = []
    worst = []
    for i in range(len(impacts)):
        if impacts[i] == '+':
            best.append(max(weighted_data[:, i]))
            worst.append(min(weighted_data[:, i]))
        else:
            best.append(min(weighted_data[:, i]))
            worst.append(max(weighted_data[:, i]))
            
    # 4. Euclidean Distance & Score
    s_best = np.sqrt(((weighted_data - best)**2).sum(axis=1))
    s_worst = np.sqrt(((weighted_data - worst)**2).sum(axis=1))
    score = s_worst / (s_best + s_worst)
    
    df['Topsis Score'] = score
    df['Rank'] = df['Topsis Score'].rank(ascending=False)
    
    output_path = "results.csv"
    df.to_csv(output_path, index=False)
    return output_path

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['file']
        weights = request.form['weights'].split(',')
        impacts = request.form['impacts'].split(',')
        email = request.form['email']

        # Validation
        if len(weights) != len(impacts):
            return "Error: Weights and Impacts count must match."
        
        try:
            weights = [float(w) for w in weights]
            file_path = "temp_input.csv"
            file.save(file_path)
            
            # Process TOPSIS
            result_file = calculate_topsis(file_path, weights, impacts)
            
            # Send Email
            msg = Message("Your TOPSIS Results", 
                          sender="your-email@gmail.com", 
                          recipients=[email])
            msg.body = "Please find the attached TOPSIS analysis result file."
            with app.open_resource(result_file) as fp:
                msg.attach("results.csv", "text/csv", fp.read())
            mail.send(msg)
            
            return "Success! Results have been emailed."
        except Exception as e:
            return f"An error occurred: {str(e)}"

    return render_template('index.html')



if __name__ == "__main__":
    print("Server is starting...") # Add this line to test
    app.run(debug=True)