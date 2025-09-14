# Create a Node class to represent each customer in the waitlist
class Node:
    def __init__ (self, name):
        self.name = name
        self.next = None
    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''
    
    



# Create a LinkedList class to manage the waitlist
class LinkedList:
    def __init__ (self):
        self.head = None

    def add_front(self, name):
        if not self.head:
            self.head = Node(name)
        else:
            new_node = Node(name)
            new_node.next = self.head
            self.head = new_node
    def add_end(self, name):
        if not self.head:
            self.head = Node(name)
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = Node(name)
    def print_list(self):
        current = self.head
        if not current:
            print("Waitlist is empty.")
            return
        while current:
            print(current.name)
            current = current.next

    def remove(self, name):
        if not self.head:
            print("Waitlist is empty. Cannot remove.")
            return
        else:
            if self.head.name == name:
                self.head = self.head.next
                return
            current = self.head
            while current.next:
                if current.next.name == name:
                    current.next = current.next.next
                    return
                current = current.next
            print(f"Customer {name} not found in waitlist.")
    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    


def waitlist_generator():
    waitlist = LinkedList()
    # Create a new linked list instance
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            waitlist.add_front(name)
            # Call the add_front method
            

        elif choice == "2":
            name = input("Enter customer name to add to end: ") 
            waitlist.add_end(name)
            # Call the add_end method
            

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            waitlist.remove(name)
            # Call the remove method
            
            
        elif choice == "4":
            print("Current waitlist:")
            waitlist.print_list()
            # Print out the entire linked list using the print_list method.
            
            
            

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

# Call the waitlist_generator function to start the program
waitlist_generator()

'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?
- What role does the head play?
- When might a real engineer need a custom list like this?

The list works as a linked list where each node represents a customer on the waitlist and stores their name as the information.
The linked list class then represents the list itself, which manages the order of the location of each of the nodes. 
The linked list class has a head that represents the starting point of the list at all times, and everything else is called by using
the variables current and following to traverse the list. Doing so allows us to easily move things to the front or the end of the list. 
An engineer might need a custom list like this when they need to manage a list of constantly changing items and don't want to 
worry about the size of the list or moving things around in memory. A linked list allows for easy insertion and deletion of items. 
Also, with an example like this, a waitlist, it helps when you don't have to worry about inserting at a specific index. There are VIP's who go to the front
and the general public who wait their turn and get added to the end of the list. If there were an instance where we specifically wanted to add people to specific
points in line, it would become more challenging to manage. However, having a product that only needs to be traversed and not abstractly called upon makes 
a linked list much more sense.
'''
