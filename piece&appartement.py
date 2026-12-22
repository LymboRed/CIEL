class Piece:
    # nom est une string et surface est un float
    def __init__(self, nom, surface):
        self.nom=nom
        self.surface=surface

    # Accesseurs : retournent les attributs d'un objet de cette class
    def getSurface(self):
        return self.surface
    
    def getNom(self):
        return self.nom

    # Mutateur : modifie les attributs, ici la surface d'une pièce déjà renseigné
    def setSurface(self, s): # s est un float
        self.surface=s

class Appartement:
    # nom est une string
    def __init__(self, nom):
        # L'objet est une liste de pièces (objets issus de la classe Piece)
        self.listeDePieces=[]
        self.nom=nom

    # pour ajouter une pièce classe Piece
    def ajouter(self, piece):
        self.listeDePieces.append(piece)

    # pour avoir le nombre de pieces de l'appartement
    def nbPieces(self):
        return len(self.listeDePieces)

    # retourne la surface totale de l'appartement (un float)
    def getSurfaceTotale(self):
        surfaceT = 0.0
        for k in range(len(self.listeDePieces)):
            surfaceT += self.listeDePieces[k].getSurface() 
        return surfaceT

    # retourne la liste des pieces avec les surfaces
    def getListePieces(self): # sous forme d'une liste de tuples
        liste = []
        for k in self.listeDePieces:
            liste.append((k.getNom(), k.getSurface()))
        return liste
            
