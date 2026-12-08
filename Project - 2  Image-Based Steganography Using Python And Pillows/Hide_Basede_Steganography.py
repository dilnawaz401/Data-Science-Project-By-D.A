from tkinter import *
from tkinter import filedialog, messagebox
from PIL import ImageTk, Image
import os


class hide:

    art = """
       IMAGE
    STEGANOGRAPHY
    """

    art2 = "DATA HIDING IN IMAGE"

    def __init__(self):
        self.root = None

        self.output_image_size = 0
        self.o_image_w = 0
        self.o_image_h = 0

        self.d_image_size = 0
        self.d_image_w = 0
        self.d_image_h = 0

        self.original_image_size = 0
        self.selected_image = None
        self.preview_image = None

    # ---------------- MAIN WINDOW ----------------

    def main(self, root):

        self.root = root

        root.title("Image Steganography")
        root.geometry("500x600")
        root.resizable(width=False, height=False)

        f = Frame(root)
        f.pack(fill=BOTH, expand=True)

        title = Label(f, text="Image Steganography")
        title.config(font=("courier", 25, "bold"))
        title.grid(pady=25)

        b_encode = Button(
            f,
            text="Encode",
            padx=14,
            command=lambda: self.frame1_encode(f)
        )
        b_encode.config(font=("courier", 14))
        b_encode.grid(pady=12)

        b_decode = Button(
            f,
            text="Decode",
            padx=14,
            command=lambda: self.frame1_decode(f)
        )
        b_decode.config(font=("courier", 14))
        b_decode.grid(pady=12)

        ascii_art = Label(f, text=self.art)
        ascii_art.config(font=("courier", 22))
        ascii_art.grid(pady=20)

        ascii_art2 = Label(f, text=self.art2)
        ascii_art2.config(font=("courier", 12, "bold"))
        ascii_art2.grid(pady=10)

    # ---------------- HOME / BACK ----------------

    def home(self, frame):

        frame.destroy()
        self.main(self.root)

    # ---------------- ENCODE SCREEN 1 ----------------

    def frame1_encode(self, f):

        f.destroy()

        f2 = Frame(self.root)
        f2.pack(fill=BOTH, expand=True)

        label_art = Label(f2, text="ENCODE")
        label_art.config(font=("courier", 30))
        label_art.grid(row=0, pady=50)

        label = Label(
            f2,
            text="Select Image in which text is to be hidden:"
        )
        label.config(font=("courier", 14))
        label.grid(pady=10)

        browse_button = Button(
            f2,
            text="Select",
            command=lambda: self.frame2_encode(f2)
        )
        browse_button.config(font=("courier", 18))
        browse_button.grid()

        back_button = Button(
            f2,
            text="Cancel",
            command=lambda: self.home(f2)
        )
        back_button.config(font=("courier", 18))
        back_button.grid(pady=15)

    # ---------------- ENCODE SCREEN 2 ----------------

    def frame2_encode(self, f2):

        myfile = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp"),
                ("All files", "*.*")
            ]
        )

        if not myfile:
            return

        try:

            myimg = Image.open(myfile).convert("RGB")

            self.selected_image = myimg.copy()

            self.o_image_w, self.o_image_h = myimg.size
            self.original_image_size = os.path.getsize(myfile)

            f2.destroy()

            d_f3 = Frame(self.root)
            d_f3.pack(fill=BOTH, expand=True)

            myimage = myimg.copy()
            myimage.thumbnail((300, 200))

            img = ImageTk.PhotoImage(myimage)
            self.preview_image = img

            label = Label(d_f3, text="Selected Image:")
            label.config(font=("courier", 18))
            label.grid(pady=5)

            panel = Label(d_f3, image=img)
            panel.image = img
            panel.grid(pady=5)

            label2 = Label(
                d_f3,
                text="Enter the data to be hidden:"
            )
            label2.config(font=("courier", 15))
            label2.grid(pady=10)

            text_area = Text(
                d_f3,
                width=45,
                height=8
            )
            text_area.grid(pady=5)

            encode_button = Button(
                d_f3,
                text="Encode",
                command=lambda: self.enc_fun(text_area, myimg)
            )
            encode_button.config(font=("courier", 16))
            encode_button.grid(pady=10)

            back_button = Button(
                d_f3,
                text="Cancel",
                command=lambda: self.home(d_f3)
            )
            back_button.config(font=("courier", 14))
            back_button.grid(pady=5)

        except Exception as e:

            messagebox.showerror("Error", str(e))
            self.home(f2)

    # ---------------- ENCODING FUNCTION ----------------

    def enc_fun(self, text_area, myimg):

        data = text_area.get("1.0", "end-1c")

        if len(data) == 0:

            messagebox.showinfo(
                "Alert",
                "Kindly enter text in TextBox"
            )
            return

        try:

            # Convert message into UTF-8 bytes
            encoded_data = data.encode("utf-8")

            # Each byte requires three pixels
            capacity = (myimg.width * myimg.height) // 3

            if len(encoded_data) > capacity:

                messagebox.showerror(
                    "Error",
                    f"Message too large!\n"
                    f"Maximum capacity: {capacity} bytes"
                )
                return

            newimg = myimg.copy()

            self.encode_enc(newimg, encoded_data)

            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[
                    ("PNG Image", "*.png")
                ],
                title="Save Encoded Image"
            )

            if not save_path:
                return

            # Save as PNG to preserve pixel values
            newimg.save(save_path, format="PNG")

            self.output_image_size = os.path.getsize(save_path)

            self.o_image_w, self.o_image_h = newimg.size

            messagebox.showinfo(
                "Success",
                "Text successfully hidden in the image!\n\n"
                f"Saved at:\n{save_path}"
            )

        except Exception as e:

            messagebox.showerror("Error", str(e))

    # ---------------- DECODE SCREEN 1 ----------------

    def frame1_decode(self, f):

        f.destroy()

        d_f2 = Frame(self.root)
        d_f2.pack(fill=BOTH, expand=True)

        label_art = Label(d_f2, text="DECODE")
        label_art.config(font=("courier", 30))
        label_art.grid(row=0, pady=50)

        label = Label(
            d_f2,
            text="Select Image with Hidden text:"
        )
        label.config(font=("courier", 18))
        label.grid()

        browse_button = Button(
            d_f2,
            text="Select",
            command=lambda: self.frame2_decode(d_f2)
        )
        browse_button.config(font=("courier", 18))
        browse_button.grid()

        back_button = Button(
            d_f2,
            text="Cancel",
            command=lambda: self.home(d_f2)
        )
        back_button.config(font=("courier", 18))
        back_button.grid(pady=15)

    # ---------------- DECODE SCREEN 2 ----------------

    def frame2_decode(self, d_f2):

        myfile = filedialog.askopenfilename(
            filetypes=[
                ("PNG Image", "*.png"),
                ("All files", "*.*")
            ]
        )

        if not myfile:
            return

        try:

            myimg = Image.open(myfile).convert("RGB")

            self.d_image_w, self.d_image_h = myimg.size
            self.d_image_size = os.path.getsize(myfile)

            hidden_data = self.decode(myimg)

            d_f2.destroy()

            d_f3 = Frame(self.root)
            d_f3.pack(fill=BOTH, expand=True)

            myimage = myimg.copy()
            myimage.thumbnail((300, 200))

            img = ImageTk.PhotoImage(myimage)

            label = Label(
                d_f3,
                text="Selected Image:"
            )
            label.config(font=("courier", 18))
            label.grid(pady=5)

            panel = Label(d_f3, image=img)
            panel.image = img
            panel.grid(pady=5)

            label2 = Label(
                d_f3,
                text="Hidden data is:"
            )
            label2.config(font=("courier", 18))
            label2.grid(pady=10)

            text_area = Text(
                d_f3,
                width=50,
                height=8
            )
            text_area.insert(INSERT, hidden_data)
            text_area.grid()

            back_button = Button(
                d_f3,
                text="Cancel",
                command=lambda: self.home(d_f3)
            )
            back_button.config(font=("courier", 18))
            back_button.grid(pady=15)

            show_info = Button(
                d_f3,
                text="More Info",
                command=self.info
            )
            show_info.config(font=("courier", 11))
            show_info.grid()

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Unable to decode image:\n{str(e)}"
            )

    # ---------------- DECODE FUNCTION ----------------

    def decode(self, image):

        data = bytearray()
        imgdata = iter(image.getdata())

        found_end = False

        while True:

            try:

                pixels = (
                    list(next(imgdata)[:3]) +
                    list(next(imgdata)[:3]) +
                    list(next(imgdata)[:3])
                )

            except StopIteration:
                break

            binstr = ""

            # Extract first eight bits
            for value in pixels[:8]:

                if value % 2 == 0:
                    binstr += "0"
                else:
                    binstr += "1"

            data.append(int(binstr, 2))

            # Ninth channel identifies last byte
            if pixels[-1] % 2 != 0:

                found_end = True
                break

        if not found_end:

            raise ValueError(
                "End marker not found. "
                "This may not be a valid encoded image."
            )

        return data.decode("utf-8", errors="replace")

    # ---------------- IMAGE INFORMATION ----------------

    def info(self):

        try:

            info_text = (
                "Original image:\n"
                f"Width: {self.o_image_w}\n"
                f"Height: {self.o_image_h}\n"
                f"Size: {self.original_image_size / 1000000:.3f} MB\n\n"

                "Encoded image:\n"
                f"Size: {self.output_image_size / 1000000:.3f} MB\n\n"

                "Decoded image:\n"
                f"Width: {self.d_image_w}\n"
                f"Height: {self.d_image_h}\n"
                f"Size: {self.d_image_size / 1000000:.3f} MB"
            )

            messagebox.showinfo("Info", info_text)

        except Exception:

            messagebox.showinfo(
                "Info",
                "Unable to get the information"
            )

    # ---------------- CONVERT TEXT TO BINARY ----------------

    def genData(self, data):

        newd = []

        for i in data:

            newd.append(format(i, "08b"))

        return newd

    # ---------------- MODIFY IMAGE PIXELS ----------------

    def modPix(self, pix, data):

        datalist = self.genData(data)

        lendata = len(datalist)
        indata = iter(pix)

        for i in range(lendata):

            try:

                pix = (
                    list(next(indata)[:3]) +
                    list(next(indata)[:3]) +
                    list(next(indata)[:3])
                )

            except StopIteration:

                raise ValueError(
                    "Image does not have enough pixels"
                )

            # Modify first eight channels
            for j in range(8):

                if datalist[i][j] == "0":

                    if pix[j] % 2 != 0:
                        pix[j] -= 1

                elif datalist[i][j] == "1":

                    if pix[j] % 2 == 0:

                        if pix[j] == 0:
                            pix[j] = 1
                        else:
                            pix[j] -= 1

            # Ninth channel stores end marker
            if i == lendata - 1:

                # Last byte: make channel odd
                if pix[-1] % 2 == 0:

                    if pix[-1] == 0:
                        pix[-1] = 1
                    else:
                        pix[-1] -= 1

            else:

                # Other bytes: make channel even
                if pix[-1] % 2 != 0:
                    pix[-1] -= 1

            pix = tuple(pix)

            yield pix[0:3]
            yield pix[3:6]
            yield pix[6:9]

    # ---------------- ENCODE IMAGE ----------------

    def encode_enc(self, newimg, data):

        width = newimg.size[0]

        x, y = 0, 0

        for pixel in self.modPix(newimg.getdata(), data):

            newimg.putpixel((x, y), pixel)

            if x == width - 1:

                x = 0
                y += 1

            else:

                x += 1


# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":

    root = Tk()

    app = hide()

    app.main(root)

    root.mainloop()