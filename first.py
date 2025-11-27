import numpy as np


#write a program to calculate the mean and standard deviation of a list of numbers using numpy.
def calculate_mean_std(numbers):
    mean = np.mean(numbers)
    std_dev = np.std(numbers)
    return mean, std_dev
calculate_mean_std([1, 2, 3, 4, 5])
print(calculate_mean_std([1, 2, 3, 4, 5]))
# Example usage
numbers = [10, 20, 30, 40, 50]
mean, std_dev = calculate_mean_std(numbers)
print(f"Mean: {mean}, Standard Deviation: {std_dev}")


