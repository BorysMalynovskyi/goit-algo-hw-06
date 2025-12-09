from transport_network import TransportNetwork


def main() -> None:
    network = TransportNetwork()
    network.print_summary()
    network.draw()


if __name__ == "__main__":
    main()
