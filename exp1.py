from mininet.net import Mininet
from mininet.topo import Topo
from mininet.node import Node
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel, info

# Router class from Mininet library
class LinuxRouter(Node):
    # A Node with IP forwarding enabled
    def config(self, **params):
        super(LinuxRouter, self).config(**params)
        # Enable forwarding on the Router
        self.cmd("sysctl -w net.ipv4.ip_forward=1")

    def terminate(self):
        self.cmd("sysctl -w net.ipv4.ip_forward=0")
        super(LinuxRouter, self).terminate()

#Router connection Topology
class Exp1Topo(Topo):
    def build(self):

        # Host Devices
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')

        # IPv4 Routers
        r1 = self.addHost('r1', cls=LinuxRouter)
        r2 = self.addHost('r2', cls=LinuxRouter)

        # Links
        self.addLink(h1, r1, intfName2='r1-eth0', params2={'ip' : '10.0.0.1/24'})
        self.addLink(r1, r2, intfName1='r1-eth1', intfName2='r2-eth0')
        self.addLink(r2, h3, intfName1='r2-eth1')
        self.addLink(r1, h2, intfName1='r1-eth2')


def run():
    net = Mininet(topo=Exp1Topo(), link=TCLink)
    net.start()

    # Assign IP addresses
    h1, h2, h3 = net.get('h1', 'h2', 'h3')
    r1, r2 = net.get('r1', 'r2')

    # Hosts
    h1.setIP("10.0.0.1/24", intf="h1-eth0")
    h2.setIP("10.0.3.2/24", intf="h2-eth0")
    h3.setIP("10.0.2.2/24", intf="h3-eth0")

    # Routers
    r1.setIP("10.0.0.3/24", intf="r1-eth0")
    r1.setIP("10.0.1.1/24", intf="r1-eth1")
    r1.setIP("10.0.3.4/24", intf="r1-eth2")

    r2.setIP("10.0.1.2/24", intf="r2-eth0")
    r2.setIP("10.0.2.1/24", intf="r2-eth1")

    # Setup for Routes
    # h1 to h3
    h1.cmd("ip route add default via 10.0.0.3")

    # h2 to h3
    h2.cmd("ip route add default via 10.0.3.4")

    # h3 to h1, h3 to h2
    h3.cmd("ip route add default via 10.0.2.1")

    # r1 routes
    r1.cmd("ip route add 10.0.2.0/24 via 10.0.1.2")

    # r2 routes
    r2.cmd("ip route add 10.0.0.0/24 via 10.0.1.1")
    r2.cmd("ip route add 10.0.3.0/24 via 10.0.1.1")

    # Run required ping tests, append to results
    results = ""
    results += "h1 to h3\n"
    results += h1.cmd("ping -c 1 10.0.2.2")
    results += "\nh2 to h3\n"
    results += h2.cmd("ping -c 1 10.0.2.2")
    results += "\nh3 to h1\n"
    results += h3.cmd("ping -c 1 10.0.0.1")
    results += "\nh3 to h2\n"
    results += h3.cmd("ping -c 1 10.0.3.2")

    # Save to result1.txt
    with open("result1.txt", "w") as f:
        f.write(results)
    
    CLI(net) #Manually run pings, cmd exit to finish

    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    run()
