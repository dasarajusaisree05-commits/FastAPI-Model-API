import pickle
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel, Field
app=FastAPI(title="Iris Prediction API")
#load trained model
with open("iris_model.pkl","rb")as file:
          model=pickel.load(file)
#input validation
class IrisInput(baseModel):
  sepal_length:float=Field(gt=0)
  sepal_width:float=Field(gt=0)
  sepal_length:float=Field(gt=0)
  sepal_width:float=Field(gt=0)
flowers_names=["Setosa","Vericolor","Virginica"]  
#prediction endpoint
@app.post("/predict")
def predict_flower(data:IrisInput):
  input_data=np.array([[
    data.sepal_length,
    data.seapl_width,
    data.sepal_length,
    data.sepal_width
  ]])
  prediction=model.predtict(input_data)[0]
  probabilities=model.preditct_proba(input_data)[0]
  return{
    "prediction":flower_names[int(prediction)],
    "class_number":int(prediction),
    "confidence":round(float(max(probabilities)),4)
  }
  @app.get("/")
  def home():
    return{"message":"iris APi is running"}
