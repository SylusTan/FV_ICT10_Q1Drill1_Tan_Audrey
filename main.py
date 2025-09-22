from js import document
from pyscript import display

# Function to compute the average of two scores
def compute_average(event=None):
    # Get raw input values
    score1_val = document.getElementById("score1").value
    score2_val = document.getElementById("score2").value

    # Check if inputs are empty
    if not score1_val or not score2_val:
        document.getElementById("output").innerHTML = "<span style='color:red;'>⚠️ Please enter both scores before computing.</span>"
        return  # stop here if input is missing

    # Convert inputs to float
    score1 = float(score1_val)
    score2 = float(score2_val)

    # Calculate average
    average = (score1 + score2) / 2

    # Check if the student passed or failed
    if average >= 75:
        status = "<span class='pass'>✅ Passed</span>"
    else:
        status = "<span class='fail'>❌ Failed</span>"

    # Display result inside the "output" element
    document.getElementById("output").innerHTML = f"Average: <b>{average:.1f}</b><br>Result: {status}"
