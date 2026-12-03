#! /usr/bin/env python3

with open('day2_input.txt', 'r') as f:
    data = f.read().strip()

""" The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. """
waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

total = 0

def travel(destination, current='r', path_to_go=data):
    global total

    distance = (waypoints.index(destination) - waypoints.index(current)) % 6
    if distance == 0: distance = 6
    total = total + distance

    # print(f'waypoint: {destination} afstand: {distance} total: {total}')

    _, _, path_to_go = path_to_go.partition(destination)
    # print(f'new waypoint: {sep} nog te gaan {data}')

    if path_to_go:
        travel(path_to_go[0], destination, path_to_go)


print('----- part 1 -----')
travel(data[0])
print(total)

print('----- part 2 -----')
total = 0
order = ['r', 'v', 'b', 'g', 'y', 'o']
data2 = ''.join(sorted(data, key=order.index))
travel(data2[0], 'r', data2)
print(total)
