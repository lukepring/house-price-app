from pydantic import BaseModel, Field


class HouseFeatures(BaseModel):
    med_inc: float = Field(..., gt=0, description="Median income in tens of thousands of dollars")
    house_age: float = Field(..., gt=0, description="Median house age in years")
    ave_rooms: float = Field(..., gt=0, description="Average number of rooms")
    ave_bedrms: float = Field(..., gt=0, description="Average number of bedrooms")
    population: float = Field(..., gt=0, description="Block group population")
    ave_occup: float = Field(..., gt=0, description="Average number of household members")
    latitude: float = Field(..., ge=32, le=42, description="Latitude")
    longitude: float = Field(..., ge=-125, le=-114, description="Longitude")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "med_inc": 6.5,
                    "house_age": 30,
                    "ave_rooms": 5.5,
                    "ave_bedrms": 1.1,
                    "population": 1200,
                    "ave_occup": 2.5,
                    "latitude": 37.87,
                    "longitude": -122.27,
                }
            ]
        }
    }
