"""This is a very basic starting code for quant and behavioural finance 
Here in this code we are going to have value function and its curve and 
Computing the certainty equivalent for a 50/50 gamble of (+$100, -$80) under EU theory vs Prospect Theory."""
# ── PARAMETERS — tweak these ─────────────────
g  = 0.88   # diminishing sensitivity (gains)
l = 0.88   # diminishing sensitivity (losses)
c = 2.25   # loss aversion coefficient
R      = 1.0    # EU risk aversion (1 = log utility)
gain  = +100   # gamble outcome 1
loss   = -80    # gamble outcome 2
pr  = 0.5    # probability of gain
#Defining the VAlue function
def value(x,g=0.88,c=2.25,l=0.88):
    """This is the value function of prospect theory 
    x : the value of gain or loss
    g : diminishing sensitivity of gain
    l : diminishing sensitivity of loss
    c : loss aversion coefficient"""
    if x >= 0:
        return x**g
    else:
        return -c*((-x)**l)
def weight_func(pr, z, y=0.61, x=0.69 ):
    """THis is the Decison weight function , in prospect theory we dont use linear probability rather this function
       here,
        pr: probability of prospect
        z: gain or loss
        y and x are parameters which captures the human psychology on the probability and reality distortion """
    if z >= 0:
        return pr**y/(pr**y + (1-pr)**(1/y))
    if z < 0:
        return pr**x/(pr**x + (1-pr)**(1/x))

#now ploting the value function 
import matplotlib.pyplot as plt
import numpy as np 
#here we are preparing the x , y values for plot
x_val = np.linspace(-400,400,2000)
y_val = np.array([value(x) for x in x_val ])
#here we are creating two plots using subplot and making bacground drak grey
fig , axes = plt.subplots(1,2 , figsize = (18,18))
fig.patch.set_facecolor("#0f0f0f")

#choosing a axes for value function plot 
ax1 = axes[0]
ax1.patch.set_facecolor("#0f0f0f")
gain_mask = x_val >= 0 
loss_mask = x_val < 0 
ax1.plot(x_val[gain_mask],y_val[gain_mask], color = "#2ee59d", linewidth= 2, label = "Gain(concave)")
ax1.plot(x_val[loss_mask],y_val[loss_mask], color = "#f3052d", linewidth= 2, label = "Loss(convex, steeper)")

ax1.axhline(0, color = "#f59e0b", linewidth = 0.8)
ax1.axvline(0, color = "#f59e0b", linewidth = 0.8)
ax1.tick_params(colors = "white")

ax1.set_xlabel('Outcome x ($)',color = "#c084fc", fontsize = 11)
ax1.set_ylabel('Psychological value v(x)',color = "#c084fc", fontsize = 11)
ax1.set_title("Propsect Theory---value function", color = "White", fontsize = 16,)
ax1.legend(facecolor = "#1a1a1a", edgecolor="White", labelcolor = "orange", fontsize = 10)
for spine in ax1.spines.values():
    spine.set_edgecolor('#cbd5e1')
ax1.annotate("Loss Aversion: \n Steeper slope", xy = (-50,value(-50)), xytext = (-360,-160), fontsize = 9, color="#ff6b6b",
             arrowprops = dict(arrowstyle = "->", lw = 2, color = "#2500c8"))
ax1.annotate("Diminishing sensitivity: \n concave(gains)", xy = (100,value(100)), xytext = (180,50), fontsize = 9, color="#a2e604",
             arrowprops = dict(arrowstyle = "->", lw = 2, color = "#f3052d"))

def utility(x, W = 1000):
    """Expected utility: Defined over log utility of final wealth i.e W + x
       W is current wealth and x is gain or loss"""
    return np.log(W+x)

ax2 = axes[1]
ax2.set_facecolor("#0b0f1a")
W = 1000
u_vals =np.array( [utility(x,W) for x in x_val ] )
ax2.plot(x_val, u_vals, color = "#03f1d2", linewidth = 1.8)
ax2.axhline(0, color = "#f59e0b", linewidth = 0.8)
ax2.axvline(0, color = "#f59e0b", linewidth = 0.8)
ax2.tick_params(colors = "white")

ax2.set_xlabel('Outcome, x($)',color = "#c084fc", fontsize = 11)
ax2.set_ylabel('Utility function , u(W+x)',color = "#c084fc", fontsize = 11)
ax2.set_title("Expected Utility", color = "White", fontsize = 16,)


ax2.annotate("Expected Utility: \n globally concave \nthus always risk averse", xy = (50, utility(50,1000)), xytext = (10, 4), fontsize = 9, color = "#7f08f7",
             arrowprops = dict( arrowstyle = "->", lw = 1.2, color = "#f3052d" ))

plt.show()
#Now here we are solving a problem of gamble... Compute the certainty equivalent for a 50/50 gamble of (+$100, -$80) under EU theory vs Prospect Theory
pr = 0.5
gain = 100
loss = -80 

#Now calculating expected value 
EV = pr * gain + (1- pr)*loss
print("For 50% profit chance and 50% loss chance")
print("We have Expected Value as:", EV)

#now calculating the value of prospect 
VP = weight_func(pr,gain)*value(gain)+ weight_func(1-pr,loss)*value(loss)
print(f"The v(+100) = {value(gain):.4f}")
print(f"The v(-80) = {value(loss):.4f}")
print(f"The value of the prospect is : {VP:.4f}")

#Now certainty equivalent of this value of prospect
g=0.88
c=2.25
l=0.88 #from value function 

if VP >= 0 :
    CE_VP = VP**(1/g)
else:
    CE_VP = -((-VP/c)**(1/l))
print(f"The certainty equivalent of this value of the prospect is : {CE_VP:.4f}")



#now calculating Expected Utility
W = 1000
EU = pr*utility(gain, W)+ (1-pr)*utility(loss, W)
print(f"The Expected Utility is : {EU:.4f}")

#now certainty equivalent of EU 

CE_EU = np.exp(EU)-W
print(f"The certainty equivalent of this Expected utility is : {CE_EU:.4f}")
print("--"*40)
print(f"The Risk premium according to Exepct utility is :${EV-CE_EU}  ")
print(f"The Risk premium according to Pospect theory is :${EV-CE_VP}  ")
print(f"""From the result we get we can conclude that:
      *We will have ~${round(EV)} in our pocket if we are risk neutral
      *and we will at leats expect to have ~${round(CE_EU)} and willing to discard ~${round(EV-CE_EU)} to avoid risk
      *and we are will to pay ~${round(EV-CE_VP)} for avoiding the gamble or uncertainty of loss rather than gambling 
      """)

