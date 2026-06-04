"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO (student): define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.

EXPECTED_BAKE_TIME = 40
print(EXPECTED_BAKE_TIME)
"""
    shows the expected bake time
    """
    

#TODO (student): Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(elapsed_bake_time):
    """Calculate elapsed bake time minutes.
    
    Parameters:
        elapsed_bake_time (int): The time spent to bake lasanga.
    
    Returns:
        int: The time remaining to bake lasanga.

    This function takes one integer time elapsed to cook lasanga and returns
    the total remaining minutes to cook.
    
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time
    bake_time_remaining(30)
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    pass
"""
    calculates the remaining bake time
    """
    

#TODO (student): Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.

def preparation_time_in_minutes(number_of_layers):
    """Calculate preparation time in minutes.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
    
    Returns:
        int: The preparation time according to the total number of layers of the lasanga.

    This function takes one integer representing the number of lasagna 
    layers. It calculates 
    the total elapsed minutes spent cooking.
    
    """
    return 2 * number_of_layers

    
    
#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate preparation time in minutes.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
    
    Returns:
        int: The preparation time according to the total number of layers of the lasanga.

    This function takes one integer representing the number of lasagna 
    layers. It calculates 
    the total elapsed minutes spent cooking.
    
    """
    return 2 * number_of_layers + elapsed_bake_time
   
# TODO (student): Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)


    
