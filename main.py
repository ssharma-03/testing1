from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Union
import math

app = FastAPI(
    title="Prime Number Checker API",
    description="A simple API to check if a number is prime",
    version="1.0.0"
)

class NumberRequest(BaseModel):
    number: int

class PrimeResponse(BaseModel):
    number: int
    is_prime: bool
    message: str

def is_prime(n: int) -> bool:
    """
    Check if a number is prime using optimized trial division method.
    
    Args:
        n (int): The number to check
        
    Returns:
        bool: True if the number is prime, False otherwise
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    
    return True

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Prime Number Checker API",
        "version": "1.0.0",
        "endpoints": {
            "check_prime": "/check-prime",
            "docs": "/docs",
            "redoc": "/redoc"
        }
    }

@app.post("/check-prime", response_model=PrimeResponse)
async def check_prime(request: NumberRequest):
    """
    Check if a given number is prime.
    
    Args:
        request (NumberRequest): Contains the number to check
        
    Returns:
        PrimeResponse: Contains the number, whether it's prime, and a message
    """
    number = request.number
    
    if number < 0:
        raise HTTPException(
            status_code=400, 
            detail="Negative numbers cannot be prime. Please provide a non-negative integer."
        )
    
    if number > 2**31 - 1:  # Reasonable limit for demonstration
        raise HTTPException(
            status_code=400,
            detail="Number too large. Please provide a number less than 2,147,483,647."
        )
    
    is_prime_result = is_prime(number)
    
    if is_prime_result:
        message = f"{number} is a prime number"
    else:
        message = f"{number} is not a prime number"
    
    return PrimeResponse(
        number=number,
        is_prime=is_prime_result,
        message=message
    )

@app.get("/check-prime/{number}")
async def check_prime_get(number: int):
    """
    Check if a given number is prime using GET method.
    
    Args:
        number (int): The number to check
        
    Returns:
        dict: Contains the number, whether it's prime, and a message
    """
    if number < 0:
        raise HTTPException(
            status_code=400, 
            detail="Negative numbers cannot be prime. Please provide a non-negative integer."
        )
    
    if number > 2**31 - 1:
        raise HTTPException(
            status_code=400,
            detail="Number too large. Please provide a number less than 2,147,483,647."
        )
    
    is_prime_result = is_prime(number)
    
    if is_prime_result:
        message = f"{number} is a prime number"
    else:
        message = f"{number} is not a prime number"
    
    return {
        "number": number,
        "is_prime": is_prime_result,
        "message": message
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
