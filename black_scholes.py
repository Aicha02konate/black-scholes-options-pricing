import numpy as np
from scipy.stats import norm
#Black-Scholes formula for call and put options
def black_scholes(stock, strike,time,risk_free,sigma, option_type):
    d1=(np.log(stock/strike)+(risk_free+(sigma**2)/2)*time)/(sigma)*(np.sqrt(time))
    d2= d1-(sigma*(np.sqrt(time)))
    if option_type== "call":
        price= stock*norm.cdf(d1)-strike*np.exp(-risk_free*time)*norm.cdf(d2)
    elif option_type=="put":
        price= strike*norm.cdf(d2)*np.exp(-risk_free*time)-(stock*norm.cdf(d1))

    return price
price=black_scholes(100,100,1,0.05,0.2,"call")

# Monte Carlos simulation
simulations=10000
np.random.seed(42)
random_returns=np.random.normal((0.05-0.5*(0.2)**2)*1,0.2*np.sqrt(1),simulations)
future_prices=100*np.exp(random_returns)

payoff= np.maximum(future_prices-100,0)

mc_price=np.exp(-0.05*1)*np.mean(payoff)
print(f"Monte Carlo price: {mc_price:.2f}")
print(f"Black-Scholes price: {price:.2f}")
print(f" Difference: :{abs(mc_price-price):.2f}")
#Graphical representation
import matplotlib.pyplot as plt
plt.figure(figsize=(10,6))
plt.hist(future_prices,bins=50, color='steelblue', alpha=0.7)
plt.axvline(x=100, color='red',linewidth=2, label='Strike price $100')
plt.axvline(x=np.mean(future_prices), color='green', linewidth=2, label=f'Mean ${np.mean(future_prices):.0f}')
plt.title('Monte carlo - Distribution of Future Stock Prices')
plt.xlabel('sTOCK pRICE')
plt.ylabel('Frequency')
plt.legend()
plt.tight_layout()
plt.savefig('black_scholes_chart.png')
print('Chart saved!')
