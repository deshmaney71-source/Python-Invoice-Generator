import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import random, os

# IMAGE SUPPORT
from PIL import Image, ImageTk

# PDF
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image as RLImage
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# ---------------- SHOP ----------------
SHOP_NAME = "ARIHANT SAREES"
GST_NO = "27ASVPD4974D1ZD"
SHOP_ADDRESS = "Main Road, Vairag, Solapur Maharashtra - 413402"

PRODUCT_LIST = [
    "Silk Saree", "Cotton Saree", "Banarasi Saree",
    "Designer Saree", "Lehenga", "Kurti","paithni"
]

styles = getSampleStyleSheet()

# ---------------- ADD ITEM ----------------
def add_item():
    name = entry_product.get()
    if name == "Select Item":
        messagebox.showerror("Error", "Select product")
        return

    try:
        qty = int(entry_qty.get())
        price = float(entry_price.get())
    except:
        messagebox.showerror("Error", "Invalid input")
        return

    total = qty * price
    tree.insert("", "end", values=(name, qty, price, total))

    entry_qty.delete(0, tk.END)
    entry_price.delete(0, tk.END)

    update_total()

# ---------------- EDIT ----------------
def edit_item():
    selected = tree.selection()
    if not selected:
        return

    item = tree.item(selected[0])["values"]

    entry_product.set(item[0])
    entry_qty.delete(0, tk.END)
    entry_qty.insert(0, item[1])
    entry_price.delete(0, tk.END)
    entry_price.insert(0, item[2])

    tree.delete(selected[0])
    update_total()

# ---------------- DELETE ----------------
def delete_item():
    for s in tree.selection():
        tree.delete(s)
    update_total()

# ---------------- TOTAL ----------------
def update_total():
    subtotal = sum(float(tree.item(i)["values"][3]) for i in tree.get_children())

    try:
        disc = float(entry_discount.get() or 0)
    except:
        disc = 0

    gst = subtotal * 0.05
    discount = subtotal * disc / 100
    total = subtotal + gst - discount

    lbl_subtotal.config(text=f"Subtotal: Rs.{subtotal:.2f}")
    lbl_gst.config(text=f"GST (5%): Rs.{gst:.2f}")
    lbl_discount.config(text=f"Discount: -Rs.{discount:.2f}")
    lbl_total.config(text=f"Grand Total: Rs.{total:.2f}")

# ---------------- BUILD ----------------
def build_invoice():
    disc = float(entry_discount.get() or 0)

    inv = random.randint(1000, 9999)
    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    subtotal = sum(float(tree.item(i)["values"][3]) for i in tree.get_children())
    gst = subtotal * 0.05
    discount = subtotal * disc / 100
    total = subtotal + gst - discount

    return inv, date, subtotal, gst, discount, total

# ---------------- PDF ----------------
def save_pdf(inv, date, subtotal, gst, discount, total):
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.pagesizes import A4

    filename = f"Invoice_{inv}.pdf"
    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=30,
        rightMargin=30,
        topMargin=110,
        bottomMargin=40
    )

    elements = []

    # ---------------- PAGE DESIGN ----------------
    def draw_design(canvas, doc):

        # OUTER BORDER
        canvas.setLineWidth(2)
        canvas.rect(15, 15, 565, 810)

        # HEADER BAR
        canvas.setFillColorRGB(0.6, 0.2, 0.1)
        canvas.rect(15, 760, 565, 65, fill=1)

        # SHOP NAME
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 22)
        canvas.drawString(30, 795, SHOP_NAME)

        canvas.setFont("Helvetica", 11)
        canvas.drawString(30, 778, f"GSTIN: {GST_NO}")

        canvas.setFont("Helvetica", 9)
        canvas.drawString(30, 765, SHOP_ADDRESS)

        # LOGO
        try:
            canvas.drawImage("logo.png", 480, 775, width=70, height=45)
        except:
            pass

        # WATERMARK
        canvas.saveState()
        canvas.setFont("Helvetica-Bold", 55)
        canvas.setFillColorRGB(0.92, 0.92, 0.92)
        canvas.translate(300, 420)
        canvas.rotate(45)
        canvas.drawCentredString(0, 0, SHOP_NAME)
        canvas.restoreState()

    # ---------------- CUSTOMER INFO ----------------
    elements.append(Paragraph(f"<b>Invoice No:</b> {inv}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Date:</b> {date}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Customer:</b> {entry_customer.get()}", styles["Normal"]))
    elements.append(Paragraph(f"<b>Mobile:</b> {entry_phone.get()}", styles["Normal"]))
    elements.append(Spacer(1, 15))

    # ---------------- TABLE ----------------
    data = [["Item", "Qty", "Rate", "Amount"]]

    for i in tree.get_children():
        v = tree.item(i)["values"]
        data.append([v[0], v[1], f"{v[2]}", f"{v[3]}"])

    # 🔥 ADD EMPTY SPACE ROWS (push total down)
    for _ in range(6):
        data.append(["", "", "", ""])

    # 🔥 TOTAL SECTION (BOTTOM RIGHT)
    data.append(["", "", "Subtotal", f"{subtotal:.2f}"])
    data.append(["", "", "GST (5%)", f"{gst:.2f}"])
    data.append(["", "", "Discount", f"-{discount:.2f}"])
    data.append(["", "", "Grand Total", f"{total:.2f}"])

    table = Table(data, colWidths=[220, 80, 120, 120])

    table.setStyle(TableStyle([
        # GRID
        ("GRID", (0,0), (-1,-1), 0.5, colors.grey),

        # HEADER STYLE
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),

        # SPACING 🔥
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 6),

        # ALIGNMENT
        ("ALIGN", (1,1), (-1,-1), "CENTER"),
        ("ALIGN", (2,1), (-1,-1), "RIGHT"),

        # TOTAL STYLE
        ("FONTNAME", (2,-1), (-1,-1), "Helvetica-Bold"),
        ("BACKGROUND", (2,-1), (-1,-1), colors.lightgrey),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 25))

    # ---------------- FOOTER ----------------
    elements.append(Paragraph(
        "<para align=center><font size=11>Thank You! Visit Again 🙏</font></para>",
        styles["Normal"]
    ))

    # ---------------- BUILD ----------------
    doc.build(elements, onFirstPage=draw_design, onLaterPages=draw_design)

    return filename
# ---------------- GENERATE ----------------
def generate():
    if not tree.get_children():
        messagebox.showwarning("Warning", "Add items first!")
        return

    inv, date, subtotal, gst, discount, total = build_invoice()

    filename = save_pdf(inv, date, subtotal, gst, discount, total)

    os.startfile(filename)  # auto open

# ---------------- PRINT ----------------
def do_print():
    try:
        files = [f for f in os.listdir() if f.startswith("Invoice_")]
        latest = max(files, key=os.path.getctime)
        os.startfile(latest, "print")
    except:
        messagebox.showerror("Error", "No invoice found")

# ---------------- UI ----------------
root = tk.Tk()
root.title("Arihant Sarees Billing")
root.geometry("1000x700")

# HEADER
header = tk.Frame(root, bg="#800000")
header.pack(fill="x")

tk.Label(header, text=SHOP_NAME, bg="#800000", fg="white",
         font=("Arial", 25, "bold")).pack(side="left", padx=20)

# LOGO (WORKING FIX)
try:
    img = Image.open("logo.png")  
    img = img.resize((80, 80))
    logo_img = ImageTk.PhotoImage(img)

    logo_label = tk.Label(header, image=logo_img, bg="#800000")
    logo_label.image = logo_img
    logo_label.pack(side="right", padx=20)
except:
    print("Logo not found")

# CUSTOMER
frame1 = tk.Frame(root)
frame1.pack(pady=10)

tk.Label(frame1, text="Customer Name").grid(row=0, column=0)
entry_customer = tk.Entry(frame1)
entry_customer.grid(row=0, column=1)

tk.Label(frame1, text="Mobile").grid(row=1, column=0)
entry_phone = tk.Entry(frame1)
entry_phone.grid(row=1, column=1)

# ITEMS
frame2 = tk.Frame(root)
frame2.pack()

entry_product = ttk.Combobox(frame2, values=PRODUCT_LIST, state="readonly")
entry_product.set("Select Item")
entry_product.grid(row=0, column=0)

entry_qty = tk.Entry(frame2, width=10)
entry_qty.grid(row=0, column=1)

entry_price = tk.Entry(frame2, width=10)
entry_price.grid(row=0, column=2)

tk.Button(frame2, text="Add", command=add_item).grid(row=0, column=3)
tk.Button(frame2, text="Edit", command=edit_item).grid(row=0, column=4)
tk.Button(frame2, text="Delete", command=delete_item).grid(row=0, column=5)

# TABLE
tree = ttk.Treeview(root, columns=("Item","Qty","Price","Total"), show="headings")
for c in ("Item","Qty","Price","Total"):
    tree.heading(c, text=c)
tree.pack()

# TOTAL
lbl_subtotal = tk.Label(root, text="Subtotal: Rs.0")
lbl_subtotal.pack()

lbl_gst = tk.Label(root, text="GST: Rs.0")
lbl_gst.pack()

lbl_discount = tk.Label(root, text="Discount: Rs.0")
lbl_discount.pack()

lbl_total = tk.Label(root, text="Grand Total: Rs.0", fg="green")
lbl_total.pack()

entry_discount = tk.Entry(root)
entry_discount.pack()
entry_discount.bind("<KeyRelease>", lambda e: update_total())

# BUTTONS
tk.Button(root, text="Generate Invoice", command=generate, bg="#800000", fg="white").pack(pady=5)
tk.Button(root, text="Print", command=do_print).pack()

root.mainloop()
