import gc
import sys

# Function to show the current number of objects in each generation
def show_gc_count():
    gen0, gen1, gen2 = gc.get_count()
    print(f"Generation 0: {gen0} objects")
    print(f"Generation 1: {gen1} objects")
    print(f"Generation 2: {gen2} objects")
    print("-" * 40)

# Function to create some objects and track gc counts
def create_objects():
    # Create some objects
    obj1 = [1, 2, 3]  # A list object
    obj2 = {"name": "John", "age": 30}  # A dictionary object
    obj3 = "Hello, World!"  # A string object

    # Creating a circular reference (to simulate memory leaks)
    obj4 = []
    obj4.append(obj4)  # A circular reference

    return obj1, obj2, obj3, obj4

# Function to manually collect garbage and show counts
def collect_garbage():
    print("\nManual garbage collection:")
    gc.collect()  # Force a garbage collection cycle
    show_gc_count()

def main():
    # Disable automatic garbage collection to demonstrate manual collection
    gc.disable()

    # Show initial GC count
    print("Initial GC counts:")
    show_gc_count()

    # Create objects and show GC count
    print("Creating objects...")
    create_objects()
    show_gc_count()

    # Manually collect garbage and show updated GC count
    collect_garbage()

    # Re-enable the garbage collection and collect again
    gc.enable()
    collect_garbage()

if __name__ == "__main__":
    main()
