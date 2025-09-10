import copy
import random

import numpy as np
import matplotlib.pyplot as plt

def problem_3():
    # evenly spaced points on [-1,1]
    x2 = np.linspace(-1., 1.)

    # generating points to populate y=x^3
    points = np.linspace(-10, 10, 50)

    # populating y = x^3
    y4 = points ** 3

    # deepcopy of y = x ^ 3
    y5 = copy.deepcopy(y4)

    # multiplying
    y4 = 3 * y4

    # Plot the 3 * y4 and y5 data
    plt.plot(x2, y4)
    plt.plot(x2, y5)

    # Create a legend
    plt.legend(['y4', 'y5'])

    # Show the plot
    plt.show()

def problem_4():
    # seeding random func
    random.seed(123)

    # create a 10x15 array of random ints
    C = random.randint(150, size=(10, 15))

    # print
    print(C)

    # load into binary file
    C.astype('int').tofile('problem4_array.bin')

    # Read the file into a new integer array B
    D = np.fromfile('problem4_array.bin', dtype='int')

    # reshape D int 10x15 array
    D = np.reshape(D, (10, 15))

    # Print array D
    print("\n -----D-----")
    print(D)


if __name__ == '__main__':
    problem_3()
    problem_4()


