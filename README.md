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

O- Detection: No agglutination in any of the slides.

A- and B- Detection: Agglutination only in the respective reagent slide.

2. Invalid Test (Safety Check)
The system is programmed to detect errors in the testing process. If the 'Control' slide shows unexpected behavior, it alerts the user immediately.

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
