import function as f

def derivative(x, h):
    return ( f.function( x + h ) - f.function( x - h) ) / (2 * h)

def method(x, h, t, i):

    prev_solution = float('inf')
    new_solution = x

    iter = 0
    while abs(new_solution - prev_solution) > t and iter < i:

        print(new_solution)

        prev_solution = new_solution
        f = f.function(prev_solution)
        fprime = derivative(prev_solution, h)
        try:
            new_solution = prev_solution - ( f / fprime )
        except:
            return new_solution

        iter += 1

    return new_solution
