# Day 17 -- Ansible Network Modules

## Objective

Use Ansible network modules to collect information from multiple
FRRouting routers and generate separate network reports for R1 and R2.

The playbook executes CLI commands using
`ansible.netcommon.cli_command`, processes command output with loops and
registered variables, and uses a Jinja2 template to generate reports on
the Ansible control node. Report generation is validated using the
`stat` and `assert` modules.

## Lab Environment

  Component          Details
  ------------------ -----------------
  Host OS            Arch Linux
  Network emulator   Containerlab
  Routing software   FRRouting (FRR)
  Routers            R1, R2
  Automation tool    Ansible
  Connection         SSH
  Authentication     SSH key-based

## Implementation

-   Execute `show version`, `show interface brief`, and `show ip route`
    on R1 and R2.
-   Use loops to run multiple commands with
    `ansible.netcommon.cli_command`.
-   Register and display command output.
-   Generate individual router reports using a Jinja2 template.
-   Save reports on the control node using `delegate_to: localhost`.
-   Validate report existence and file size using `stat` and `assert`.

## Project Structure

``` text
day-17/
├── hosts.ini
├── playbooks/
│   └── network_commands.yml
├── templates/
│   └── network_report.j2
├── reports/
│   ├── R1.txt
│   └── R2.txt
├── screenshots/
└── README.md
```

## Execution

Run the playbook from the Day 17 directory:

``` bash
ansible-playbook -i hosts.ini playbooks/network_commands.yml -v
```


## Result

Successfully collected version, interface, and routing information from
both routers. Generated separate reports for R1 and R2 and verified that
both report files exist and are non-empty.

## Key Concepts Learned

-   `ansible.netcommon.cli_command`
-   Loops and registered results
-   Jinja2 templates
-   `delegate_to: localhost`
-   `ansible.builtin.copy`
-   `ansible.builtin.stat` and `ansible.builtin.assert`
-   Multi-router network information collection

## Screenshots and Demo

![Day 16 Ansible Automation Demo](screenshots/day-17.gif)
![Day 16 Ansible R1 report](screenshots/r1_report.png)
![Day 16 Ansible R2 report](screenshots/r2_report.png)