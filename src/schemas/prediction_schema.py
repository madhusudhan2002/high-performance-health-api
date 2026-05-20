import importlib.util

spec = importlib.util.find_spec("pydantic")
if spec is not None:
    import importlib
    BaseModel = importlib.import_module("pydantic").BaseModel
else:
    class BaseModel:
        pass

class PredictionRequest(BaseModel):
    age: int
    cholesterol: float

class BatchRequest(BaseModel):
    items: list[PredictionRequest]