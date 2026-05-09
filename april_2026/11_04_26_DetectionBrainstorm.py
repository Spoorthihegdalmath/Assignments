"""
Assignment Name : Detection Brainstorm
Date: 11/04/2026
Description : List 5 uses of face/object detection and design one solution.
"""

def print_detection_brainstorm():
    print("--- 5 Uses of Face/Object Detection ---")
    uses = [
        "1. Security and Surveillance (e.g., identifying unauthorized personnel or tracking stolen vehicles).",
        "2. Autonomous Vehicles (e.g., detecting pedestrians, traffic lights, and other cars).",
        "3. Medical Imaging (e.g., detecting tumors or anomalies in X-rays and MRIs).",
        "4. Retail and Marketing (e.g., analyzing customer demographics or tracking inventory on shelves).",
        "5. Social Media and Entertainment (e.g., applying face filters, auto-tagging photos)."
    ]
    
    for use in uses:
        print(use)
        
    print("\n--- Solution Design: Automated Attendance System ---")
    design = """
Objective: Create an attendance system using face detection.

Components:
1. Camera: To capture real-time video feed at the entrance.
2. Face Detection Model: (e.g., Haar Cascades or MTCNN) to locate faces in the frame.
3. Face Recognition Model: (e.g., FaceNet) to extract features and match against a database of known employees/students.
4. Database: To store registered face embeddings and attendance logs.

Workflow:
- Step 1: Capture frame from camera.
- Step 2: Detect faces in the frame.
- Step 3: For each detected face, extract embeddings.
- Step 4: Compare embeddings with database to find a match.
- Step 5: If matched, log the timestamp and person's ID in the attendance database.
- Step 6: Display confirmation on a screen.
"""
    print(design)

if __name__ == "__main__":
    print_detection_brainstorm()
