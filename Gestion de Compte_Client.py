#Examen 1ère Sess
from  abc import ABC, abstractmethod

class Client:
    def __init__(self, nom: str, numeroClient: str, adresse: str):
        self.nom = nom
        self.numeroClient = numeroClient
        self.adresse = adresse

class Conseiller:
    def __init__(self, nom: str, codeConseiller: str):
        self.nom = nom
        self.codeConseiller = codeConseiller

    def traiterTransacation(self):
        pass
    

class Compte(ABC):
    def __init__(self, numeroCompte: str, solde: float, dateOuverture):
        self.numeroCompte  = numeroCompte
        self.solde = solde
        self.dateOuverture = dateOuverture

    def debiter(self):
        return True or False

    def crediter(self):
        pass

class CompteEpargne(Compte):
    def __init__(self, numeroCompte: str, solde: float, dateOuverture, tauxInteret: float, plafondRetrait: float):
        super().__init__(numeroCompte, solde, dateOuverture)
        self.tauxInteret = tauxInteret
        self.plafondRetrait = plafondRetrait

    def calculerInteret(self, Interet):
        Interet = self.solde + self.tauxInteret
        return Interet

    def debiter(self):
        return super().debiter()
    
    def crediter(self):
        return super().crediter()


class CompteCourant(Compte):
    def __init__(self, numeroCompte: str, solde: float, dateOuverture, decouverteAutorise: float, fraisTenue: float):
        super().__init__(numeroCompte, solde, dateOuverture)
        self.decouverteAutorise = decouverteAutorise
        self.fraisTenue = fraisTenue

    def verifierDecouvert(self):
        return True or False

    def debiter(self):
        return super().debiter()
    
    def crediter(self):
        return super().crediter()
    

class CompteJeune(Compte):
    def __init__(self, ageLimit: int, carteBloquee: bool, numeroCompte: str, solde: float, dateOuverture):
        super().__init__(numeroCompte, solde, dateOuverture)
        self.ageLimit = ageLimit
        self.carteBloquee = carteBloquee

    def autoriserOperation(self, age):
        if age < 18 :
            print(f"Besoin d'une autorisation parentale")
        else:
            print(f"Valider votre opération")

    def debiter(self):
        return super().debiter()
    
    def crediter(self):
        return super().crediter()
    
class Transaction:
    def __init__(self, numero : str, dateHeure, montant: float, client: Client, conseiller: Conseiller, CEtauxIn, CEplRe, CCDeAu, CCfrTenu, CJageLim, CJcaBl, numeroCompte, soldeCompte, dateouvertureCompte ):
        self.numero = numero
        self.dateHeure = dateHeure
        self.montant = montant
        self.client = client
        self.conseiller = conseiller
        self.comptes = [CompteEpargne(CEtauxIn, CEplRe), CompteCourant( CCDeAu, CCfrTenu), CompteJeune( CJageLim, CJcaBl), numeroCompte, soldeCompte, dateouvertureCompte]
    
    def valider(self):
        return True or False
    
    def ajouterCompteE(self, compteE: CompteEpargne):
        self.compte.append(compteE)

    def ajouterCompteC(self, compteC: CompteCourant):
         self.compte.append(compteC)

    def  ajouterCompteJ(self, compteJ: CompteJeune):
        self.compte.append(compteJ)

    

client = Client("Kamfouo", "165", "Rue Paul Pastur 15 6000 Courcelles")
compte = Compte("123456",4087.4, "05/01/1987")
compteepargne = CompteEpargne("123456", 1503.512, "05/05/1987", 0.1, 5000)
comptecourant = CompteCourant("789456",412.8, "05/01/1987", 2000.0, 0.15)
comptejeune = CompteJeune("45632", 40.54, "15/06/2006")
#transaction = Transaction("123", "05/06/2025 à 11h", 141.23, "Kamfouo", "NDAM", 0.1, 5000, 412.8, 0.15, 18, "True" )



compte.debiter()
compteepargne.calculerInteret(0.1)