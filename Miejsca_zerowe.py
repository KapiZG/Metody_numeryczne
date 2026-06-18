def newton_method(func, diff_func, x, eps = 1e-5):
    if func(x) * func(-x) < 0 :
        if func(x) <= eps:
            return x
        i = 0
        while (eps < func(x) or func(x) < -eps) and i < 100:
            x = x - (func(x) / diff_func(x))
            i+=1
        if i < 100:
            return x
        else:
            raise Exception("Doesnt find the solution")
    else:
        raise Exception("Both set ends number has the same symbol")

def bisection_method(func, a, b, eps = 1e-5):
    if func(a) * func(b) < 0 :
        if a != b:
            i = 0
            while True:
                c = (a+b)/2
                if func(c) <= eps and func(c) >= -eps:
                    return c
                elif func(c) < 0:
                    a = c
                else: 
                    b = c
                if i == 1000:
                    raise Exception("Doesnt find the solution")
                i+=1
        else: 
            Exception("A and B are equal to each other")
    else:
        raise Exception("Both set ends number has the same symbol")


