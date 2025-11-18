from mininet.net import Mininet
from mininet.node import OVSKernelSwitch, RemoteController
from mininet.topo import Topo
from mininet.cli import CLI
from mininet.log import setLogLevel

class Exp2Topo(Topo):
    def build(self):

        # Hosts
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')

        # Switches
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')

        # Topology
        
        # h1-eth0 - s1-eth1
        self.addLink(h1, s1)
        # h2-eth0 - s1-eth2
        self.addLink(h2, s1)
        # s1-eth3 - s2-eth1
        self.addLink(s1, s2)
        # h3-eth0 - s2-eth2
        self.addLink(h3, s2)


def run():
    net = Mininet(topo=Exp2Topo(), switch=OVSKernelSwitch, controller=None)
    net.start()
    CLI(net)
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    run()
