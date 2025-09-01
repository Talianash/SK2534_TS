#!python

############ IMPORTS ############

import numpy as np
import argparse
import matplotlib.pyplot as plt


############ CALCS ############

traj = np.loadtxt("traj.dat", dtype=int)
mstates = np.loadtxt("enth.dat")
T = 300.
N = len(mstates)

#Count microstate occupation
bins = np.bincount(traj)
simulation_dist = np.zeros(4)
prediction_dist = np.zeros(4)

#Correction factor
C = 0

simulation_dist[0] = sum(bins[0:3])
simulation_dist[1] = bins[3]
prediction_dist[0] = np.exp(-(-1.)/T+C)
prediction_dist[1] = np.exp(-(-200.)/T)

#Normalize the distributions
simulation_dist = simulation_dist / float(sum(simulation_dist))
prediction_dist = prediction_dist / float(sum(prediction_dist))

############ PLOT ############


#Append zeros at missing elements
simulation_dist = np.concatenate((simulation_dist,np.zeros(N-len(simulation_dist))))

#Setup plot data
ind = np.arange(N) # the x locations for the groups
width = 0.35 # the width of the bars

plt.bar(ind, prediction_dist, width, color='b',alpha=0.5, label='Predicted')
plt.bar(ind+width, simulation_dist, width, color='g',alpha=0.5, label='Simulation')

#Add legend
plt.legend(loc=0)

#Remove ticks
plt.tick_params(
    axis='x',          # changes apply to the x-axis
    which='both',      # both major and minor ticks are affected
    bottom='off',      # ticks along the bottom edge are off
    top='off',         # ticks along the top edge are off
    labelbottom='off')

print("Done - showing resulting plot. Close the plot to end program.")
plt.show()

