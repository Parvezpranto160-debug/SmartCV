
import tkinter as tk
from tkinter import ttk, messagebox
from backend import generate_cv

BG = "#eef2f7"
NAVY = "#172554"
BLUE = "#2563eb"
WHITE = "#ffffff"
TEXT = "#1e293b"

root = tk.Tk()
root.title("SmartCV - Professional CV Builder")
root.geometry("1250x750")
root.configure(bg=BG)

education_rows = []

# ---------- Header ----------
header = tk.Frame(root, bg=NAVY, height=70)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header, text="SmartCV",
    font=("Segoe UI", 24, "bold"),
    bg=NAVY, fg=WHITE
).pack(side="left", padx=25, pady=12)

tk.Label(
    header, text="Build Your Professional Resume",
    font=("Segoe UI", 11),
    bg=NAVY, fg="#cbd5e1"
).pack(side="right", padx=25)

# ---------- Main Layout ----------
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=15, pady=15)

left = tk.Frame(main, bg=WHITE, width=560)
left.pack(side="left", fill="both", expand=True, padx=(0, 10))
left.pack_propagate(False)

right = tk.Frame(main, bg=WHITE, width=560)
right.pack(side="right", fill="both", expand=True)
right.pack_propagate(False)

# ---------- Scrollable Form ----------
canvas = tk.Canvas(left, bg=WHITE, highlightthickness=0)
scrollbar = ttk.Scrollbar(left, orient="vertical", command=canvas.yview)
form = tk.Frame(canvas, bg=WHITE)

form.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=form, anchor="nw", width=525)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

entries = {}
text_boxes = {}

def heading(parent, title):
    tk.Label(
        parent, text=title,
        font=("Segoe UI", 15, "bold"),
        bg=WHITE, fg=NAVY
    ).pack(anchor="w", padx=20, pady=(18, 8))

def entry_field(parent, label, key):
    tk.Label(
        parent, text=label,
        font=("Segoe UI", 10, "bold"),
        bg=WHITE, fg=TEXT
    ).pack(anchor="w", padx=20, pady=(7, 2))

    e = tk.Entry(
        parent, font=("Segoe UI", 10),
        relief="solid", bd=1
    )
    e.pack(fill="x", padx=20, ipady=7)
    entries[key] = e

def text_field(parent, label, key):
    tk.Label(
        parent, text=label,
        font=("Segoe UI", 10, "bold"),
        bg=WHITE, fg=TEXT
    ).pack(anchor="w", padx=20, pady=(7, 2))

    t = tk.Text(
        parent, height=3,
        font=("Segoe UI", 10),
        relief="solid", bd=1
    )
    t.pack(fill="x", padx=20)
    text_boxes[key] = t

# ---------- Personal Information ----------
heading(form, "01. Personal Information")

entry_field(form, "Full Name", "name")
entry_field(form, "Email Address", "email")
entry_field(form, "Phone Number", "phone")
entry_field(form, "Address", "address")
entry_field(form, "Date of Birth", "dob")
entry_field(form, "LinkedIn / Portfolio", "linkedin")

# ---------- About ----------
heading(form, "02. About Me")
text_field(form, "Career Objective / About Me", "about")

# ---------- Dynamic Education ----------
heading(form, "03. Education")

education_container = tk.Frame(form, bg=WHITE)
education_container.pack(fill="x", padx=15)

def add_education():
    card = tk.Frame(
        education_container,
        bg="#f1f5f9",
        highlightbackground="#cbd5e1",
        highlightthickness=1
    )
    card.pack(fill="x", pady=7)

    row = {}

    top = tk.Frame(card, bg="#f1f5f9")
    top.pack(fill="x", padx=10, pady=8)

    tk.Label(
        top, text="Qualification",
        bg="#f1f5f9", fg=NAVY,
        font=("Segoe UI", 10, "bold")
    ).pack(side="left")

    degree = ttk.Combobox(
        top,
        values=[
            "SSC / Equivalent",
            "HSC / Equivalent",
            "Diploma",
            "Bachelor / Honours",
            "Masters",
            "PhD",
            "Other"
        ],
        state="readonly",
        width=22
    )
    degree.set("SSC / Equivalent")
    degree.pack(side="left", padx=10)
    row["degree"] = degree

    def make_input(label, key):
        tk.Label(
            card, text=label,
            bg="#f1f5f9", fg=TEXT,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=12, pady=(4, 1))

        e = tk.Entry(card, font=("Segoe UI", 10), relief="solid", bd=1)
        e.pack(fill="x", padx=12, ipady=5)
        row[key] = e

    make_input("Institution Name", "institution")
    make_input("Board / Group / Subject", "subject")
    make_input("Passing Year / Session", "year")
    make_input("GPA / CGPA / Result", "result")

    def remove():
        education_rows.remove(row)
        card.destroy()

    tk.Button(
        card, text="Remove Education",
        command=remove,
        bg="#fee2e2", fg="#b91c1c",
        relief="flat", cursor="hand2"
    ).pack(anchor="e", padx=12, pady=10)

    education_rows.append(row)

add_button = tk.Button(
    form,
    text="+ Add Education",
    command=add_education,
    bg=BLUE, fg=WHITE,
    font=("Segoe UI", 10, "bold"),
    relief="flat", cursor="hand2",
    padx=12, pady=8
)
add_button.pack(anchor="w", padx=20, pady=12)

# ---------- Other Sections ----------
heading(form, "04. Skills")
text_field(form, "Your Skills", "skills")

heading(form, "05. Experience")
text_field(form, "Work Experience / Internship", "experience")

heading(form, "06. Projects")
text_field(form, "Your Projects", "projects")

heading(form, "07. Certifications")
text_field(form, "Courses / Certifications", "certifications")

heading(form, "08. Languages")
text_field(form, "Languages You Know", "languages")

heading(form, "09. Achievements")
text_field(form, "Achievements / Awards", "achievements")

# ---------- Preview ----------
tk.Label(
    right, text="CV PREVIEW",
    font=("Segoe UI", 18, "bold"),
    bg=WHITE, fg=NAVY
).pack(anchor="w", padx=20, pady=15)

preview_frame = tk.Frame(right, bg="#f8fafc")
preview_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

preview_scroll = ttk.Scrollbar(preview_frame)
preview_scroll.pack(side="right", fill="y")

preview = tk.Text(
    preview_frame,
    font=("Segoe UI", 10),
    bg="#f8fafc",
    fg=TEXT,
    wrap="word",
    padx=18,
    pady=15,
    relief="flat",
    yscrollcommand=preview_scroll.set
)
preview.pack(fill="both", expand=True)
preview_scroll.config(command=preview.yview)

preview.tag_configure(
    "name",
    font=("Segoe UI", 22, "bold"),
    foreground=NAVY
)
preview.tag_configure(
    "heading",
    font=("Segoe UI", 12, "bold"),
    foreground=BLUE,
    spacing1=12,
    spacing3=5
)
preview.tag_configure(
    "normal",
    font=("Segoe UI", 10),
    foreground=TEXT
)

def get_text(key):
    return text_boxes[key].get("1.0", "end").strip()

def generate():
    data = {}

    for key, widget in entries.items():
        data[key] = widget.get().strip()

    for key in text_boxes:
        data[key] = get_text(key)

    data["education"] = []

    for row in education_rows:
        item = {
            "degree": row["degree"].get().strip(),
            "institution": row["institution"].get().strip(),
            "subject": row["subject"].get().strip(),
            "year": row["year"].get().strip(),
            "result": row["result"].get().strip()
        }

        if any([
            item["institution"],
            item["subject"],
            item["year"],
            item["result"]
        ]):
            data["education"].append(item)

    result = generate_cv(data)

    preview.delete("1.0", "end")

    preview.insert("end", result.get("name") or "Your Name", "name")
    preview.insert("end", "\n")

    contact = " | ".join(
        x for x in [
            result.get("email"),
            result.get("phone"),
            result.get("address")
        ] if x
    )

    if contact:
        preview.insert("end", contact + "\n", "normal")

    if result.get("linkedin"):
        preview.insert("end", result["linkedin"] + "\n", "normal")

    sections = [
        ("ABOUT ME", "about"),
        ("SKILLS", "skills"),
        ("EXPERIENCE", "experience"),
        ("PROJECTS", "projects"),
        ("CERTIFICATIONS", "certifications"),
        ("LANGUAGES", "languages"),
        ("ACHIEVEMENTS", "achievements")
    ]

    for title, key in sections:
        value = result.get(key, "")
        if value:
            preview.insert("end", "\n" + title + "\n", "heading")
            preview.insert("end", value + "\n", "normal")

    if result.get("education"):
        preview.insert("end", "\nEDUCATION\n", "heading")

        for item in result["education"]:
            preview.insert(
                "end",
                item["degree"] + "\n",
                "normal"
            )

            details = [
                item["institution"],
                item["subject"],
                item["year"],
                item["result"]
            ]

            details = [x for x in details if x]

            if details:
                preview.insert(
                    "end",
                    " | ".join(details) + "\n\n",
                    "normal"
                )

# ---------- Generate Button ----------
tk.Button(
    left,
    text="GENERATE MY CV",
    command=generate,
    bg=BLUE,
    fg=WHITE,
    font=("Segoe UI", 12, "bold"),
    relief="flat",
    cursor="hand2",
    pady=12
).pack(fill="x", padx=15, pady=12)

root.mainloop()
