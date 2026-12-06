# cnit381-final

Team-members - Tyler Mohr, Aiden Brown

This repository automates a five-device Cisco IOS XE pod (three ISR 4331 routers and two Catalyst 3650 switches). Ansible verifies access, configures base settings, EIGRP, VLANs/trunks, NTP/logging, and backups. A Python RESTCONF script reads switch interface data. A Dockerized generator validates network intent and renders configs, while GitHub Actions validates every push and pull request.

Refer to the networkTopology file for an example topology and the initialConfigs file for the initial SSH configurations for each device.

Run these commands before using ansible playbook commands.

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ansible-galaxy collection install ansible.netcommon cisco.ios
export NETWORK_USER='cisco'
export NETWORK_PASSWORD='cisco'
export ENABLE_PASSWORD='cisco'

Verify connectivity.
ansible-playbook playbooks/1_verify_connectivity.yml

Configure hostnames, banners, management loopbacks/SVIs, and routed links.
ansible-playbook playbooks/2_base_config.yml

Configure EIGRP AS 100 and three loopbacks per router.
ansible-playbook playbooks/3_eigrp_config.yml

Create VLANs 20/30/100 and configure switch trunks.
ansible-playbook playbooks/4_vlan_config.yml

Configure NTP 216.239.35.0 and logging buffer 16384
ansible-playbook playbooks/5_services_config.yml

Save each running config in backups/.
ansible-playbook playbooks/6_backup_config.yml
