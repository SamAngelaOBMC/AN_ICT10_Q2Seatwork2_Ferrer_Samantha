from pyscript import document, display


def Operate (event=None):
   
    Firstname = document.getElementById("Firstname")
    Lastname = document.getElementById("Lastname")
    Sci = document.getElementById("Sci")
    Eng = document.getElementById("Eng")
    Fil = document.getElementById("Fil")
    Math = document.getElementById("Math")
    ICT = document.getElementById("ICT")
    PE = document.getElementById("PE")
   
    SUnits = [1, 2, 3, 4, 5]
   
    GWATOTAL = (float(Sci.value) * SUnits[4] +
           float(Eng.value) * SUnits[4] +
           float(ICT.value) * SUnits[1] +
           float(Math.value) * SUnits[4] +
           float(Fil.value) * SUnits[3] +
           float(PE.value) * SUnits[1]
           ) / (
           SUnits[1] + SUnits[1] + SUnits[3]
           + SUnits[4] + SUnits[4] + SUnits[4]
)


    display(f"{Lastname.value} {Firstname.value}", target="OutputName")
    display(f"{Sci.value}", target="OutputSci")
    display(f"{Eng.value}", target="OutputEng")
    display(f"{ICT.value}", target="OutputICT")
    display(f"{Math.value}", target="OutputMath")
    display(f"{Fil.value}", target="OutputFil")
    display(f"{PE.value}", target="OutputPE")
    display(f"{GWATOTAL:.2f}", target="OutputGWA")
   


