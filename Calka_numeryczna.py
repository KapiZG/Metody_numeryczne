import random
def monte_carlo_integral(func, a, b, num_samples=1e7):
    total_sum = 0.0
    
    for _ in range(int(num_samples)):
        x_random = random.uniform(a, b)
        total_sum += func(x_random)  

    average_value = total_sum / num_samples 
    integral_result = (b - a) * average_value
    
    return integral_result