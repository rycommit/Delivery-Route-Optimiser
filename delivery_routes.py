class Node:

    """
    Represents a location in the delivery graph.

    Args:
        name (str): Label to identify the node.
    """

    # Class constructor used to define the initial attributes
    def __init__(self, name):
        self.name = name
        self.adjacent_nodes = {}

    # Class "string representation" method used to show string representation of object when debugging
    def __repr__(self):
        return f'Node({self.name})'

    # Class method to add connected nodes and their corresponding weights to dictionary attribute
    def add_adjacent_node(self, node, distance):
        self.adjacent_nodes[node] = distance


class Graph:

    """
    Stores nodes for a fully connected, weighted and undirected graph.
    """

    # Class constructor used to define the initial attributes
    def __init__(self):
        self.nodes = []

    # Class method to add node objects to the graph
    def add_node(self, node):
        self.nodes.append(node)

    # Class static method to add edges/connections between nodes
    @staticmethod
    def add_edge(node_1, node_2, distance):
        node_1.add_adjacent_node(node_2, distance)
        node_2.add_adjacent_node(node_1, distance)


class NearestNeighbour:

    """
    Implementation of nearest neighbour algorithm where each step is to the next nearest unvisited node.

    Args:
        graph (obj): Graph object storing graph with nodes.
    """

    # Class constructor used to define the initial attributes
    def __init__(self, graph):
        self.graph = graph

    # Class method to find a route visiting all nodes using nearest neighbours algorithm
    def find_route(self, start_node):
        # Convert nodes list into a set (like a dictionary without values) for quicker operations such as removing
        unvisited = set(self.graph.nodes)
        # Begin our route with the given starting node
        route = [start_node]
        # Set the current node to the starting node
        current = start_node
        # Remove the current/starting node from the set
        unvisited.remove(current)
        # While the set is not empty (all nodes visited)
        while unvisited:
            # Find the nearest unvisited node by getting the min value in the unvisited set when using the distance
            # value between the current node and each node remaining in the unvisited set as the key
            next_node = min(unvisited, key=lambda node: current.adjacent_nodes[node])
            # Add the nearest unvisited node to the route
            route.append(next_node)
            # Remove the nearest unvisited node from the unvisited set
            unvisited.remove(next_node)
            # Set the current node to the nearest unvisited node
            current = next_node

        # When all nodes have been visited all the start node to return to the starting point and return the complete route
        route.append(start_node)
        return route

    # Class static method to calculate the total distance travelled for a given route
    @staticmethod
    def route_distance(route):
        # Initialise the total to 0 to start
        total = 0
        # Iterate through list of lists with route nodes paired with the next route node
        # For example [1, 2, 3, 4] would become [[1, 2], [2, 3], [3, 4]]
        for node, next_node in zip(route, route[1:]):
            # Increment the total by the distance between the two nodes
            total += node.adjacent_nodes[next_node]
        # When the loop is finished return the total
        return total


class TwoOpt:

    """
    Implementation of the two-opt improvement algorithm where the nearest neighbour result is potentially improved by
    trying every combination of swapping values between the first and last elements. This is different from trying
    every possible route as it is just trying every possible variation of the existing route with fixed start and ends.
    """

    # Class static method to improve nearest neighbour result
    @staticmethod
    def improve(route):
        # Set the current best route to a copy of the route given
        best = route
        # Set loop condition boolean too true so it runs at least once
        improved = True
        # Provided a complete iteration of possible combinations has improved the route try again on the new best route
        while improved:
            # Set loop condition boolean too false to stop running if an improvement is not found
            improved = False
            # Calculate the distance for the current best route to compare too
            best_distance = NearestNeighbour.route_distance(best)
            # Set the current best candidate for most optimised route to none for condition later if an improvement is not found
            best_candidate = None
            # Iterate from the second element (skip the start) to the third-to-last element (skip the end plus an extra
            # element to ensure there is two nodes after i to swap in the final iteration) defining where the reversed
            # segment will begin
            for i in range(1, len(route) - 2):
                # Iterate from the element after i to the second-to-last element defining where the reversed segment will end
                for j in range(i + 1, len(route) - 1):
                    # Keep the route the same but reverse the elements between i and j
                    new_route = best[:i] + best[i:j + 1][::-1] + best[j + 1:]
                    # Calculate the distance for the new swapped route
                    new_distance = NearestNeighbour.route_distance(new_route)
                    # If the distance for the new route is shorter than the current best routes distance then update the
                    # best distance and best candidate
                    if new_distance < best_distance:
                        best_distance = new_distance
                        best_candidate = new_route
            # If an improved route was found by trying all possible segment reveals then update the current best route
            # and set the loop condition boolean too true so it runs all potential improvements on improved route
            if best_candidate:
                best = best_candidate
                improved = True
        # When no improvements can be found return the best route that was found
        return best


# Function to demonstrate the functionality of this program
def demonstrate_functionality():
    # Create graph object to store the complete graph
    graph = Graph()

    # Create nodes and add them to the graph
    a = Node('A')
    graph.add_node(a)
    b = Node('B')
    graph.add_node(b)
    c = Node('C')
    graph.add_node(c)
    d = Node('D')
    graph.add_node(d)

    # Add weights/distances between nodes (must be fully connected i.e. every node must be connected to every other node)
    graph.add_edge(a, b, 4)
    graph.add_edge(a, c, 7)
    graph.add_edge(a, d, 3)
    graph.add_edge(b, c, 1)
    graph.add_edge(b, d, 5)
    graph.add_edge(c, d, 6)

    # Create nearest neighbour object storing populated graph as an attribute
    nn = NearestNeighbour(graph)

    # Find a route that visits all points on the graph and output the resulting route and total distance
    nn_route = nn.find_route(a)
    print('Nearest Neighbour Route:')
    print([node.name for node in nn_route])
    print(f'Distance: {nn.route_distance(nn_route)}')

    # Improve the existing route found by the nearest neighbour algorithm using the two opt algorithm and output the
    # resulting route and total distance
    to_route = TwoOpt.improve(nn_route)
    print('\nImproved Route (2-Opt):')
    print([node.name for node in to_route])
    print(f'Distance: {nn.route_distance(to_route)}')


# Call the demonstration of functionality
if __name__ == '__main__':
    demonstrate_functionality()
