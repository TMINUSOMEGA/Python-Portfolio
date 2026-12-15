# Buildings with an ocean view.
# The ocean is on the right. A building has an ocean view
# if all buildings to its right are strictly shorter.
def find_buildings_with_ocean_view(heights):
    ocean_view = []
    max_height = float('-inf')  

    for i in range(len(heights) - 1, -1, -1):  
        if heights[i] > max_height:
            ocean_view.append(i)
            max_height = heights[i]

    ocean_view.reverse()  
    return ocean_view


x = [3, 9, 2, 5, 1, 4]
print("Ocean view of buildings are:", find_buildings_with_ocean_view(x))

text = 'example'
print(text)