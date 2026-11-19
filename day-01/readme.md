# Day 1 – Networking Fundamentals Revision & Static Routing

## Overview

Day 1 focused on revising core networking concepts and reinforcing practical routing knowledge through a hands-on topology built in **Cisco Packet Tracer**.

Having already covered networking fundamentals through CCNA preparation, Jeremy's IT Lab playlist, and practical labs, this exercise was designed to refresh important concepts before moving into network automation.

## Technologies & Tools

- Cisco Packet Tracer
- Routers and switches
- IPv4 addressing and subnetting
- Static routing
- ICMP (Ping)

## Practical Tasks

- Recreated a multi-network topology using routers, switches, and end devices.
- Configured IPv4 addresses, subnet masks, and default gateways.
- Configured router interfaces.
- Implemented static routes for communication between remote networks.
- Verified end-to-end connectivity using ICMP.
- Examined routing behavior across different subnets.

## Concepts Reinforced

### 1. Layer 2 Switching

Reviewed how devices within the same subnet communicate through switches using MAC addresses and ARP resolution.

### 2. Layer 3 Routing

Reinforced how routers forward packets between different IP networks using routing tables and next-hop information.

### 3. Static Routing

Practiced configuring manually defined routes to reach remote networks.

### 4. Default Gateway

Revisited how end devices forward traffic destined for external networks to their configured default gateway.

## Verification

Used ICMP ping to validate connectivity between devices across different subnets.

```bash
ping <destination-ip>
```

Successful replies confirmed that the configured routing paths were functioning correctly.

## Key Takeaways

- Refreshed IPv4 addressing and subnetting.
- Reinforced the relationship between Layer 2 switching and Layer 3 routing.
- Reviewed ARP resolution and default gateway behavior.
- Practiced static route configuration.
- Validated end-to-end connectivity across multiple networks.

## Screenshots

```text
├── topology.png
└── connectivity.png
```

## Status

**Completed** – Networking fundamentals revision and static routing practical successfully completed.

## Next Step

Transitioned from traditional network configuration toward Python-based network automation.
