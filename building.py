#code
# NZJ IT SOLUTIONS - Python + AutoCAD 3D
# Topic: Draw 30x40 Building using Python
import ezdxf

# 1. Create new DXF fileb 
doc = ezdxf.new("R2010")
msp = doc.modelspace()

# ------------------------------------------------
# 2. FUNCTION: draw_box()
# One function -> Many Rooms
# Length = X, Width = Y, Height = Z
# ------------------------------------------------
def draw_box(x, y, z, length, width, height):
    # 8 corners of a box
    p1 = (x, y, z)
    p2 = (x + length, y, z)
    p3 = (x + length, y + width, z)
    p4 = (x, y + width, z)
    p5 = (x, y, z + height)
    p6 = (x + length, y, z + height)
    p7 = (x + length, y + width, z + height)
    p8 = (x, y + width, z + height)

    # Bottom Rectangle (Floor)
    #SINGLE COMMENT 
    ''' MULTILINE COMMENT '''
    msp.add_line(p1, p2)
    msp.add_line(p2, p3)
    msp.add_line(p3, p4)
    msp.add_line(p4, p1)

    # Top Rectangle (Roof)
    msp.add_line(p5, p6)
    msp.add_line(p6, p7)
    msp.add_line(p7, p8)
    msp.add_line(p8, p5)

    # 4 Vertical Pillars (Walls)
    msp.add_line(p1, p5)
    msp.add_line(p2, p6)
    msp.add_line(p3, p7)
    msp.add_line(p4, p8)

# ------------------------------------------------
# 3. 30 x 40 BUILDING LOGIC
# Foundation -> Outer Box -> Rooms -> Doors/Windows -> Height
# ------------------------------------------------

LENGTH = 30   # X direction - 30 ft
WIDTH = 40    # Y direction - 40 ft
HEIGHT = 10   # Z direction - 1 Floor = 10 ft
FLOORS = 3    # Change this to 2, 4, 5 - Building changes automatically!

print(f"Drawing {LENGTH} x {WIDTH} Building with {FLOORS} Floors...")

# LOOP: Repeat smartly - No need to write code 3 times
for floor in range(FLOORS):
    z = floor * HEIGHT  # Floor 1 z=0, Floor 2 z=10, Floor 3 z=20
    print(f"Drawing Floor {floor+1} at Height {z} ft")

    # A) Draw Outer Box - Full Building
    draw_box(0, 0, z, LENGTH, WIDTH, HEIGHT)

    # B) Create Rooms Inside - Using same draw_box() function
    # Hall - Big Room
    draw_box(2, 2, z, 16, 18, HEIGHT)
    # Bedroom 1
    draw_box(20, 2, z, 8, 12, HEIGHT)
    # Bedroom 2
    draw_box(20, 16, z, 8, 12, HEIGHT)
    # Kitchen
    draw_box(2, 22, z, 10, 10, HEIGHT)

    # C) Add Doors - Simple lines on wall (Front side)
    # Main Door - at (14, 0)
    msp.add_line((14, 0, z), (14, 0, z + 7))
    msp.add_line((17, 0, z), (17, 0, z + 7))
    msp.add_line((14, 0, z + 7), (17, 0, z + 7))

    # D) Add Windows - On side wall
    msp.add_line((0, 10, z + 4), (0, 16, z + 4))
    msp.add_line((0, 10, z + 7), (0, 16, z + 7))
    msp.add_line((0, 10, z + 4), (0, 10, z + 7))
    msp.add_line((0, 16, z + 4), (0, 16, z + 7))

# ------------------------------------------------
# 4. Save File
# Python Code -> .dxf File -> Open in AutoCAD -> 3D Drawing
# ------------------------------------------------
doc.saveas("30x40_Building_3Floors.dxf")
print("SUCCESS! File Saved: 30x40_Building_3Floors.dxf")
print("Now Open it in AutoCAD and Press: Top View -> 3D View")
