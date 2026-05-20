from src.database.models import Prediction

def save_prediction(db, data, result):
    obj = Prediction(
        age=data["age"],
        cholesterol=data["cholesterol"],
        result=result
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj