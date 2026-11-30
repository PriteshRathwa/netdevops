from netmiko import ConnectHandler
from inventory import ROUTERS


def test_router_connection(name, router):
    print(f"\nConnecting to {name}...")

    try:
        with ConnectHandler(**router) as connection:
            print(f"Connected to {name} successfully!")

            output = connection.send_command(
                'vtysh -c "show ip route"'
            )

            print(f"\n{name} Routing Table:")
            print(output)

    except Exception as error:
        print(f"Connection to {name} failed: {error}")


def main():
    for name, router in ROUTERS.items():
        test_router_connection(name, router)


if __name__ == "__main__":
    main()
