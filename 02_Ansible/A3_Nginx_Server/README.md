# A3 – Nginx Webserver (Ansible)

## Doel
In dit experiment wordt met **Ansible** automatisch een **Nginx webserver** geïnstalleerd en gestart op de lokale VM.

## Gebruikte tools
- Ansible
- Nginx
- Linux (Ubuntu VM)
- Visual Studio Code (terminal)

## Bestanden
- `install_nginx.yaml` – Ansible playbook voor installatie en configuratie van Nginx
- `ansible.cfg` – Ansible configuratie
- `hosts` – Inventory met localhost

## Uitvoering
Het playbook werd uitgevoerd met:

```bash
ansible-playbook install_nginx.yaml
