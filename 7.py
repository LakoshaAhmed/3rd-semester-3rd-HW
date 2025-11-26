import numpy as np

def create_matrix(n, m):
    matrix = [[0]*n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            if m <= i < n - m and m <= j < n - m:
                matrix[i][j] = 1
            else:
                matrix[i][j] = 0
    return matrix
def create_special_matrix_optimized(n, m):
   
    i_indices = np.arange(1, n + 1) 
    j_indices = np.arange(1, n + 1)  
    
    I, J = np.meshgrid(i_indices, j_indices, indexing='ij')
    
    matrix = ((m < I) & (I <= (n - m))) | ((m < J) & (J <= (n - m)))
    
    return matrix.astype(int)

def test_function(): 
    print("Testing with n=6, m=2:")
    result = create_matrix(6, 2)
    print("LOOP:")
    print(result)
    print("\nOptimized version:")
    optimized_result = create_special_matrix_optimized(6, 2)
    print(optimized_result)
    
    print("\nResults are identical:", np.array_equal(result, optimized_result))
    
test_function()