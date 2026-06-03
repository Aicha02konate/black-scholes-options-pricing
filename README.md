# Black-Scholes Options Pricing Model

## Overview
This project implements two mathematical aproaches to price a European call option and compare their results

## Methods
- **Black-Scholes** - exact analytical formula using probability theory
- **Monte Carlo** - simulation of 10,000 random stock price scenarios

## Parameters Used
- Stock price (S): $100
- strike price (k): $100
- Time to expiration (T): 1 year
- Risk-free rate (r): 5%
- volatility (sigma); 20%

## Results

Monte Carlo price: $10.45
Black-Scholes price: $10.45
Difference: $0.00

## Key Finding
Both methods converge to the same option price, validating the accuracy of Monte Carlo simulation against the analytical Black-Scholes formula.

## How to run
pip install numpy scipy matplotlib 
python3 black_scholes.py

## Results 
![Black_Scholes chart](black_scholes_chart.png)