"""
==================================================
Unit 3 DISCUSSION: List Operations (Insert, Delete, Search)
==================================================

INSTRUCTIONS:
This assignment focuses on understanding how lists behave when elements
are inserted, removed, and searched. You will analyze how Python lists
shift elements in memory and how different operations impact performance.
"""


def insert_at(lst, index, value):
    """
    TODO (Student):
    Insert a value into the list at the specified index.

    Requirements:
    - Use a list operation to insert the value.
    - Add comments explaining what happens to existing elements
      after an insertion occurs.
    - Use comments to explain how insertion performance may vary depending on
      where the insertion occurs.
    """
    # insert() shifts the elements at and after index one position to the right.
    # Inserting near the beginning usually takes longer than appending because
    # more existing elements must be shifted in memory.
    lst.insert(index, value)


def delete_at(lst, index):
    """
    TODO (Student):
    Remove and return the value at the specified index.

    Requirements:
    - Validate that the index exists.
    - Return the removed value.
    - Return None if the index is invalid.
    - Add comments explaining why index validation and safe deletion are important.
    """
    # Validation prevents an IndexError and makes this operation safe for input
    # from a user or another part of the program.
    if 0 <= index < len(lst):
        # pop(index) removes the selected item and shifts later items left.
        return lst.pop(index)
    return None


def search_value(lst, value):
    """
    TODO (Student):
    Search for a value within the list.

    Requirements:
    - Return the index if the value is found.
    - Return -1 if the value is not found.
    - Add comments explaining why this is a linear search and why it scans sequentially.
    """
    # This is a linear search because each item is examined sequentially until
    # a match is found or every item in the list has been checked.
    for index, item in enumerate(lst):
        if item == value:
            return index
    return -1


def main():
    print("=== UNIT 3: LIST OPERATIONS ===")

    # ===============================
    # TODO (Student): INSERTION TESTS
    # ===============================
    #
    # Requirements:
    # 1. Create a list containing several values.
    # 2. Display the original list.
    # 3. Test insertion at:
    #    - the beginning
    #    - the middle
    #    - the end
    # 4. Display the list after each insertion.
    # 5. Use comments to explain each step in the implementation.

    print("\n=== INSERTION TESTS ===")
    # A list of tasks provides a simple real-world example for list operations.
    tasks = ["Email client", "Review report", "Attend meeting"]
    print(f"Original list: {tasks}")

    # Insert a high-priority task at the beginning; the current items shift right.
    insert_at(tasks, 0, "Respond to emergency")
    print(f"After beginning insertion: {tasks}")

    # Insert a task in the middle of the list.
    insert_at(tasks, 2, "Update project plan")
    print(f"After middle insertion: {tasks}")

    # Insert at len(tasks) to append the final task at the end.
    insert_at(tasks, len(tasks), "Submit timesheet")
    print(f"After end insertion: {tasks}")

    # ===============================
    # TODO (Student): DELETION TESTS
    # ===============================
    #
    # Requirements:
    # 1. Delete an item from:
    #    - the beginning
    #    - the middle
    #    - the end
    # 2. Display the removed value.
    # 3. Display the updated list after each deletion.
    # 4. Use comments to clearly explain what is happening in the output.

    print("\n=== DELETION TESTS ===")
    # Start with a new list so each deletion position is easy to observe.
    completed_tasks = tasks.copy()
    removed = delete_at(completed_tasks, 0)
    print(f"Removed from beginning: {removed}; updated list: {completed_tasks}")

    middle_index = len(completed_tasks) // 2
    removed = delete_at(completed_tasks, middle_index)
    print(f"Removed from middle: {removed}; updated list: {completed_tasks}")

    removed = delete_at(completed_tasks, len(completed_tasks) - 1)
    print(f"Removed from end: {removed}; updated list: {completed_tasks}")

    # ===============================
    # TODO (Student): SEARCH TESTS
    # ===============================
    #
    # Requirements:
    # 1. Search for a value that exists.
    # 2. Search for a value that does not exist.
    # 3. Display the search results with clear explanations.
    # 4. Use comments to explain each step.

    print("\n=== SEARCH TESTS ===")
    # Searching for an existing item returns its current index.
    found_value = "Review report"
    found_index = search_value(tasks, found_value)
    print(f"Search for '{found_value}': found at index {found_index}")

    # Searching for a missing item returns -1 after checking the entire list.
    missing_value = "Schedule vacation"
    missing_index = search_value(tasks, missing_value)
    print(f"Search for '{missing_value}': not found (result {missing_index})")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Delete using an invalid index
    # - Search for a missing value
    # - Insert into an empty list
    # - Delete from an empty list
    # - Use comments to explain each edge case.

    print("\n=== EDGE CASES ===")
    # An invalid deletion is handled safely and returns None instead of raising an error.
    invalid_removed = delete_at(tasks, 99)
    print(f"Delete with invalid index 99: {invalid_removed}")

    # Inserting into an empty list at index 0 creates the first item successfully.
    empty_list = []
    insert_at(empty_list, 0, "First task")
    print(f"Insert into an empty list: {empty_list}")

    # Deleting from an empty list is another safe edge case.
    empty_removed = delete_at([], 0)
    print(f"Delete from an empty list: {empty_removed}")



if __name__ == "__main__":
    main()
