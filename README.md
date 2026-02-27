AI Blood Group Identification System
A computer vision-based application designed to identify human blood groups by analyzing slide agglutination images. This project uses Image Processing and Machine Learning concepts to automate the detection of agglutination (clumping) in blood samples mixed with reagents (Anti-A, Anti-B, and Anti-D).

🚀 Features
Automated Detection: Identifies blood groups (A, B, AB, O) with both Rh positive and negative factors.

Control Validation: Includes a control check to ensure the test validity. If the control fails, the system marks the test as INVALID.

User-Friendly GUI: Built with Python's Tkinter, allowing users to upload slide images easily.

Real-time Processing: Processes and displays results instantly after all reagent images are uploaded.

🛠️ Tech Stack
Language: Python

GUI Framework: Tkinter

Image Processing: OpenCV (cv2), NumPy

Image Handling: PIL (Pillow)

📸 Project Previews & Outputs
1. Valid Blood Group Results
The system analyzes the reaction in each reagent slide to determine the group.

AB+ Detection: High agglutination in all slides.
<img width="1280" height="616" alt="image" src="https://github.com/user-attachments/assets/6d9e7e4a-265b-4827-9d1c-2efdcab7fe23" />
O- Detection: No agglutination in any of the slides.
<img width="1280" height="681" alt="image" src="https://github.com/user-attachments/assets/dd57e16d-9987-4c75-b14c-7d8c7ace1f6d" />
A- and B- Detection: Agglutination only in the respective reagent slide.
<img width="1280" height="671" alt="image" src="https://github.com/user-attachments/assets/e4182bce-3f96-42dd-9b92-4c174a7518ec" />
<img width="1280" height="650" alt="image" src="https://github.com/user-attachments/assets/3e49fd3d-7642-4e02-a174-b701ac744e53" />
2. Invalid Test (Safety Check)
The system is programmed to detect errors in the testing process. If the 'Control' slide shows unexpected behavior, it alerts the user immediately.
<img width="1280" height="628" alt="image" src="https://github.com/user-attachments/assets/df7db8ea-c7b9-436f-90dc-406cbd1d4923" />
📂 Project Structure
Plaintext
├── Output/              # Processed images output directory
├── main.py              # Main application logic and GUI
├── README.md            # Project documentation
└── requirements.txt     # List of dependencies
⚙️ How to Run
Clone the repository:

Bash
git clone https://github.com/AhmedJamal226/AI_Blood_Group_Identification_System.git
Install dependencies:

Bash
pip install opencv-python numpy pillow
Run the application:
Bash
python main.py
Developed by: Ahmed Jamal
