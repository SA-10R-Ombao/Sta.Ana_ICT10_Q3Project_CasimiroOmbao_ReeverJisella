from pyscript import display, document
import js

def intrams_checker(event):
    output = document.getElementById('output')
    output.innerHTML = '' 
    
    reg_radio = document.querySelector('input[name="registration"]:checked')
    clear_radio = document.querySelector('input[name="clearance"]:checked')
    
    if reg_radio is None:
        display("Please select if you have registered online.", target="output")
        return
    if clear_radio is None:
        display("Please select your physical fitness clearance.", target="output")
        return
    
    registration = reg_radio.value
    clearance = clear_radio.value
    
    age_str = document.getElementById('age').value
    gender = document.getElementById('gender').value

    try:
        age = int(age_str)
    except ValueError:
        display("Please select a valid age.", target="output")
        return
    
    if registration != 'registered':
        display('Go register already, Superhero', target='output')
        return
    
    if clearance != 'cleared':
        display('Sorry, better luck next opening', target='output')
        return
    
    if age < 18:
        display('Applicants must be 18 or older.', target='output')
        return
    
    if gender == "female":
        output.innerHTML = (
            "Thank you so much for applying, Supergirl ;) "
            "<br><a href='index3.html' class='btn btn-danger mt-2'>Proceed</a>"
        )
    elif gender == "male":
        output.innerHTML = (
            "Thank you so much for applying, Superman ;) "
            "<br><a href='index3.html' class='btn btn-danger mt-2'>Proceed</a>"
        )
