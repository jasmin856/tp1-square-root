def binary_search_sqrt(n, precision=1e-9):

    low = 0.0
    high = float(n)
    
    i = 0
    while True:
        mid = (low + high) / 2.0
        square = mid * mid
        difference_with_n = abs(square - n)
        
        if difference_with_n <= precision:
            break
            
        if square > n:
            high = mid
        else:
            low = mid
            
        i += 1
    
    return mid