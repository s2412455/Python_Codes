# A sample code for calculating the area of circle
def circle_area(radius):
    return (22/7) * (radius**2)

# Calling the function
user_name = input('Please enter your name:')
user_input = float(input('Please enter the radius of circle in cm:'))
print(f'Halla {user_name}\nArea of Circle: {circle_area(user_input):.2f}')
