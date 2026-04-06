# Python-Invoice-Generator
A Python-based application designed to automate the billing process through a graphical user interface (GUI). This system streamlines invoice generation, ensuring accuracy and professionalism by eliminating manual errors
# Project Overview 
Manual billing often leads to calculation mistakes. This application automates the entire flow—from data entry to PDF generation—improving the efficiency of small-scale billing tasks.
# Features
Automated Calculations: Computes subtotals based on item quantity and price.
Tax & Discounts: Automatically applies a 5% GST rate and calculates discounts to provide a final total.
PDF Generation: Creates a professional PDF invoice for easy printing and sharing.
GUI Support: Provides a user-friendly interface for entering customer and product details.
# Tech Stack
IDE: Python IDLE.
Language: Python 3.x.
# Implementation Details
The application follows a logical flow to process billing data:
Data Input: The user enters customer information and product lists.
Logic Processing: The system sums the items and applies the following formula:
subtotal = sum(item\_prices)
gst = subtotal \times 0.05
total = subtotal + gst
Output: The final total is displayed, and a formatted PDF is saved.
# Sample Test Case
Input: Item (Shirt), Quantity (1), Price (500).
Processing: Subtotal (Rs. 500) + GST (5%).
Result: Accurate calculation of the final bill with discount handling.
