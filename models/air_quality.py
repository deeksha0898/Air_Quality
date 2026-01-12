from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, DateTime, UniqueConstraint

Base = declarative_base()

class AirQualityRecord(Base):
    __tablename__ = "air_quality_records"

    id = Column(Integer, primary_key=True)
    location = Column(String, nullable=False)
    country = Column(String, nullable=False)
    parameter = Column(String, nullable=False)
    value = Column(Float, nullable=False)
    unit = Column(String, nullable=False)
    date_utc = Column(DateTime, nullable=False)

    __table_args__ = (
        UniqueConstraint("location", "parameter", "date_utc", name="uq_location_param_date"),
    )
