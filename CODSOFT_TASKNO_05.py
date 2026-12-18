
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "contacts.json"


class ContactBook:

    def __init__(self, root):

        self.root = root
        self.root.title("Contact Book Application")
        self.root.geometry("1050x650")
        self.root.configure(bg="#f1f5f9")

        self.contacts = self.load_contacts()

        self.create_widgets()
        self.display_contacts()

    # ---------------- DATA STORAGE ----------------

    def load_contacts(self):

        if os.path.exists(FILE_NAME):

            try:
                with open(FILE_NAME, "r") as file:
                    return json.load(file)

            except (json.JSONDecodeError, OSError):
                messagebox.showerror(
                    "Error",
                    "Unable to load contacts."
                )

        return []

    def save_contacts(self):

        try:
            with open(FILE_NAME, "w") as file:
                json.dump(self.contacts, file, indent=4)

        except OSError:
            messagebox.showerror(
                "Error",
                "Unable to save contacts."
            )

    # ---------------- GUI DESIGN ----------------

    def create_widgets(self):

        heading = tk.Label(
            self.root,
            text="CONTACT BOOK",
            font=("Arial", 24, "bold"),
            bg="#f1f5f9",
            fg="#1e293b"
        )

        heading.pack(pady=20)

        # Main frame

        main_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        # Contact form

        form_frame = tk.LabelFrame(
            main_frame,
            text="Contact Information",
            font=("Arial", 13, "bold"),
            bg="white",
            padx=15,
            pady=15
        )

        form_frame.pack(
            side="left",
            fill="y",
            padx=10
        )

        self.entries = {}

        fields = ["Name", "Phone", "Email", "Address"]

        for index, field in enumerate(fields):

            tk.Label(
                form_frame,
                text=field,
                font=("Arial", 11),
                bg="white"
            ).grid(
                row=index,
                column=0,
                sticky="w",
                pady=12
            )

            entry = tk.Entry(
                form_frame,
                font=("Arial", 11),
                width=25
            )

            entry.grid(
                row=index,
                column=1,
                padx=10,
                pady=12
            )

            self.entries[field.lower()] = entry

        # Action buttons

        tk.Button(
            form_frame,
            text="Add Contact",
            width=20,
            bg="#2563eb",
            fg="white",
            command=self.add_contact
        ).grid(row=4, column=0, columnspan=2, pady=10)

        tk.Button(
            form_frame,
            text="Update Contact",
            width=20,
            bg="#f59e0b",
            fg="white",
            command=self.update_contact
        ).grid(row=5, column=0, columnspan=2, pady=5)

        tk.Button(
            form_frame,
            text="Delete Contact",
            width=20,
            bg="#dc2626",
            fg="white",
            command=self.delete_contact
        ).grid(row=6, column=0, columnspan=2, pady=5)

        tk.Button(
            form_frame,
            text="Clear Fields",
            width=20,
            bg="#64748b",
            fg="white",
            command=self.clear_fields
        ).grid(row=7, column=0, columnspan=2, pady=5)

        # Right side contact list

        list_frame = tk.LabelFrame(
            main_frame,
            text="Saved Contacts",
            font=("Arial", 13, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        list_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10
        )

        # Search bar

        search_frame = tk.Frame(
            list_frame,
            bg="white"
        )

        search_frame.pack(fill="x", pady=10)

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 11),
            width=30
        )

        self.search_entry.pack(
            side="left",
            padx=5
        )

        tk.Button(
            search_frame,
            text="Search",
            bg="#2563eb",
            fg="white",
            command=self.search_contact
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            bg="#64748b",
            fg="white",
            command=self.display_contacts
        ).pack(side="left", padx=5)

        # Contact table

        columns = ("Name", "Phone", "Email", "Address")

        self.contact_table = ttk.Treeview(
            list_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.contact_table.heading(
                column,
                text=column
            )

            self.contact_table.column(
                column,
                width=120,
                anchor="center"
            )

        self.contact_table.pack(
            fill="both",
            expand=True,
            pady=10
        )

        self.contact_table.bind(
            "<<TreeviewSelect>>",
            self.select_contact
        )

        self.status_label = tk.Label(
            self.root,
            text="Total Contacts: 0",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        )

        self.status_label.pack(pady=10)

    # ---------------- CLEAR INPUTS ----------------

    def clear_fields(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.contact_table.selection_remove(
            self.contact_table.selection()
        )

    # ---------------- ADD CONTACT ----------------

    def add_contact(self):

        name = self.entries["name"].get().strip()
        phone = self.entries["phone"].get().strip()
        email = self.entries["email"].get().strip()
        address = self.entries["address"].get().strip()

        if not name or not phone:

            messagebox.showwarning(
                "Warning",
                "Name and phone are required!"
            )
            return

        if any(c["phone"] == phone for c in self.contacts):

            messagebox.showwarning(
                "Warning",
                "Phone number already exists!"
            )
            return

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        self.contacts.append(contact)

        self.save_contacts()
        self.display_contacts()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Contact added successfully!"
        )

    # ---------------- DISPLAY CONTACTS ----------------

    def display_contacts(self):

        for item in self.contact_table.get_children():
            self.contact_table.delete(item)

        for contact in self.contacts:

            self.contact_table.insert(
                "",
                tk.END,
                iid=contact["phone"],
                values=(
                    contact["name"],
                    contact["phone"],
                    contact["email"],
                    contact["address"]
                )
            )

        self.status_label.config(
            text=f"Total Contacts: {len(self.contacts)}"
        )

    # ---------------- SELECT CONTACT ----------------

    def select_contact(self, event):

        selected = self.contact_table.selection()

        if not selected:
            return

        phone = selected[0]

        for contact in self.contacts:

            if contact["phone"] == phone:

                self.clear_entry_values()

                self.entries["name"].insert(
                    0, contact["name"]
                )

                self.entries["phone"].insert(
                    0, contact["phone"]
                )

                self.entries["email"].insert(
                    0, contact["email"]
                )

                self.entries["address"].insert(
                    0, contact["address"]
                )

                break

    def clear_entry_values(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

    # ---------------- SEARCH CONTACT ----------------

    def search_contact(self):

        query = self.search_entry.get().strip().lower()

        if not query:
            self.display_contacts()
            return

        for item in self.contact_table.get_children():
            self.contact_table.delete(item)

        for contact in self.contacts:

            if (
                query in contact["name"].lower()
                or query in contact["phone"].lower()
            ):

                self.contact_table.insert(
                    "",
                    tk.END,
                    iid=contact["phone"],
                    values=(
                        contact["name"],
                        contact["phone"],
                        contact["email"],
                        contact["address"]
                    )
                )

    # ---------------- UPDATE CONTACT ----------------

    def update_contact(self):

        selected = self.contact_table.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select a contact to update."
            )
            return

        old_phone = selected[0]

        name = self.entries["name"].get().strip()
        phone = self.entries["phone"].get().strip()
        email = self.entries["email"].get().strip()
        address = self.entries["address"].get().strip()

        if not name or not phone:

            messagebox.showwarning(
                "Warning",
                "Name and phone are required!"
            )
            return

        if any(
            c["phone"] == phone and c["phone"] != old_phone
            for c in self.contacts
        ):

            messagebox.showwarning(
                "Warning",
                "Phone number already exists!"
            )
            return

        for contact in self.contacts:

            if contact["phone"] == old_phone:

                contact["name"] = name
                contact["phone"] = phone
                contact["email"] = email
                contact["address"] = address

                break

        self.save_contacts()
        self.display_contacts()
        self.clear_fields()

        messagebox.showinfo(
            "Success",
            "Contact updated successfully!"
        )

    # ---------------- DELETE CONTACT ----------------

    def delete_contact(self):

        selected = self.contact_table.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select a contact to delete."
            )
            return

        phone = selected[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this contact?"
        )

        if confirm:

            self.contacts = [
                c for c in self.contacts
                if c["phone"] != phone
            ]

            self.save_contacts()
            self.display_contacts()
            self.clear_fields()

            messagebox.showinfo(
                "Success",
                "Contact deleted successfully!"
            )


# ---------------- MAIN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = ContactBook(root)

    root.mainloop()
