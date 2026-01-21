#!/usr/bin/env python3
"""
Application System Tray multi-plateforme pour afficher les adresses IP locales
Compatible Windows et Linux
"""

import socket
import psutil
from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw
import threading
import time


def get_local_ips():
    """Récupère toutes les adresses IP locales"""
    ip_addresses = []

    # Récupérer toutes les interfaces réseau
    for interface_name, interface_addresses in psutil.net_if_addrs().items():
        for address in interface_addresses:
            # Filtrer uniquement les adresses IPv4 (AF_INET)
            if address.family == socket.AF_INET:
                # Ignorer l'adresse loopback
                if address.address != '127.0.0.1':
                    ip_addresses.append(f"{interface_name}: {address.address}")

    # Si aucune adresse n'est trouvée, ajouter un message
    if not ip_addresses:
        ip_addresses.append("Aucune adresse IP locale trouvée")

    return ip_addresses


def create_icon_image():
    """Crée une icône simple pour le system tray"""
    # Créer une image 64x64 avec un fond transparent
    width = 64
    height = 64
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # Dessiner un cercle bleu avec une bordure
    padding = 8
    draw.ellipse([padding, padding, width - padding, height - padding],
                 fill=(30, 144, 255, 255), outline=(0, 100, 200, 255), width=3)

    # Dessiner les lettres "IP" au centre
    text = "IP"
    # Approximation de la taille du texte
    text_bbox = draw.textbbox((0, 0), text)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]

    # Centrer le texte (approximation)
    text_x = (width - text_width) // 2 - 5
    text_y = (height - text_height) // 2 - 10

    draw.text((text_x, text_y), text, fill=(255, 255, 255, 255))

    return image


def get_tooltip_text():
    """Génère le texte du tooltip avec toutes les IPs"""
    ips = get_local_ips()
    return "Adresses IP locales:\n" + "\n".join(ips)


def update_tooltip(icon):
    """Met à jour le tooltip périodiquement"""
    while icon.visible:
        icon.title = get_tooltip_text()
        time.sleep(5)  # Mettre à jour toutes les 5 secondes


def on_quit(icon, _):
    """Fonction appelée lors de la fermeture"""
    icon.visible = False
    icon.stop()


def on_refresh(icon, _):
    """Rafraîchit le menu avec les nouvelles adresses IP"""
    icon.menu = create_menu()
    icon.update_menu()


def create_menu():
    """Crée le menu dynamique avec les adresses IP"""
    ips = get_local_ips()

    # Créer les items de menu pour chaque IP (non cliquables)
    ip_items = [MenuItem(ip, lambda *_: None, enabled=False) for ip in ips]

    # Ajouter un séparateur et les options
    menu_items = ip_items + [
        Menu.SEPARATOR,
        MenuItem("Actualiser", on_refresh),
        MenuItem("Quitter", on_quit)
    ]

    return Menu(*menu_items)


def setup_tray_icon():
    """Configure et lance l'icône dans le system tray"""
    # Créer l'icône
    icon_image = create_icon_image()

    # Créer le menu initial
    initial_menu = create_menu()

    # Créer l'icône du system tray avec le menu
    icon = Icon(
        name="Local IP Display",
        icon=icon_image,
        title=get_tooltip_text(),
        menu=initial_menu
    )

    # Démarrer un thread pour mettre à jour le tooltip
    update_thread = threading.Thread(target=update_tooltip, args=(icon,), daemon=True)
    update_thread.start()

    # Lancer l'application
    icon.run()


if __name__ == "__main__":
    print("Lancement de l'application Local IP Tray...")
    print("L'icône devrait apparaître dans la zone de notification.")
    print("\nVos adresses IP actuelles :")
    for ip in get_local_ips():
        print(f"  - {ip}")
    print("\nSur Linux : cliquez (gauche ou droit) sur l'icône pour ouvrir le menu.")
    print("Sur Windows : passez le curseur sur l'icône ou faites un clic droit.")
    setup_tray_icon()
