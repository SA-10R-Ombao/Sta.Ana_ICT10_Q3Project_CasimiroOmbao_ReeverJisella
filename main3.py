from pyscript import display
import js

def show_names(event):

    gender = js.document.getElementById("gender").value
    output = js.document.getElementById("output")
    output.innerHTML = ""

    male = ["Kirk Alyn","George Reeves","Christopher Reeve","Dean Cain", "Tom Welling", "Brandon Routh", "Henry Cavill", "Tyler Hoechlin", "David Corenswet"]
    female = ["Helen Slater","Laura Vandervoort","Adrianne Palicki","Melissa Benoist","Sasha Calle","Milly Alcock"]

    if gender == "male":
        for name in male:
            display(name, target="output")
        display("Welcome Superman!", target="output")
        output.innerHTML += "<br><a href='index2.html' class='btn btn-danger mt-2'>Proceed</a>"


    elif gender == "female":
        for name in female:
            display(name, target="output")
        display("Welcome Supergirl!", target="output")
        output.innerHTML += "<br><a href='index2.html' class='btn btn-danger mt-2'>Proceed</a>"


js.show_names = show_names