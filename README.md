# Prime Number Checker API

A simple FastAPI application that checks whether a given number is prime or not.

## Features

- Check if a number is prime using optimized trial division algorithm
- Support for both POST and GET endpoints
- Input validation and error handling
- Interactive API documentation
- Pydantic models for request/response validation

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the server:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

2. The API will be available at `http://localhost:8000`

## API Endpoints

### 1. Root Endpoint
- **GET** `/`
- Returns API information and available endpoints

### 2. Check Prime (POST)
- **POST** `/check-prime`
- **Request Body:**
```json
{
    "number": 17
}
```
- **Response:**
```json
{
    "number": 17,
    "is_prime": true,
    "message": "17 is a prime number"
}
```

### 3. Check Prime (GET)
- **GET** `/check-prime/{number}`
- **Example:** `GET /check-prime/17`
- **Response:**
```json
{
    "number": 17,
    "is_prime": true,
    "message": "17 is a prime number"
}
```

## Interactive Documentation

Once the server is running, you can access:
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## Error Handling

The API includes proper error handling for:
- Negative numbers (not valid for prime checking)
- Numbers that are too large (limited to 32-bit integers for demonstration)
- Invalid input types

## Algorithm

The prime checking algorithm uses an optimized trial division method:
1. Handles edge cases (numbers < 2, even numbers)
2. Only checks odd divisors up to √n
3. Efficient for reasonably sized numbers

## Example Usage

### Using curl:

```bash
# POST request
curl -X POST "http://localhost:8000/check-prime" \
     -H "Content-Type: application/json" \
     -d '{"number": 17}'

# GET request
curl "http://localhost:8000/check-prime/17"
```

### Using Python requests:

```python
import requests

# POST request
response = requests.post(
    "http://localhost:8000/check-prime",
    json={"number": 17}
)
print(response.json())

# GET request
response = requests.get("http://localhost:8000/check-prime/17")
print(response.json())
```
