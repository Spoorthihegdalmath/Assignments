# Date: 20-02-2026
# Assignment Name: NumPy Speed Test

import time
import builtins
# Try importing numpy, gracefully handle if not installed in current env
try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    print("NumPy is not installed. Will mock testing if necessary.")
    HAS_NUMPY = False

def speed_test_demo():
    """
    Demonstrates the performance difference between massive Python lists and NumPy arrays.
    """
    print("--- NumPy Speed Test ---")
    
    size_of_array = 1_000_000
    
    # Step 1: Create a standard Python list
    print(f"Testing with sizes of {size_of_array} elements...")
    start_time = time.time()
    py_list = list(range(size_of_array))
    
    # Step 2: Perform element-wise addition using list comprehension
    py_list_result = [x + 5 for x in py_list]
    py_time = time.time() - start_time
    print(f"Python native list time taken: {py_time:.5f} seconds")
    
    # Step 3: Perform the same using NumPy
    if HAS_NUMPY:
        start_time = time.time()
        np_arr = np.arange(size_of_array)
        
        # NumPy vectorization for addition
        np_arr_result = np_arr + 5
        np_time = time.time() - start_time
        print(f"NumPy array time taken: {np_time:.5f} seconds")
        
        # Step 4: Compare results
        if py_time > 0 and np_time > 0:
            speedup = py_time / np_time
            print(f"NumPy is {speedup:.2f}x faster for this operation!")
    else:
        print("NumPy is unavailable. Please run `pip install numpy`.")

if __name__ == "__main__":
    speed_test_demo()
