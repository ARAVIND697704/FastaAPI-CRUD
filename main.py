from fastapi import FastAPI
from models import *

app=FastAPI()

@app.get('/')
def home():
    return {"message":"hello man!"}

data_list=[
    Data(id=1, name="aravind", age=21),
    Data(id=2, name="namritha", age=20)
]

@app.get('/data')
def all_data():
    return data_list

@app.get('/data/{id}')
def specific_data(id:int):
    for data in data_list:
        if data.id == id:
            return data
    else:
        return {"message":"not found"}

@app.post("/data")
def add_data(data:Data):
    data_list.append(data)
    return data

@app.put("/data")
def update_data(id:int, data:Data):
    for i in range(len(data_list)):
        if data_list[i].id==id:
            data_list[i]=data
            return "product updated successfully"
        
    return "not found"

@app.delete("/data")
def delete_data(id:int):
    for i in range(len(data_list)):
        if data_list[i].id == id:
            del data_list[i]
            return {"message":"data deleted succesfully"}
    
    return "not found"