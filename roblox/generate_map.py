#!/usr/bin/env python3
"""Build the Cloverfall Isles Roblox place file from editable, named part-models."""
from __future__ import annotations
import math
import random
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path(__file__).with_name("Cloverfall_Isles.rbxlx")
random.seed(37)
serial = 0
root = ET.Element("roblox", {
    "xmlns:xmime": "http://www.w3.org/2005/05/xmlmime",
    "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance",
    "xsi:noNamespaceSchemaLocation": "http://www.roblox.com/roblox.xsd",
    "version": "4",
})
ET.SubElement(root, "External").text = "null"
ET.SubElement(root, "External").text = "nil"

# Roblox material enum values used by the hand-built assets.
PLASTIC, SMOOTH, NEON = 256, 272, 288
WOOD, WOOD_PLANKS = 512, 528
MARBLE, SLATE, CONCRETE, ROCK, COBBLESTONE = 784, 800, 816, 896, 880
GRASS, LEAFY_GRASS, GLASS = 1280, 1284, 1568


def add_item(parent, cls, name, props=()):
    global serial
    serial += 1
    node = ET.SubElement(parent, "Item", {"class": cls, "referent": f"RBXMAP{serial:08X}"})
    properties = ET.SubElement(node, "Properties")
    for typ, key, value in props:
        if typ == "cf":
            element = ET.SubElement(properties, "CoordinateFrame", {"name": key})
            x, y, z, rotation = value
            components = (x, y, z, *rotation)
            names = ("X", "Y", "Z", "R00", "R01", "R02", "R10", "R11", "R12", "R20", "R21", "R22")
            for tag, number in zip(names, components):
                ET.SubElement(element, tag).text = f"{number:.6g}"
        elif typ == "vec3":
            element = ET.SubElement(properties, "Vector3", {"name": key})
            for tag, number in zip(("X", "Y", "Z"), value):
                ET.SubElement(element, tag).text = f"{number:.6g}"
        elif typ == "color":
            r, g, b = value
            packed = (255 << 24) | (r << 16) | (g << 8) | b
            ET.SubElement(properties, "Color3uint8", {"name": key}).text = str(packed)
        else:
            ET.SubElement(properties, typ, {"name": key}).text = str(value)
    ET.SubElement(properties, "string", {"name": "Name"}).text = name
    return node


def group(parent, name):
    return add_item(parent, "Model", name)


def rotation_y(degrees):
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    return (c, 0, s, 0, 1, 0, -s, 0, c)


def rotation_z(degrees):
    a = math.radians(degrees)
    c, s = math.cos(a), math.sin(a)
    return (c, -s, 0, s, c, 0, 0, 0, 1)


def part(parent, name, pos, size, color, material=CONCRETE, shape=1,
         rot=None, collide=True, transparency=0, reflectance=0, cast_shadow=True):
    if rot is None:
        rot = (1, 0, 0, 0, 1, 0, 0, 0, 1)
    props = [
        ("bool", "Anchored", "true"), ("bool", "CanCollide", str(collide).lower()),
        ("bool", "CanTouch", str(collide).lower()), ("bool", "CanQuery", "true"),
        ("bool", "CastShadow", str(cast_shadow).lower()),
        ("cf", "CFrame", (pos[0], pos[1], pos[2], rot)),
        ("color", "Color3uint8", color), ("float", "Transparency", transparency),
        ("float", "Reflectance", reflectance), ("token", "Material", material),
        ("token", "shape", shape), ("vec3", "size", size),
    ]
    return add_item(parent, "Part", name, props)


def block(parent, name, pos, size, color, material=CONCRETE, **kw):
    return part(parent, name, pos, size, color, material, shape=1, **kw)


def cylinder(parent, name, pos, diameter, height, color, material=CONCRETE, **kw):
    # Roblox Part cylinders run along local X, so rotate that axis up into world Y.
    upright = (0, -1, 0, 1, 0, 0, 0, 0, 1)
    return part(parent, name, pos, (height, diameter, diameter), color, material, shape=2, rot=upright, **kw)


def ball(parent, name, pos, size, color, material=PLASTIC, **kw):
    return part(parent, name, pos, size, color, material, shape=0, **kw)


def point_light(parent, name, color, brightness=1.5, radius=20):
    return add_item(parent, "PointLight", name, [
        ("bool", "Enabled", "true"), ("float", "Brightness", brightness),
        ("float", "Range", radius), ("bool", "Shadows", "true"),
        ("color", "Color3uint8", color),
    ])


workspace = add_item(root, "Workspace", "Workspace", [
    ("float", "Gravity", 196.2), ("float", "FallenPartsDestroyHeight", -500),
])
world = group(workspace, "Cloverfall Isles")

# Island shell: a saturated grass crown, layered rock skirt, and turquoise falls.
land = group(world, "01 - Floating island and sea")
block(land, "Ocean sheet", (0, -58, 0), (1000, 3, 1000), (41, 139, 178), SMOOTH,
      collide=False, transparency=0.06, reflectance=0.08)
cylinder(land, "Deep basalt island core", (0, -28, 0), 390, 70, (58, 75, 82), ROCK)
cylinder(land, "Jagged upper cliff band", (0, -4, 0), 374, 20, (83, 101, 103), SLATE)
cylinder(land, "Island grass crown", (0, 2, 0), 356, 18, (79, 137, 74), GRASS)
# Angular stone buttresses break the perfect cylinder silhouette.
for i in range(16):
    angle = 2 * math.pi * i / 16
    r = random.uniform(166, 184)
    x, z = math.cos(angle) * r, math.sin(angle) * r
    size = random.uniform(13, 21)
    ball(land, f"Cliff outcrop {i+1:02d}", (x, random.uniform(-4, 4), z),
         (size, random.uniform(15, 26), size * random.uniform(.75, 1.1)),
         random.choice([(62, 78, 83), (75, 91, 92), (88, 103, 99)]), ROCK)
# Waterfall ribbons set around the outside face, visible from the side.
for i, angle_deg in enumerate((22, 68, 112, 158, 202, 248, 292, 338), 1):
    a = math.radians(angle_deg)
    x, z = math.cos(a) * 184, math.sin(a) * 184
    block(land, f"Waterfall {i} turquoise ribbon", (x, -21, z), (12, 43, 1.4),
          (47, 196, 207), NEON, rot=rotation_y(-angle_deg), collide=False,
          transparency=.28, cast_shadow=False)
    block(land, f"Waterfall {i} lower spray", (x, -43, z), (17, 4, 2.5),
          (107, 219, 219), GLASS, rot=rotation_y(-angle_deg), collide=False,
          transparency=.52, cast_shadow=False)

# One continuous plaza with patterned radial routes; no placeholder flat squares.
plaza = group(world, "02 - Sunward plaza")
cylinder(plaza, "Circular pale stone plaza", (0, 13.5, 0), 108, 5, (177, 174, 150), MARBLE)
cylinder(plaza, "Bronze perimeter inlay", (0, 16.12, 0), 88, .32, (205, 163, 83), WOOD_PLANKS)
cylinder(plaza, "Inner mosaic paving", (0, 16.28, 0), 82, .42, (174, 177, 155), COBBLESTONE)
# Four broken gold compass bars in the paving.
for i, angle in enumerate((0, 90, 180, 270), 1):
    a = math.radians(angle)
    block(plaza, f"Compass ray {i}", (math.sin(a)*34, 16.57, math.cos(a)*34),
          (2.4, .18, 13), (224, 188, 105), WOOD_PLANKS, rot=rotation_y(angle))
# Central beacon focal model.
beacon = group(plaza, "Sunward Beacon - stone, brass, and glass")
cylinder(beacon, "Beacon foot ring", (0, 17.05, 0), 23, 1.5, (101, 110, 103), SLATE)
cylinder(beacon, "Beacon foundation", (0, 18.2, 0), 18, 2.5, (196, 181, 137), MARBLE)
cylinder(beacon, "Beacon tower shaft", (0, 27, 0), 12.5, 16, (123, 137, 131), SLATE)
for i, (x, z) in enumerate(((0,-6.1),(6.1,0),(0,6.1),(-6.1,0)), 1):
    block(beacon, f"Beacon window {i} bronze frame", (x, 27, z), (3.2, 6.5, .6) if z else (.6, 6.5, 3.2),
          (54, 88, 94), WOOD_PLANKS, collide=False)
    block(beacon, f"Beacon window {i} blue glass", (x, 27, z), (2.2, 5.2, .7) if z else (.7, 5.2, 2.2),
          (89, 191, 206), GLASS, collide=False, transparency=.22)
cylinder(beacon, "Beacon balcony", (0, 35.5, 0), 22, 1.2, (173, 157, 117), MARBLE)
for i, (x,z) in enumerate(((0,-9),(9,0),(0,9),(-9,0)), 1):
    block(beacon, f"Balcony baluster {i}", (x, 37, z), (1, 2.5, 1), (103, 75, 53), WOOD)
# Tapered, stepped teal roof and glowing cap.
for i, (diam, y, color) in enumerate(((19,36.5,(49,104,117)),(16,38.3,(59,123,134)),(13,40.1,(49,104,117)),(10,41.9,(59,123,134)),(7,43.7,(49,104,117))), 1):
    cylinder(beacon, f"Beacon roof tier {i}", (0, y, 0), diam, 2.0, color, SMOOTH)
cylinder(beacon, "Gold roof trim", (0, 36.25, 0), 20, .4, (225, 181, 95), WOOD_PLANKS)
ball(beacon, "Beacon luminous crown", (0, 45.7, 0), (5.2, 5.2, 5.2), (255, 218, 137), NEON,
     transparency=.05, cast_shadow=False)
point_light(beacon, "Beacon warm glow", (255, 202, 114), 2.4, 34)
# Arrival spawn is offset from the tower and fountain/traffic.
spawn_props = [
    ("bool", "Anchored", "true"), ("bool", "CanCollide", "true"),
    ("bool", "Neutral", "true"), ("bool", "AllowTeamChangeOnTouch", "false"),
    ("bool", "Enabled", "true"), ("float", "Duration", 0),
    ("cf", "CFrame", (0, 16.85, 31, (1,0,0,0,1,0,0,0,1))),
    ("color", "Color3uint8", (91, 190, 135)), ("token", "Material", SMOOTH),
    ("vec3", "size", (8, 1, 8)),
]
add_item(plaza, "SpawnLocation", "Player Spawn", spawn_props)

# Four complete, visibly distinct handcrafted models, grouped for easy editing.
zones = group(world, "03 - Four built districts")
zone_specs = [("North", (0,-126)), ("East", (126,0)), ("South", (0,126)), ("West", (-126,0))]
pads = {}
for index, (direction, (cx,cz)) in enumerate(zone_specs):
    pad = group(zones, f"{direction} district - landscaped stone foundation")
    pads[direction] = pad
    colors = [(131,159,123),(169,128,83),(115,163,143),(124,151,166)]
    block(pad, "Raised square foundation", (cx, 12.8, cz), (50, 3.6, 50), colors[index], SLATE)
    block(pad, "Inset paving", (cx, 14.68, cz), (45, .28, 45), (183,177,145), COBBLESTONE)
    # Trim is interrupted at the entrance side, leaving a clear path onto the pad.
    for zoff in (-24,24):
        block(pad, f"Perimeter trim Z {zoff}", (cx,14.9,cz+zoff), (48,.28,1.1), (222,182,103), WOOD_PLANKS)
    for xoff in (-24,24):
        block(pad, f"Perimeter trim X {xoff}", (cx+xoff,14.9,cz), (1.1,.28,48), (222,182,103), WOOD_PLANKS)

# NORTH: stepped observatory tower, sapphire windows, balcony, and brass telescope.
obs = group(pads["North"], "North - Starwatch Observatory")
cylinder(obs, "Octagonal-looking stone plinth", (0,15.05,-126), 31, 1.4, (206,190,146), MARBLE)
cylinder(obs, "Observatory lower drum", (0,21,-126), 17, 11, (108,126,122), SLATE)
cylinder(obs, "Observatory upper drum", (0,29,-126), 13.5, 7, (132,147,137), CONCRETE)
for i, (x,z) in enumerate(((0,-8),(8,0),(0,8),(-8,0)),1):
    size = (3.3,5,.7) if z else (.7,5,3.3)
    block(obs, f"Sapphire window frame {i}", (x,22,-126+z), size, (76,83,73), WOOD_PLANKS, collide=False)
    glasssize = (2.3,3.8,.8) if z else (.8,3.8,2.3)
    block(obs, f"Sapphire window {i}", (x,22,-126+z), glasssize, (81,181,204), GLASS,
          collide=False, transparency=.15)
cylinder(obs, "Observatory balcony ring", (0,33,-126), 22, 1.1, (192,177,132), MARBLE)
for i,(x,z) in enumerate(((0,-9),(9,0),(0,9),(-9,0)),1):
    block(obs, f"Balcony rail {i}", (x,34.7,-126+z), (3,1.4,1) if x else (1,1.4,3), (100,70,49), WOOD)
for i,(diam,y,col) in enumerate(((21,34.1,(44,96,111)),(17,36.1,(57,121,134)),(13,38.1,(44,96,111)),(9,40.1,(57,121,134)),(5,42.1,(44,96,111))),1):
    cylinder(obs, f"Layered observatory roof {i}", (0,y,-126), diam, 2.2, col, SMOOTH)
cylinder(obs, "Observatory eave gilt", (0,33.7,-126), 22, .42, (228,185,103), WOOD_PLANKS)
ball(obs, "Observatory beacon lens", (0,44,-126), (4,4,4), (255,218,138), NEON, cast_shadow=False)
point_light(obs,"Observatory lens light",(255,202,130),1.2,22)
# Small telescope points toward the sky from the balcony.
cylinder(obs,"Telescope brass mount",(5,35.5,-128),2,1.2,(186,130,68),WOOD_PLANKS)
block(obs,"Telescope barrel",(5,38,-128),(2.2,2.2,8),(48,83,95),SMOOTH,rot=rotation_z(-28))

# EAST: warm timber-and-stone workshop with gabled roof, chimney, door, and glass.
shop = group(pads["East"], "East - Mosswood Workshop")
block(shop,"Workshop stone foundation",(126,15.25,0),(31,1.4,25),(203,184,135),MARBLE)
block(shop,"Workshop timber walls",(126,21.5,0),(22,11,17),(164,112,69),WOOD)
# Framing beams and trim.
for x in (115.5,136.5):
    for z in (-8,8): block(shop,"Heavy corner post",(x,21.7,z),(1.4,12.2,1.4),(82,57,43),WOOD_PLANKS)
for z in (-8.8,8.8):
    block(shop,"Long eave beam",(126,27,z),(23,1.2,1.1),(84,58,42),WOOD_PLANKS)
# Two pitched roof planes and a ridge beam.
block(shop,"Workshop left roof pitch",(121.4,31.3,0),(13,2.2,20),(133,64,51),WOOD_PLANKS,rot=rotation_z(34))
block(shop,"Workshop right roof pitch",(130.6,31.3,0),(13,2.2,20),(149,73,57),WOOD_PLANKS,rot=rotation_z(-34))
block(shop,"Workshop roof ridge",(126,35.1,0),(1.6,1.5,21),(91,57,45),WOOD_PLANKS)
for z in (-9,0,9):
    block(shop,"Roof tile accent left",(121,32.8,z),(11.5,.24,.45),(183,94,67),WOOD_PLANKS,rot=rotation_z(34),collide=False)
    block(shop,"Roof tile accent right",(131,32.8,z),(11.5,.24,.45),(183,94,67),WOOD_PLANKS,rot=rotation_z(-34),collide=False)
# West-facing entrance with a small awning.
block(shop,"Workshop front door",(114.7,19.7,0),(.5,7,4.2),(83,54,39),WOOD_PLANKS,collide=False)
ball(shop,"Brass door handle",(114.3,20,1.3),(.45,.45,.45),(238,192,98),NEON,collide=False,cast_shadow=False)
block(shop,"Door lintel",(114.3,24,0),(1.4,1,6),(205,163,91),WOOD_PLANKS)
block(shop,"Entrance awning",(112.3,25.2,0),(4.5,1,7),(56,121,125),WOOD_PLANKS)
# Side windows and blue glass.
for z in (-5.5,5.5):
    block(shop,"Workshop window frame",(115.1,22,z),(.6,4.2,3.4),(73,54,41),WOOD_PLANKS,collide=False)
    block(shop,"Workshop blue window",(114.8,22,z),(.7,3.1,2.4),(104,195,205),GLASS,collide=False,transparency=.18)
# Chimney, iron cap, crates and a lantern.
block(shop,"Stone chimney",(133.5,32,-5),(3.2,11,3.2),(102,104,93),SLATE)
block(shop,"Chimney cap",(133.5,37.6,-5),(4.4,1,4.4),(68,75,72),ROCK)
for i,(x,z) in enumerate(((118,-13),(123,-13),(132,13)),1):
    block(shop,f"Supply crate {i}",(x,16,z),(4,3,4),(126,82,50),WOOD_PLANKS)
    block(shop,f"Crate crossbar {i}",(x,17.6,z),(4.2,.35,.45),(206,167,100),WOOD_PLANKS)

# SOUTH: airy glasshouse, visible rafters, curved glass canopy, planters and flowers.
garden = group(pads["South"], "South - Cloverglass Conservatory")
block(garden,"Conservatory stone sill",(0,15.25,126),(31,1.4,25),(216,205,165),MARBLE)
# A ring of window panels and structural uprights.
for x in (-12,0,12):
    for z in (-9.5,9.5):
        block(garden,"Glasshouse end window",(x,21,126+z),(5.7,10,.45),(119,197,198),GLASS,collide=False,transparency=.34)
for z in (-9.5,9.5):
    for x in (-13,0,13):
        block(garden,"Glasshouse timber upright",(x,21,126+z),(1,12,1.2),(79,103,73),WOOD_PLANKS)
for x in (-13,13):
    for z in (-5,5):
        block(garden,"Glasshouse side window",(x,21,126+z),(.45,10,9.5),(119,197,198),GLASS,collide=False,transparency=.34)
for x in (-13,13):
    block(garden,"Glasshouse side frame",(x,21,126),(.8,12,21),(79,103,73),WOOD_PLANKS)
# Tinted dome and ribbed roof make the greenhouse silhouette read clearly from above.
ball(garden,"Large arched glass canopy",(0,26,126),(28,15,23),(107,190,190),GLASS,collide=False,transparency=.63,cast_shadow=False)
for i,x in enumerate((-10,-5,0,5,10),1):
    block(garden,f"Canopy rib {i}",(x,29,126),(.55,8,22),(83,119,91),WOOD_PLANKS,collide=False)
block(garden,"Conservatory ridge",(0,33.2,126),(1.2,1.2,22),(213,179,110),WOOD_PLANKS)
# Planter beds and layered leafy plants.
for i,(x,z) in enumerate(((-7,120),(7,120),(-7,132),(7,132)),1):
    block(garden,f"Raised planter {i}",(x,16.4,z),(8,1.2,5),(113,77,51),WOOD_PLANKS)
    for j in range(3):
        px=x+(j-1)*2
        cylinder(garden,f"Planter {i} stem {j+1}",(px,18,z),.55,3,(63,112,65),WOOD)
        ball(garden,f"Planter {i} flower {j+1}",(px,19.8,z),(2,2,2),random.choice([(242,167,93),(222,132,158),(239,210,112)]),NEON,cast_shadow=False)
block(garden,"Conservatory door",(0,16.5,114.7),(5,4,.6),(82,63,45),WOOD_PLANKS,collide=False)

# WEST: detailed boardwalk and a compact sail skiff with mast and canvas.
harbor = group(pads["West"], "West - Windward Skiff Dock")
block(harbor,"Dock stone landing",(-126,15.05,0),(34,1.3,29),(178,166,128),MARBLE)
# Planked pier extends east from the boat toward the island trail.
for i in range(12):
    x=-109 + i*2.35
    block(harbor,f"Pier deck plank {i+1:02d}",(x,16,0),(2.3,.7,18),(123+(i%2)*9,82,52),WOOD_PLANKS)
for z in (-9.8,9.8):
    block(harbor,"Pier side rail",(-96,18,z),(29,1.1,.8),(83,57,41),WOOD_PLANKS)
    for i in range(6):
        x=-108+i*4.6
        cylinder(harbor,"Pier mooring post",(x,17.8,z),1.5,3.6,(88,62,44),WOOD_PLANKS)
# Boat hull is a few stacked, tapered-looking wooden layers.
block(harbor,"Skiff lower hull",(-132,17.4,0),(10,2,19),(72,54,42),WOOD_PLANKS)
block(harbor,"Skiff upper hull",(-132,18.6,0),(12,1.2,16),(125,78,48),WOOD)
block(harbor,"Skiff golden gunwale",(-132,19.35,0),(13,.45,17),(210,165,89),WOOD_PLANKS)
block(harbor,"Skiff inner deck",(-132,19.65,0),(9,.25,13),(181,139,87),WOOD_PLANKS)
# Bow ornament, mast, spars, and two sails.
ball(harbor,"Skiff bow lantern",(-132,20,-9),(2.4,2.4,2.4),(255,208,118),NEON,cast_shadow=False)
cylinder(harbor,"Skiff mast",(-132,26,0),1.15,14,(90,62,43),WOOD_PLANKS)
block(harbor,"Main sail canvas",(-132,25,0),(.7,9,8),(238,224,181),FABRIC:=1312,collide=False)
block(harbor,"Top sail canvas",(-132,30,0),(.6,5,5),(221,193,135),FABRIC,collide=False)
block(harbor,"Main sail yard",(-132,29,0),(1,1,10),(91,64,45),WOOD_PLANKS)
block(harbor,"Dockside bollard",(-114,17.5,8),(2.3,3,2.3),(80,63,46),WOOD_PLANKS)

# Decorative landscape: bigger multi-cluster canopies and flower beds, kept off routes.
flora = group(world, "04 - Hand-placed grove and flower beds")
tree_positions = [(-60,-82),(-93,-77),(-129,-54),(-117,-24),(-69,-30),(-77,65),(-115,79),(-137,40),(-92,105),
                  (60,-82),(93,-77),(129,-54),(117,-24),(69,-30),(77,65),(115,79),(137,40),(92,105),
                  (-43,119),(43,119),(-43,-119),(43,-119),(-151,0),(151,0)]
for i,(x,z) in enumerate(tree_positions,1):
    h=random.uniform(10,14)
    cylinder(flora,f"Grove tree {i:02d} trunk",(x,11+h/2,z),random.uniform(2.4,3.4),h,(92,66,46),WOOD)
    leaf=random.choice([(42,113,65),(54,132,73),(66,145,82),(77,151,91)])
    cy=11+h
    ball(flora,f"Grove tree {i:02d} crown center",(x,cy,z),(14,12,14),leaf,LEAFY_GRASS)
    for j,(ox,oz) in enumerate(((-4,0),(4,1),(0,-4),(1,4)),1):
        ball(flora,f"Grove tree {i:02d} crown lobe {j}",(x+ox,cy+random.uniform(-1,2),z+oz),(8,8,8),leaf,LEAFY_GRASS)
    ball(flora,f"Grove tree {i:02d} sunlit tip",(x-1,cy+4,z-1),(5,4,5),(106,171,92),LEAFY_GRASS)
# Low flower/fern groupings add color along the open lawn.
for i,(x,z) in enumerate(((-51,-112),(51,-112),(-52,111),(52,111),(-149,-67),(149,67),(-149,67),(149,-67)),1):
    for j in range(3):
        px=x+(j-1)*3
        cylinder(flora,f"Fern {i}-{j} stem",(px,12.4,z),.5,2.8,(58,111,59),GRASS)
        ball(flora,f"Fern {i}-{j} leaves",(px,13.8,z),(4.5,1.7,3.6),(62,151,79),LEAFY_GRASS)
        ball(flora,f"Fern {i}-{j} bloom",(px,14.8,z),(1.6,1.6,1.6),random.choice([(242,176,97),(230,130,150),(242,221,139)]),NEON,cast_shadow=False)

# Four paths are tiled in overlapping stone slabs and edged in brass-colored trim.
paths = group(world, "05 - Four patterned approach paths")
directions = [("North",0,-1),("East",1,0),("South",0,1),("West",-1,0)]
for direction,dx,dz in directions:
    for j,d in enumerate((46,54,62,70,78,86,94,102),1):
        x,z=dx*d,dz*d
        length=8.4
        size=(20,2,length) if dz else (length,2,20)
        color=(151,158,148) if j%2 else (129,144,140)
        block(paths,f"{direction} bridge paving {j}",(x,12.9,z),size,color,COBBLESTONE if j%2 else CONCRETE)
    # Slim inset centerline and paired raised golden rails.
    if dz:
        block(paths,f"{direction} path center inlay",(0,14.0,dz*74),(1.2,.16,62),(222,186,107),WOOD_PLANKS,collide=False)
        for side in (-1,1):
            block(paths,f"{direction} path edge {side}",(side*11,14.0,dz*74),(.65,.35,64),(203,170,105),WOOD_PLANKS)
    else:
        block(paths,f"{direction} path center inlay",(dx*74,14.0,0),(62,.16,1.2),(222,186,107),WOOD_PLANKS,collide=False)
        for side in (-1,1):
            block(paths,f"{direction} path edge {side}",(dx*74,14.0,side*11),(64,.35,.65),(203,170,105),WOOD_PLANKS)

# Individually modeled lamps on the trails and four hanging plaza pennants.
lamps = group(world, "06 - Copper path lamps and banners")
count=0
for dx,dz in ((0,-1),(1,0),(0,1),(-1,0)):
    for distance in (64,88):
        for side in (-1,1):
            count+=1
            x=dx*distance-side*dz*15
            z=dz*distance+side*dx*15
            cylinder(lamps,f"Lamp {count:02d} foot",(x,11.8,z),3.2,1.4,(78,87,80),SLATE)
            cylinder(lamps,f"Lamp {count:02d} post",(x,16.5,z),1.2,8.4,(99,68,45),WOOD_PLANKS)
            cylinder(lamps,f"Lamp {count:02d} collar",(x,20.7,z),3.1,.5,(216,171,93),WOOD_PLANKS)
            ball(lamps,f"Lamp {count:02d} glass",(x,22,z),(2.5,2.5,2.5),(255,214,134),NEON,cast_shadow=False)
            point_light(lamps,f"Lamp {count:02d} pointlight",(255,193,109),1.1,16)

# Daylight, stronger contrast, and effectively no fog to prevent the washed-out look.
add_item(root, "Lighting", "Lighting", [
    ("float", "Brightness", 1.55), ("float", "ClockTime", 14.2),
    ("float", "ExposureCompensation", -0.08),
    ("color", "Ambient", (83, 94, 97)), ("color", "OutdoorAmbient", (120, 143, 144)),
    ("color", "FogColor", (183, 218, 227)), ("float", "FogStart", 0),
    ("float", "FogEnd", 100000), ("bool", "GlobalShadows", "true"),
])

# Frame the full island and its taller landmark in the Studio viewport.
def look_at(position, target):
    px,py,pz=position; tx,ty,tz=target
    back=[px-tx,py-ty,pz-tz]
    n=math.sqrt(sum(v*v for v in back)); back=[v/n for v in back]
    up0=[0,1,0]
    right=[up0[1]*back[2]-up0[2]*back[1],up0[2]*back[0]-up0[0]*back[2],up0[0]*back[1]-up0[1]*back[0]]
    n=math.sqrt(sum(v*v for v in right)); right=[v/n for v in right]
    up=[back[1]*right[2]-back[2]*right[1],back[2]*right[0]-back[0]*right[2],back[0]*right[1]-back[1]*right[0]]
    return (px,py,pz,(right[0],up[0],back[0],right[1],up[1],back[1],right[2],up[2],back[2]))
add_item(workspace, "Camera", "Camera", [
    ("cf", "CFrame", look_at((0,235,315),(0,13,0))),
    ("cf", "Focus", (0,15,0,(1,0,0,0,1,0,0,0,1))),
    ("token", "CameraType", 0), ("float", "FieldOfView", 70),
    ("bool", "HeadLocked", "true"), ("float", "HeadScale", 1),
])

ET.indent(root, space="  ")
OUT.write_bytes(ET.tostring(root, encoding="utf-8", xml_declaration=True))
print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes, {serial} instances)")
