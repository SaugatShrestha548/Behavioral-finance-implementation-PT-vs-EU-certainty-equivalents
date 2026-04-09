# Prospect Theory vs Expected Utility — Certainty Equivalent Analysis

This is the implementation of Prospect Theory(Kahneman & Tversky 1992) and Expected Utility using python. I have plotted the value function and utility function as well. And calculated Value of Prospect, Expected Utility and Expected Value of a simple problem : "Compute the certainty equivalent for a 50/50 gamble of (+$100, -$80)".The Results are shared below.

## Key Results 
Gamble       : 50/50 chance of +$100 or -$80  
EV           : +$10.00  
CE (EU)      : +$6.9137 → rational person still takes the gamble  
CE (PT)      : -$-17.734 → loss averse person pays to avoid it  
Risk aversion cost: $3 to avoid risk   
Loss aversion cost : $28.2569 purely from λ = 2.25  

## How To Run 
you can run this by:
pip install numpy matplotlib scipy  
python PT_vs_EU.py

## References 
Behavioral Finance: Psychology, Decision-Making, and Markets-Lucy Ackert and Richard Deaves  
On the Mathematical Representation of Prospect Theory Value Functions-Yuexia Li and Yung Kuan Foo
