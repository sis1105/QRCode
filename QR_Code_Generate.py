
import qrcode
from tkinter import *
from tkinter import filedialog, messagebox


def generate_qr():
    data = entry_data.get().strip()

    if not data:
        messagebox.showwarning("Warning", "Please enter text or URL!")
        return

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")],
        initialfile="My_QR_Code.png"
    )

    if file_path:
        img.save(file_path)
        messagebox.showinfo(
            "Success",
            "QR Code Generated Successfully!"
        )


# Main Window
root = Tk()
root.title("QR Code Generator")
root.geometry("450x300")
root.resizable(False, False)
root.configure(bg="#eaf2f8")

# Heading
heading = Label(
    root,
    text="QR CODE GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
heading.pack(pady=25)

# Input Label
label = Label(
    root,
    text="Enter Text or Website URL:",
    font=("Arial", 12),
    bg="#eaf2f8"
)
label.pack(pady=5)

# Input Box
entry_data = Entry(
    root,
    width=40,
    font=("Arial", 12)
)
entry_data.pack(pady=10)

# Generate Button
generate_button = Button(
    root,
    text="Generate QR Code",
    font=("Arial", 12, "bold"),
    bg="#2874a6",
    fg="white",
    command=generate_qr
)
generate_button.pack(pady=20)

# Footer
footer = Label(
    root,
    text="Created using Python",
    font=("Arial", 10),
    bg="#eaf2f8",
    fg="gray"
)
footer.pack(pady=10)

root.mainloop()
