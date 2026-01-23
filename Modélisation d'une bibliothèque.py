#projet 
from abc import ABC, abstractmethod

class Livre:
    def __init__(self, titre, auteur, ISBN):
        self.titre = titre
        self.auteur = auteur
        self.__ISBN = ISBN, 
     

    @property
    def ISBN(self):
        return self.__ISBN
    
    def Décrire(self):
        print(f"Auteur du livre: {self.auteur}, le titre est: {self.titre}, l'ISBN: {self.ISBN}")


class Carte:
    def __init__(self, code, dateExpiration):
        self.code = code
        self.dateExpiration = dateExpiration


class Abonnement:
    def __init__(self, début, fin, codeCarte, dEcarte):
        self.début = début
        self.fin = fin
        self.carte = Carte(codeCarte, dEcarte)
        


class Employé(ABC):
    def __init__(self,nom):
        self.nom = nom

    def Décrire(self):
        pass

class Bibliothécaire(Employé):
    def __init__(self,nom, spécialité):
        super().__init__(nom)
        self.spécialité = spécialité

    def Décrire(self):
        print(f"nom de l'employé:{self.nom}, sa spécialité: {self.spécialité}")

class AgentEntretien(Employé):
    def __init__(self, nom, zone):
        super().__init__(nom)
        self.zone = zone
    
    def Décrire(self):
        print(f"nom de l'employé:{self.nom}, sa zone: {self.zone}")



class Membre:
    def __init__(self, nom, numéro, abonnement= None):
        self.nom = nom
        self.numéro = numéro
        self.abonnement = abonnement

    def Décrire(self):
        print(f"le membre se nomme: {self.nom}, son numéro correspondant est le: {self.numéro}, avec un abonnement de type: {self.abonnement}")

class Bibliothèque:
    def __init__(self, nom, adresse,  livre: Livre, membre: Membre, bibliothécaire, agentEntretien):
        self.nom = nom
        self.adresse = adresse
        self.livres = [livre]
        self.membres = [membre]
        self.employes= [bibliothécaire, agentEntretien]

    def ajouterlivres(self,livre: Livre):
        self.livres.append(livre)

    def supprimerlivres(self,livre:Livre):
        if livre not in self.livres:
            raise ValueError ("le livre n'existe pas")
        else:
            self.livres.remove(livre)

    def ajoutermembres(self, membre: Membre):
        if membre  in self.membres:
            raise ValueError ("Le membre existe déjà !")
        self.membres.append(membre)

    def supprimermembres(self, membre: Membre):
        if membre not in self.membres:
            raise ValueError ("Personne non trouvée")
        else:
            self.membres.remove(membre)
    
    def ajouteremployés(self,employe: Employé):
        if employe in self.employes:
            raise ValueError ("Existe déjà !")
        self.employes.append(employe)
    
    def supprimeremployes(self,employe: Employé):
        if employe not in self.employes:
            raise ValueError("Non existant")
        else:
            self.employes.remove(employe)
    

livre1 = Livre(" *Sous la cendre le feu* ", "Evelyne Mpondi", "0469874")
membre1 = Membre("pichou",5,"durée indéterminée")
bibliothécaire1 = Bibliothécaire ("Michèle", "Romans")
agent1= AgentEntretien("ange", "Sud")
bibliothèque1 = Bibliothèque("Ami","rue lagrange 8 6001 courcelles", livre1, membre1, bibliothécaire1, agent1)

livre1.Décrire()
membre1.Décrire()
print(bibliothèque1.nom, bibliothèque1.livres[0].titre, bibliothèque1.adresse)


    
