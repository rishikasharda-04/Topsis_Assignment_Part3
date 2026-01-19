A web-based implementation of the TOPSIS (Technique for Order of Preference by Similarity to Ideal Solution) algorithm. This service provides a graphical user interface (GUI) for users to upload datasets and receive ranked results directly via email.

Features:

* Web Interface: User-friendly form to input weights, impacts, and file data.
* Automated Email Delivery: Results are calculated on the server and sent as a CSV attachment to the user's provided email ID.

Input Validation:

* Ensures the number of weights matches the number of impacts.
* Validates that impacts are only +ve or -ve.
* Enforces comma-separated formatting for inputs.
* Verifies the correctness of the Email ID format.

&nbsp;How it Works

* Browse File: Upload a CSV file containing at least three columns (first column as identifier, subsequent columns as numeric criteria).
* Input Parameters: Enter weights (e.g., 1,1,1,1) and impacts (e.g., +,+,-,+).
* Submit: Upon submission, the server processes the TOPSIS algorithm, generating scores and ranks.
* Receive Result: The final processed CSV is emailed to the user.

http://127.0.0.1:5000/
