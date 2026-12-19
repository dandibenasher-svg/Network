import ipaddress

def split_route(route):
    """
    splits given part of a list
    :param route:
    :return: returns the line split by spaces
    """
    parts = route.split()
    return parts

file = open("route_table.txt", "r")
routes = file.readlines()
file.close()

while True:
    user_ip = input("enter IP address or exit to exit ")
    if user_ip == "exit":
        break
    try:
        user_ip = int(ipaddress.IPv4Address(user_ip)) # check if its a valid ipv4 ip
    except ValueError:
        print("invalid IP address, try again ")
        continue

    for i in range(len(routes) - 1, -1, -1): #first -1 is start from the end, second -1 is stop only after reaching the start
        parts = split_route(routes[i])# third -1 is we jump -1 parts of the list so we go back
        destination = int(ipaddress.IPv4Address(parts[0]))
        mask = int(ipaddress.IPv4Address(parts[1]))
        interface = parts[2]

        if user_ip & mask == destination:
            print("interface:", interface)
            break
