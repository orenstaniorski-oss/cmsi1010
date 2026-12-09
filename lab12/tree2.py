from math import radians
from Tree.core import Tree
from PIL import Image

background_color = (200, 240, 250)
leaf_color = (30, 160, 30)
trunk_width = 30
base_trunk_color = (50, 40, 0)
small_branch_color = (180, 130, 30)
branch_gradient = (*base_trunk_color, *small_branch_color)

trunk_length = 200
first_branch_line = (0, 0, 0, -trunk_length)
scales_and_angles = [(0.75, radians(-30)), (0.75, radians(30))]
age = 10

tree1 = Tree(pos=first_branch_line, branches=scales_and_angles)
tree2 = Tree(pos=(50,0,0,-200),branches=scales_and_angles)
tree1.grow(age)
tree2.grow(12)
tree1.move_in_rectangle()
tree2.move_in_rectangle()
image = Image.new("RGB", tree1.get_size(), background_color)
tree1.draw_on(image, branch_gradient, leaf_color, trunk_width)
tree2.draw_on(image, branch_gradient, leaf_color, trunk_width)
image.show()