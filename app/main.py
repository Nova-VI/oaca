from fastapi import FastAPI

app = FastAPI(
    title="OACA Internal API",
    description="Proof of Concept API for OACA Flight & Staff Management",
    version="1.0.0"
)


# Health Check
@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "OACA Internal API",
        "version": "1.0.0"
    }


# Flights Data
@app.get("/api/flights")
def get_flights():
    return [
        {
            "flight_id": "TU716",
            "airline": "Tunisair",
            "origin": "TUN",
            "destination": "CDG",
            "status": "On Time",
            "departure_time": "14:30"
        },
        {
            "flight_id": "BJ512",
            "airline": "Nouvelair",
            "origin": "MIR",
            "destination": "NCE",
            "status": "Delayed",
            "departure_time": "15:45"
        },
        {
            "flight_id": "UG042",
            "airline": "Tunisair Express",
            "origin": "TUN",
            "destination": "DJE",
            "status": "Boarding",
            "departure_time": "13:10"
        }
    ]


# Staff Data (Simulating AD Users)
@app.get("/api/staff")
def get_staff():
    return [
        {
            "staff_id": "OACA-001",
            "name": "Ahmed Ben Ali",
            "department": "Air Traffic Control",
            "role": "Controller",
            "email": "a.benali@oaca.nat.tn"
        },
        {
            "staff_id": "OACA-002",
            "name": "Sarra Mansour",
            "department": "IT Operations",
            "role": "DevOps Engineer",
            "email": "s.mansour@oaca.nat.tn"
        },
        {
            "staff_id": "OACA-003",
            "name": "Mohamed Trabelsi",
            "department": "Airport Security",
            "role": "Supervisor",
            "email": "m.trabelsi@oaca.nat.tn"
        }
    ]
