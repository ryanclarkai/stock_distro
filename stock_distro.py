import pandas as pd 
import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm 

#generates a personal input for a stock to simulate

your_input = input("enter the stock you want to simulate").upper()
stock = yf.download(your_input, start = "2025-09-01", end = "2026-01-21")

#establishes the daily return data for the inputed stock

prices = stock["Close"]
daily_returns = prices.pct_change().dropna() * 100


#takes the data and makes the standard deviation and mean of the data
mean = daily_returns.mean().item()
std =  daily_returns.std().item()

print (std)

#take the standard deviation and make the monte carlo simulation

days = 252
outcomes =1000

data = []
simulated_returns = np.random.normal(
    mean, 
    std, 
    (days, outcomes)
)
simulated_returns1 = simulated_returns[-1]
data.append(simulated_returns1)


# determine how many consecutive days are over 1 percent and under 1 percent 

threshold = 1
threshold_negative = -1

over_one = daily_returns > threshold
under_one = daily_returns< threshold_negative

positive_days = over_one & over_one.shift(1)
negative_days = under_one & under_one.shift(1)

num_positive = positive_days.sum()
num_negative = negative_days.sum()

print ("consecutive positive days", num_positive)
print ("consecutive negative days", num_negative)

#takes the new simulated return values and adds them to the matplotlib charting system

plt.hist(simulated_returns1, bins=50, density=True)

plt.xlabel("stock price simulated move per day")
plt.title ("probability distributions for stock prices")
plt.ylabel("frequency of the data falling here") 

#establishing the mean line on the graph
plt.axvline(mean, linestyle="solid", label="mean")

#establishing the 68 percent probability line on the graph
plt.axvline((mean + std), linestyle="dotted", label="+1 dev (68% prob)")
plt.axvline((mean - std), linestyle="dotted")

#establishing the 95 percent probability on the graph
plt.axvline((mean + 2*std), linestyle = "solid", label="+2 dev (95% prob)")
plt.axvline((mean - 2*std), linestyle = "solid")

#establishing the 99 percent probability line on the graph
plt.axvline((mean + 3*std), linestyle = "dashed", label="+2 dev (99% prob)")
plt.axvline((mean - 3*std), linestyle = "dashed")

#establishing the normal pdf curve for the graph
x = np.linspace(simulated_returns1.min(), simulated_returns1.max(), 500)
pdf = norm.pdf(x,mean,std)
plt.plot(x,pdf, linewidth=2, label ="Normal pdf")

min_x = int(simulated_returns1.min())
max_x = int(simulated_returns1.max())

#Set up the x tick values 

plt.xticks(np.arange(min_x, max_x + 1, 1))

#make a legend so that you can see the data properly
plt.legend()
plt.show()