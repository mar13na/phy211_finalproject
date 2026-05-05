
# PHY 211 Final Project: Exoplanet Transit Modeling and Parameter Estimation

## Summary
This project simulates exoplanet transit light curves and uses a model to estimate a planet’s properties from noisy data. 
A transit occurs when a planet passes in front of a star and causes a decrease in its brightness from our perspective on Earth. This code models the dips in brightness visible on a light curve and fits a model to estimate exoplanet parameters of transit depth, orbital period, t0 (center of dip), and transit duration.


## Contents

- Creates a simulated light curve with repeating dips  
- Adds random noise to imitate real data
- Uses curve fitting to estimate exoplanet parameters  
- Compares the true values to the fitted values  
- Runs multiple simulations to explore the effects of different parameter values  
- Generates a corner plot to show uncertainty and compare parameter evolution


## Use Instructions

Install:

```bash
pip install -r requirements.txt

