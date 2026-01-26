# A1 – Lab 7.4.8: Ansible Apache Installation

## Doel
Dit lab demonstreert het gebruik van Ansible om automatisch een Apache webserver te installeren en te beheren.

## Inhoud
- ansible.cfg: basisconfiguratie
- hosts: inventory met localhost
- install_apache_playbook.yaml: installatie van Apache
- install_apache_options_playbook.yaml: installatie + servicebeheer
- test_apache_playbook.yaml: controle van Apache service

## Uitvoering
```bash
ansible-playbook install_apache_playbook.yaml
ansible-playbook install_apache_options_playbook.yaml
ansible-playbook test_apache_playbook.yaml
