# 🔐 Steganography using LSB Technique

## 📌 Overview
This project explores **Least Significant Bit (LSB) Steganography**, a technique used to hide data inside digital images without visibly altering them. The system allows embedding and extraction of files such as text and scripts within images using pixel-level manipulation.

This project also evaluates the **security, vulnerabilities, and detectability** of LSB-based steganography in real-world scenarios.

---

## 🎯 Objectives
- Develop a Python-based tool for hiding and extracting data in images  
- Understand how covert communication works using steganography  
- Analyze vulnerabilities and risks in LSB techniques  
- Perform steganalysis using real-world tools  

---

## 🧠 What is Steganography?
Steganography is the practice of hiding information inside another file (like an image) so that its **existence is concealed**, unlike encryption which only hides the content.

👉 This project focuses on **LSB (Least Significant Bit)** method:
- Modifies the smallest bits of pixel values  
- Changes are invisible to the human eye  
- Allows embedding of hidden data inside images  

---

## ⚙️ Features
- Embed text or script files inside images  
- Extract hidden payload accurately  
- Uses **64-bit header** for payload size detection  
- Supports sequential pixel and RGB channel traversal  
- Maintains visual integrity of images  

---

## 🛠️ Tech Stack
- **Language:** Python 3.x  
- **Libraries:**  
  - OpenCV (cv2)  
  - NumPy  
  - docopt  
- **Tools Used:**  
  - zsteg  
  - stegseek  
  - Hex editors (HxD, xxd)  

---

## 🔄 Methodology

### 1. Data Embedding
- Payload converted into binary  
- Embedded into image pixels using LSB technique  
- Stored sequentially across RGB channels  

### 2. Payload Extraction
- Reads 64-bit header to determine size  
- Extracts exact data bits  
- Reconstructs original file  

### 3. Steganalysis
- Detect hidden data using tools like zsteg  
- Analyze entropy and file structure  

---

## 📊 Results
- ✅ Achieved **lossless payload recovery**  
- 🖼️ No visible difference between original and stego image  
- 📈 Slight increase in file size (expected)  

📌 As shown in the comparison (page 9), both images appear identical visually while containing hidden data.

---

## ⚠️ Security Findings

### 🔴 Critical Vulnerabilities
- No encryption → data easily extractable  
- Predictable embedding pattern  

### 🟠 Moderate Risks
- Any file type can be hidden (including malware)  
- No integrity verification  

### 🟡 Low Risks
- Weak error handling  
- No logging or audit trail  
- Input format not strictly validated  

---

## 💡 Recommendations

### Immediate
- Disable auto execution of extracted files  
- Add input validation  
- Restrict to PNG format  
- Encrypt payload before embedding  

### Long-Term
- Implement AES encryption  
- Add checksum / HMAC verification  
- Use randomized embedding patterns  

---

## 🚀 Applications
- Cybersecurity research  
- Digital forensics  
- Covert communication systems  
- Educational demonstrations  

---

## 📌 Conclusion
This project demonstrates that while LSB steganography is effective for hiding data, it is **not inherently secure**. Without encryption and proper safeguards, it is vulnerable to detection and misuse.

---

## 👩‍💻 Authors
- Khanak Gupta  
- **Nushitha Sri Nethi**  

---

## 📚 References
- IEEE Papers on Steganography  
- GTSRB and image processing datasets  
- Research on LSB and steganalysis  

---
