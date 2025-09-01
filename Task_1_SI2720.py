#!python

# A first note if you are not used to Python programs:
# What you see immediately below is a definition of the function compute_distribution
# which is called from further down.
# So scroll down until you see the note that --- the program starts here ---.
# And follow from there.

#import handy python modules
import numpy as np
import pylab as plt

# This is a function which takes a list of energies, one for each state
# in a system, and samples it for the required number of observations.
def compute_distribution(stateEnergies, k=8.6e-5, T=310, random_sampling=False, numberOfObservations=50):

    print("Computing the distribution of states predicted by Bottzmann equation ... ")
    # The temperature and boltzmann constant in [eV/K] & [K];
    # these paramaters affect the "Sampled states" in the plot
    print("boltzmann constant is "+str(k)+"[eV/K]")
    print("temperature is "+str(T)+"[K]")

    # Count how many state-energies were provided, that is how many states to use
    Nstates = len(stateEnergies)
    print("number of states is "+str(Nstates))

    # Create an array to hold the probability interval (ceiling) for each state
    Probs = np.zeros(Nstates)

    # Begin by setting the Partition Function to zero
    PartitionFunction = 0.0

    # Go through all state energies in the input
    for i in np.arange(Nstates):
        # calculate the boltzmann factor
        Probs[i]            =                     np.exp(-stateEnergies[i]/(k*T))
        # And keep adding all boltzmann factors to the Partion Function
        PartitionFunction   = PartitionFunction + np.exp(-stateEnergies[i]/(k*T))

    # When all Boltzmann factors have been calulated and the Partition Function is
    # complete, we finish the probabilities by dividing by the Partition Function,
    # as Boltzmann statistics instructs us to ("Z" in Eq. 1 in the lab instruction)
    Probs = Probs /  PartitionFunction

    plt.bar(np.arange(Nstates)+0.5, Probs, width=0.4, fc='red', alpha=0.5, label='predicted by Boltzmann')

    if random_sampling==True:
        print("Performing random sampling ...")
        # Now we see each probability as a part of the line between 0 and 1. If the
        # probability of the first state "A" is e.g. 0.23, then all numbers between
        # 0.00 and 0.23 belong to state A. If the next state "B" has probability 0.31,
        # then all numbers between 0.23 and 0.54 (0.23+0.31) belong to state B, and
        # so on. An easy way to find these thresholds is to use a cumulative sum, where
        # each element in the array is the sum of all previous elements.
        ProbThresholds=np.cumsum(Probs)
        # This information is printed by the statements below

        print("The probabilites of the states are")
        print(Probs)
        print("And the thresholds of the states we will use are")
        print(ProbThresholds)

        # Now we will generate random numbers 
        # as many as determined by number of observations parameter
        # and assign each to a state.

        # Make an array to fill with state assignments
        states = np.zeros(numberOfObservations)
        states = states.astype(int)

        # Make as many observations as required
        for i in np.arange(numberOfObservations):
            # Make a random number this observation
            current = np.random.rand()

            # Test if the current number is above the threshold for a state.
            # as long as it IS, keep testing the next state.
            while current>ProbThresholds[states[i]]:
                    states[i]+=1

        # We now have a number of state assignments, as many as required. Let's create a plot
        # of them in histogram, so that the first state is "1", then "2", and so on.
        bins=np.arange(Nstates+1)+0.5
        y,dummy = plt.histogram(states+1, bins=bins, normed=True)
        
        plt.bar(np.arange(len(energies))+0.9, y, width=0.4, fc='blue',alpha=0.5, label='sampled states')
    print("Done - showing resulting plot. Close the plot to end program.")
    plt.legend()
    plt.show()


#  --------------- THE PROGAM STARTS HERE, AND USES THE ABOVE FUNCTION -----------------

# Create a number of energy-states, in this case three of them
# For example, energies=[-0.30, -0.35, -0.25]
# But could be any favorable or unfavorable energy

energies=[-0.30, -0.35, -0.25]

#   FIRST, LET'S PLOT THE PREDICTED BOLTZMANN DISTRIBUTION
# Change temperature T (in kelvin) if needed
compute_distribution(energies,T=310,random_sampling=False)

#   THEN, LET'S SAMPLE STATES AND SEE IF WE CAN MATCH THE EXPECTED BOLTZMANN DISTRIBUTION
# Set the number of observations of the system
Nsteps = 50

# Randomize numbers to see if it mathces the predicted distribution.
#compute_distribution(energies,T=310,random_sampling=True,numberOfObservations=Nsteps)

