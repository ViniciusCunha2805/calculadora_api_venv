from fastapi import FastAPI
from model.service.calculadora import Calculadora

app = FastAPI()

@app.get("/")
async def root():
    return{"message": "Hello world"}

calc = Calculadora()

@app.get("/somar/{valor_1}/{valor_2}")
async def root(valor_1:int, valor_2:int):
    resultado = calc.somar(valor_1,valor_2)
    return{"resultado": valor_1 + valor_2}

@app.get("/dividir/{valor_1}/{valor_2}")
async def root(valor_1:int, valor_2:int):
    resultado = calc.dividir(valor_1, valor_2)
    return{"resultado": valor_1 / valor_2}

@app.get("/multiplicar/{valor_1}/{valor_2}")
async def root(valor_1:int, valor_2:int):
    resultado = calc.multiplicar(valor_1, valor_2)
    return{"resultado": valor_1 * valor_2}

@app.get("/subtrair/{valor_1}/{valor_2}")
async def root(valor_1:int, valor_2:int):
    resultado = calc.subtrair(valor_1, valor_2)
    return{"resultado": valor_1 - valor_2}

# @app.post("/piroca")
# async def root():
#     return{"message":"Chegou aqui"}