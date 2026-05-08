#print("Hello, World!")
def area_of_circle(r):
    area = 3.142 * r * r
    return area

First_area = area_of_circle(6)
print (f" first area = {First_area}")

radius_of_P = 6
radius_of_r = 3

area_of_P = area_of_circle(radius_of_P)
area_of_r = area_of_circle(radius_of_r)

print ("area_of_P = ", area_of_P)
print ("area_of_r = ", area_of_r)
