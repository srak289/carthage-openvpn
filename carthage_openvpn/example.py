import importlib.resources
import yaml

from carthage.dependency_injection import *
from carthage.network import *
from carthage.modeling import *

from carthage_openvpn import *

class layout(CarthageLayout):

    class some_net(NetworkModel):
        v4_config = V4Config(
            network = "192.168.80.0/24",
            gateway = "192.168.80.1",
            dhcp = True,
        )

    class user(OpenVpnClient):
        client_config = {
            "ifconfig-push": "192.168.0.3 255 255 255.0",
            "push": "route 192.168.0.0 255.255.255.0 192.168.1.1",
        }
        pass

    class client_data(SimpleOpenVpnIdentityProvider):
        data = yaml.safe_load("""\
endpoints:
  - red:
    proto: udp
    port: 11941
  - blue:
    proto: tcp
    port: 11940
users:
  - steve:
    settings:
      ifpush-route: 255.255.255.0 192.168.1.1
    endpoints:
      - orange
      - red
  - bob:
    endpoints:
      - blue
      - red
""")

    class vpn(OpenVpnServerRole):

        # defining server_args here will be merged into all endpoint configurations
        server_args = {
            "allow-compression": "no",
            "verb": 3,
            "errors-to-stderr": None, #Use None if it is a flag that does not take an argument
        }

        class my_cert_vpn(OpenVpnEndpoint):
            transport = "udp"
            cabundle = "./cabundle.pem"

            server_args = {
                "log-append": "/var/log/openvpn/my_cert_vpn.log",
                "verify-client-cert": "require",
            }

            class network(NetworkModel):
                v4_config = V4Config(
                    network = "192.168.100.0/24",
                    gateway = "192.168.100.1",
                    dhcp = True,
                    dhcp_ranges = ("192.168.100.5", "192.168.100.50"),
                )

            class client1(OpenVpnClientSettings):
                name = "client1" #default
                client_settings = {
                    "verify-x509-name": "CN=client1",
                }


        @inject(network=InjectionKey(Network, name="some_net"))
        class my_psk_vpn(OpenVpnEndpoint):
            transport = "udp"
            security = "psk"
            psk = "foobarbaz!"
