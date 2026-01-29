from pyscript import document

def compute_average(event):
    # Get the input values and convert to float
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)

    # Compute average
    average = (score1 + score2) / 2

    # Determine pass/fail
    if average >= 75:
        result = "Yes"
    else:
        result = "No"
    if average > 100 or average < 0:
        result = "Invalid Score"

    # Suggestion for the following grades
    if average == 75:
        actions = "You can do it! Adjusting takes a lot of time, so study a little bit more patiently."
    elif average <= 90:
        actions = "You're progressing! Practice makes perfect!"
    else:
        actions = "You got it! Your grades are high! Time to celebrate! 🎉"

    # Display results
    document.getElementById("average").innerText = str(round(average, 2))
    document.getElementById("result").innerText = result

    # Display possible actions using actions
    document.getElementById("actions").innerText = actions
