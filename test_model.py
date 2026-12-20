from model.model import Model

model = Model()
model._leggi_geni()
model.createGraph()
print(model.ricerca_cammino(model._dizionario_geni["G234065"],0.75 ))
