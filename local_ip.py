#!/usr/bin/env python3
"""
Application simple qui affiche les adresses IP locales dans une fenêtre
Compatible Windows et Linux - Ne nécessite pas de droits administrateur
"""

import socket
import psutil
import tkinter as tk
from tkinter import ttk
import threading
import time


def get_local_ips():
    """Récupère toutes les adresses IP locales"""
    ip_info = []

    # Récupérer toutes les interfaces réseau
    for interface_name, interface_addresses in psutil.net_if_addrs().items():
        for address in interface_addresses:
            # Filtrer uniquement les adresses IPv4 (AF_INET)
            if address.family == socket.AF_INET:
                # Ignorer l'adresse loopback
                if address.address != '127.0.0.1':
                    ip_info.append({
                        'interface': interface_name,
                        'ip': address.address
                    })

    return ip_info


class IPDisplayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Adresses IP Locales")
        self.root.geometry("650x550")
        self.root.resizable(True, True)

        # Configuration des couleurs
        self.bg_color = "#FFFFFF"
        self.header_bg = "#4A90E2"
        self.header_fg = "#FFFFFF"
        self.button_bg = "#5CA3F5"
        self.button_hover = "#4A90E2"

        # Configurer le fond de la fenêtre
        self.root.configure(bg=self.bg_color)

        # Configuration du style
        style = ttk.Style()
        style.theme_use('clam')

        # Style pour le frame principal
        style.configure('Main.TFrame', background=self.bg_color)

        # Style pour les labels
        style.configure('Title.TLabel',
                       background=self.header_bg,
                       foreground=self.header_fg,
                       font=('Segoe UI', 18, 'bold'),
                       padding=15)
        style.configure('Info.TLabel',
                       background=self.bg_color,
                       foreground="#666666",
                       font=('Segoe UI', 9))

        # Style pour le Treeview
        style.configure('Custom.Treeview',
                       background='white',
                       foreground='black',
                       fieldbackground='white',
                       font=('Segoe UI', 10))
        style.configure('Custom.Treeview.Heading',
                       background='#E8F4FD',
                       foreground='#2C5F8D',
                       font=('Segoe UI', 10, 'bold'),
                       padding=8)
        style.map('Custom.Treeview',
                 background=[('selected', '#D0E8F7')])

        # Frame principal
        main_frame = ttk.Frame(root, padding="0", style='Main.TFrame')
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # En-tête avec titre
        header_frame = ttk.Label(
            main_frame,
            text="Adresses IP Locales",
            style='Title.TLabel'
        )
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 0))

        # Frame pour le contenu avec padding
        content_frame = ttk.Frame(main_frame, style='Main.TFrame', padding="20")
        content_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Frame pour le tableau
        tree_frame = tk.Frame(content_frame, bg=self.bg_color)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Treeview pour afficher les IPs
        self.tree = ttk.Treeview(
            tree_frame,
            columns=('Interface', 'Adresse IP'),
            show='headings',
            yscrollcommand=scrollbar.set,
            height=12,
            style='Custom.Treeview'
        )
        self.tree.heading('Interface', text='Interface Réseau')
        self.tree.heading('Adresse IP', text='Adresse IP')
        self.tree.column('Interface', width=250)
        self.tree.column('Adresse IP', width=300)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)

        # Label pour le dernier rafraîchissement
        self.refresh_label = ttk.Label(
            content_frame,
            text="",
            style='Info.TLabel'
        )
        self.refresh_label.pack(pady=(15, 10))

        # Boutons (utilisation de tk.Button au lieu de ttk.Button pour meilleure compatibilité)
        button_frame = tk.Frame(content_frame, bg=self.bg_color)
        button_frame.pack(pady=(5, 0))

        button_style = {
            'font': ('Segoe UI', 11),
            'bg': '#5CA3F5',
            'fg': 'white',
            'activebackground': '#4A90E2',
            'activeforeground': 'white',
            'relief': tk.RAISED,
            'cursor': 'hand2',
            'borderwidth': 1,
            'highlightthickness': 0
        }

        self.refresh_button = tk.Button(
            button_frame,
            text="Actualiser",
            command=self.refresh_ips,
            **button_style
        )
        self.refresh_button.pack(side=tk.LEFT, padx=5, pady=5, ipady=10, ipadx=15)

        self.copy_button = tk.Button(
            button_frame,
            text="Copier sélection",
            command=self.copy_selection,
            **button_style
        )
        self.copy_button.pack(side=tk.LEFT, padx=5, pady=5, ipady=10, ipadx=15)

        self.copy_all_button = tk.Button(
            button_frame,
            text="Copier tout",
            command=self.copy_all,
            **button_style
        )
        self.copy_all_button.pack(side=tk.LEFT, padx=5, pady=5, ipady=10, ipadx=15)

        self.quit_button = tk.Button(
            button_frame,
            text="Quitter",
            command=self.root.quit,
            **button_style
        )
        self.quit_button.pack(side=tk.LEFT, padx=5, pady=5, ipady=10, ipadx=15)

        # Configuration de la grille pour redimensionnement
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Charger les IPs au démarrage
        self.refresh_ips()

        # Auto-refresh toutes les 10 secondes
        self.auto_refresh_enabled = True
        self.start_auto_refresh()

    def refresh_ips(self):
        """Rafraîchit la liste des adresses IP"""
        # Effacer le contenu actuel
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Récupérer et afficher les nouvelles IPs
        ips = get_local_ips()
        for ip_info in ips:
            self.tree.insert('', tk.END, values=(ip_info['interface'], ip_info['ip']))

        # Mettre à jour le label de rafraîchissement
        current_time = time.strftime("%H:%M:%S")
        self.refresh_label.config(
            text=f"Dernière mise à jour : {current_time} | {len(ips)} interface(s) trouvée(s)"
        )

    def copy_selection(self):
        """Copie la sélection dans le presse-papiers"""
        selection = self.tree.selection()
        if selection:
            lines = []
            for item_id in selection:
                item = self.tree.item(item_id)
                values = item['values']
                lines.append(f"{values[0]}: {values[1]}")

            text_to_copy = "\n".join(lines)
            self.root.clipboard_clear()
            self.root.clipboard_append(text_to_copy)

            # Feedback visuel
            original_text = self.copy_button['text']
            count = len(selection)
            self.copy_button['text'] = f"Copie! ({count})"
            self.root.after(1500, lambda: self.copy_button.config(text=original_text))

    def copy_all(self):
        """Copie toutes les adresses IP dans le presse-papiers"""
        lines = []
        for item_id in self.tree.get_children():
            item = self.tree.item(item_id)
            values = item['values']
            lines.append(f"{values[0]}: {values[1]}")

        if lines:
            text_to_copy = "\n".join(lines)
            self.root.clipboard_clear()
            self.root.clipboard_append(text_to_copy)

            # Feedback visuel
            original_text = self.copy_all_button['text']
            count = len(lines)
            self.copy_all_button['text'] = f"Copie! ({count})"
            self.root.after(1500, lambda: self.copy_all_button.config(text=original_text))

    def start_auto_refresh(self):
        """Démarre le rafraîchissement automatique"""
        def auto_refresh_worker():
            while self.auto_refresh_enabled:
                time.sleep(10)
                if self.auto_refresh_enabled:
                    self.root.after(0, self.refresh_ips)

        thread = threading.Thread(target=auto_refresh_worker, daemon=True)
        thread.start()

    def on_closing(self):
        """Appelé lors de la fermeture de la fenêtre"""
        self.auto_refresh_enabled = False
        self.root.quit()


def main():
    root = tk.Tk()
    app = IPDisplayApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    print("Lancement de l'application Adresses IP Locales...")
    main()
