import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import corner

time = np.linspace(0, 30, 1000) # chose 30 days with 1000 observations to start
def model(time, depth, period, duration, t0):
    """
    This function creates a simulated exoplanet transit light curve.

    Parameters:
        time: an array of time values
        depth: how deep the dip is
        period: the spacing between dips
        duration: the width of the dip
        t0: the center of first dip

    Returns:
        flux: array of brightness values
    """
    flux = np.ones(len(time)) # start with constant brightness of 1 before any transits happened
    for n in range(10): # checks 10 possible transits
        center = t0+n*period # finds the center time of transits
        distance = time-center # how far from center of dip
        # np.exp() creates smooth Gaussian shape
        # distance**2 makes curve symmetric on both sides of center
        dip = depth*np.exp(-(distance**2)/(2*(duration/2)**2)) # curve centered at the transit, depth controls how deep lc is, duration controls width
        flux = flux-dip # subtracts dip from brightness

    return flux

# makes fake data, checks if model can get correct planet properties
def run_sim(period, t0, depth, duration, title):
    """
    This function creates fake data with added noise, fits the model, prints the actual
    and fitted parameters, and then plots the resulting data and light curve.

    Parameters:
        period: actual orbital period
        t0: actual center time of the first transit (bottom of dip)
        depth: actual transit depth
        duration: actual transit duration
        title: title for the subsequent plot specifying run number

    Returns:
        None
    """
    flux = model(time, depth, period, duration, t0)
    noise = np.random.normal(0, 0.01, len(time)) # adds random noise of 0.01 centered around 0
    obs_flux = flux+noise  # adds noise to data
 # uses the model to match obs_flux by changing parameters
    best_vals, covariance = curve_fit(model, time, obs_flux, p0=[0.05, 5, 0.5, 2], bounds=([0.001, 2, 0.1, 0], [0.2, 10, 1.5, 5])) 
    best_depth, best_period, best_duration, best_t0 = best_vals
 # uses parameters to generate best fit light curve
    lc_fit = model(time, best_depth, best_period, best_duration, best_t0) 


  # prints results
    print(title)
    print("Actual depth:", depth,",", "Fit depth:", best_depth)
    print("Actual period:", period,",", "Fit period:", best_period)
    print("Actual duration:", duration,",", "Fit duration:", best_duration)
    print("Actual t0:", t0,",", "Fit t0:", best_t0)
    print()

 # plots of data and light curves
    plt.scatter(time, obs_flux, s=8, label="Data")
    plt.plot(time, lc_fit, color="red", label="Fit")
    plt.xlabel("Time (days)")
    plt.ylabel("Flux")
    plt.title(title)
    plt.legend()
    plt.show()


run_sim(5, 2, 0.05, 0.5, "Run 1") # same as fake data
run_sim(5, 2, 0.01, 0.5, "Run 2")  # smaller planet
run_sim(5, 2, 0.08, 0.5, "Run 3")  # bigger planet
run_sim(3, 1, 0.05, 0.4, "Run 4")  # shorter period


# Corner plot
period = 5
t0 = 2
depth = 0.05
duration = 0.5
sim_results = [] # empty list to store fit results from each trial

for i in range(100): # runs 100 times
    flux = model(time, depth, period, duration, t0) # makes light curve using actual parameters
    obs_flux = flux+np.random.normal(0, 0.01, len(time))  # adds noise

    best_vals, covariance = curve_fit(model, time, obs_flux, p0=[depth, period, duration, t0],bounds=([0.001, 2, 0.1, 0], [0.2, 10, 1.5, 5]))
    sim_results.append(best_vals)  # saves best fit parameters from each trial
    
sim_results = np.array(sim_results) # must be in array form so corner can use it
labels = ["depth", "period", "duration", "t0"]
corner.corner(sim_results,labels=labels, show_titles=True, plot_datapoints=True, quantiles=[0.16, 0.5, 0.84], # middle value and spread
              range=[(0.045, 0.055),(4.9, 5.1),  # zooms in around real parameters
                     (0.45, 0.55),(1.9, 2.1)])
plt.show()
