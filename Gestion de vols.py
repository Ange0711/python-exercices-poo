#Entrainement 4
from abc import ABC, abstractmethod

class Client(ABC):
    def __init__(self, adresse, nom):
        self.adresse = adresse
        self.__nom = nom

    @property
    def nom(self):
        return self.__nom
    
    def décrire(self):
        pass


class PersonneMoral(Client):
    def __init__(self, adresse, nom, nomContact, numéroTVA):
        super().__init__(adresse, nom)
        self.nomContact = nomContact
        self.numéroTVA = numéroTVA

    def décrire(self):
        print("Monsieur/Madame, domicilié(e) à {self.adresse}, s'appelle: {self.nom}, contact téléphonique: {self.nomContact}, numéroTVA: {self.numéroTVA}")
    

class PersonnePhysique(Client):
     def __init__(self, adresse, nom):
         super().__init__(adresse, nom)
    
    
     def décrire(self):
         print("Monsieur/Madame:{self.adresse}, domicilié(e) à {self.__nom}")


class Aéroport:
    def __init__(self, nom, taxe):
        self.nom = nom
        self.taxe = taxe


class CompanieAérienne:
    def __init__(self,nom):
        self.nom = nom


class Avion:
    def __init__(self, modèle, companieAerienne: CompanieAérienne):
        self.modèle = modèle
        self.companieAérienne = companieAerienne


class Réservation:
    def __init__(self, date, client: Client):
        self.__date = date
        self.client = client

    @property
    def date(self):
        return self.__date
    

class Vol:
    def __init__(self, temps , km, départ:Aéroport, arrivée:Aéroport, avion : Avion, dateréser= None, clientréser = None):
        self.temps = temps
        self.km = km
        self.départ = départ
        self.arrivée = arrivée
        self.avion = avion
        self.réservations = Réservation [dateréser, clientréser]

    def AjouterRéservation(self,reservation):
        self.réservations.append(reservation)

    def AfficherDétails(self):
        print(f"le vol à destination de la centreAfrique fera : {self.temps} a une distance de: {self.km}, quitte à: {self.départ}, arrive à destination à: {self.arrivée}, à partir de: {self.avion}, reservé pour le: {self.réservations} ")                                                                                                                                         

personnemoral1 = PersonneMoral("rue Lagrange 8 6001 Marcinelle", "Nganang", "0465737659","0165")
personnephysique1 = PersonnePhysique("rue Cricks 52 1060 Bruxelles","NDAM")                                                                                                                                       

personnemoral1.décrire()
personnephysique1.décrire()
