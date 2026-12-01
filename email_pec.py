DOMINI_PEC = [
    "pec.it",
    "arubapec.it",
    "legalmail.it",
    "postecert.it",
    "pec.istruzione.it",
]

def e_pec(email: str) -> bool:
    dominio = email.split("@")[-1].lower()

    for dominio_pec in DOMINI_PEC:
        if dominio == dominio_pec:
            return True
        
    return False

if __name__ == "__main__":
    print(e_pec("mario.rossi@pec.it"))              
    print(e_pec("scuola@pec.istruzione.it"))       
    print(e_pec("Mario@LEGALMAIL.IT"))              
    print(e_pec("mario.rossi@gmail.com"))           
    print(e_pec("truffatore@evilpec.it"))           
    print(e_pec("truffatore@pec.it.attacker.com"))  