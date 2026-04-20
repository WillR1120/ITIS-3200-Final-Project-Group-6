# IoT Security Project

This project demonstrates core cybersecurity concepts in an Internet of Things (IoT) environment by comparing two versions of the same smart door access system: an insecure implementation and a secure implementation. The goal is to show how small design decisions in communication, authentication, and data handling can create major security risks, and how those risks can be reduced through better engineering practices.

The repository is organized into two folders, `insecure` and `secure`, each containing simulated components for a sensor, server, and door lock. The insecure version models weak or missing protections that can expose systems to attacks such as spoofing, unauthorized access, or untrusted message handling. The secure version introduces practical safeguards, including stronger validation and security-focused logic, to demonstrate how the same system can be hardened.

By studying both versions side by side, this project supports hands-on learning for students and developers who are new to IoT security. It highlights real-world tradeoffs between convenience and protection, and reinforces the importance of secure-by-design thinking when building connected systems.



How to run 
Terminal 1 — Insecure server
cd iot-security-project/insecure
python server.py

You MUST leave this running.

Terminal 2 — Sensor
cd iot-security-project/insecure
python sensor.py
Terminal 3 — Door (ATTACK + NORMAL)
Option A (normal user):
python door_lock.py
Option B (attacker):
python attacker_door.py
WHAT TO SHOW HERE

Run attacker and say:

“This simulates an attacker sending requests without authentication.”

Then show:

✔ fake data accepted
✔ command still works
✔ no protection

PART 2 — SECURE DEMO (show fix)

Now STOP all insecure terminals:

CTRL + C in all terminals
Terminal 1 — Secure server
cd iot-security-project/secure
python server.py
Terminal 2 — Secure sensor
cd iot-security-project/secure
python sensor.py
Terminal 3 — Secure door (two options)
Legit user:
python secure_door.py
Attacker:
python attacker_door.py
