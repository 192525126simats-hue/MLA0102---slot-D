monkey = "floor"
box = "corner"
banana = "hanging"

print("Monkey moves to the box")
monkey = "box"

print("Monkey pushes the box under the banana")
box = "under banana"

print("Monkey climbs the box")
monkey = "on box"

print("Monkey grabs the banana")

if monkey == "on box" and box == "under banana":
    print("Monkey got the banana!")
