init python:
    import requests
    import json

    # Base path ends with a slash so we can append {student_id}.json directly
    FIREBASE_BASE_URL = "https://datastructhesis-default-rtdb.asia-southeast1.firebasedatabase.app/Students/"

    def _student_url(student_id: str) -> str:
        # Avoid double slashes by not adding an extra slash here
        return f"{FIREBASE_BASE_URL}{student_id}.json"

    def send_student_data(name, student_id):
        data = {
            "Name": name,
            "Student ID": student_id,
            "chapter_scores": {
                "Chapter 1: Abstract Data Structures": 0,
                "Chapter 2: Arrays": 0,
                "Chapter 3: Linked List": 0,
                "Chapter 4: Stack & Queues": 0,
                "Chapter 5: Trees": 0,
                "Chapter 6: AVL Trees": 0,
                "Chapter 7: Binary Search Trees": 0,
                "Chapter 8: Heaps": 0,
                "Chapter 9: Associative Arrays": 0,
                "Chapter 10: Graph Algorithms": 0,
                "Chapter 11: Graph Traversal Algorithms": 0
            }
        }
        try:
            # Use json= to set Content-Type and serialize automatically
            response = requests.put(_student_url(student_id), json=data, timeout=10)
            if response.status_code == 200:
                return f"Data saved for {name} (ID: {student_id})"
            else:
                return f"Firebase Error: {response.status_code} - {response.text}"
        except requests.exceptions.RequestException as e:
            return f"Request failed: {e}"

    def submit_scores(student_id):
        """Submit all chapter scores to Firebase"""
        try:
            clean_data = {
                "Name": current_student_name,
                "Student ID": student_id,
                "chapter_scores": {
                    "Chapter 1: Abstract Data Structures": chapter_1_score,
                    "Chapter 2: Arrays": chapter_2_score,
                    "Chapter 3: Linked List": chapter_3_score,
                    "Chapter 4: Stack & Queues": chapter_4_score,
                    "Chapter 5: Trees": chapter_5_score,
                    "Chapter 6: AVL Trees": chapter_6_score,
                    "Chapter 7: Binary Search Trees": chapter_7_score,
                    "Chapter 8: Heaps": chapter_8_score,
                    "Chapter 9: Associative Arrays": chapter_9_score,
                    "Chapter 10: Graph Algorithms": chapter_10_score,
                    "Chapter 11: Graph Traversal Algorithms": chapter_11_score,
                }
            }

            put_response = requests.put(_student_url(student_id), json=clean_data, timeout=10)
            if put_response.status_code == 200:
                return "Scores submitted successfully!"
            else:
                return f"Failed to submit: {put_response.status_code} - {put_response.text}"
        except requests.exceptions.RequestException as e:
            return f"Submit failed: {e}"

# User/session state
default student_input = ""
default current_student_id = ""
default current_student_name = ""

# Define chapter scores so submit_scores has values to send
default chapter_1_score = 0
default chapter_2_score = 0
default chapter_3_score = 0
default chapter_4_score = 0
default chapter_5_score = 0
default chapter_6_score = 0
default chapter_7_score = 0
default chapter_8_score = 0
default chapter_9_score = 0
default chapter_10_score = 0
default chapter_11_score = 0

screen student_input_screen(prompt):
    window:
        yalign 0.5
        background None
        yfill True

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 10

            text prompt xalign 0.5

            input:
                # Initial text; the actual value is bound below
                default ""
                # Allow letters, digits, dash, space
                allow "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789- "
                # Bind to the variable 'student_input'
                value VariableInputValue("student_input")
                length 40

            textbutton "Submit":
                action Return()

label database_user_info:
    # Get student name
    $ student_input = ""
    call screen student_input_screen("Enter your name:")
    $ student_name = student_input.strip()

    if student_name == "":
        "Name cannot be empty. Please try again."
        jump database_user_info

    # Get student ID
    $ student_input = ""
    call screen student_input_screen("Enter your ID number:")
    $ student_id = student_input.strip()

    if student_id == "":
        "ID cannot be empty. Please try again."
        jump database_user_info

    # Store for later use
    $ current_student_id = student_id
    $ current_student_name = student_name

    # Send data directly to Firebase under their ID
    $ result_msg = send_student_data(student_name, student_id)
    "Server response: [result_msg]"

    return

label submit_all_chapter_scores:
    if current_student_id == "":
        "You need to register first!"
        call database_user_info

    $ result = submit_scores(current_student_id)
    "[result]"

    return