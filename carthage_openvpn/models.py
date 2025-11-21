from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from carthage.dependency_injection import Injectable

class OpenVpnTopology(Enum):
    NET30 = 0
    P2P = 1
    SUBNET = 2

class OpenVpnProtocol(Enum):
    UDP = 0
    TCP = 1

class OpenVpnScriptSecurity(Enum):
    NoScripts = 0
    OurScripts = 1
    UserScripts = 2
    UnsafeUserScripts = 3

@dataclass(repr=False)
class OpenVpnEndpoint(Injectable):
    topology: OpenVpnTopology = OpenVpnTopology.NET30
    proto: OpenVpnProtocol = OpenVpnProtocol.UDP
    script_security: OpenVpnScriptSecurity = OpenVpnScriptSecurity.NoScripts

    #: Name of this tunnel interface
    dev: str = None
    #: Path to directory containing CA certs
    capath: Path|str = None
    #: Path to ca bundle in PEM format
    ca: Path|str = None
    cert: Path|str = None
    key: Path|str = None
    dh: Path|str = None
    port: int = 11940
    settings: dict = field(default_factory=lambda: dict())

    def __dir__(self):
        return list(filter(lambda x: x != "settings" and not x.startswith("_"), self.__dict__.keys())) + \
        list(map(safe_name, self.settings.keys()))

    def __getattr__(self, k):
        if k in self.settings:
            return self.settings[k]

    def __repr__(self):
        return f"<OpenVpnEndpoint(name={self.__class__.__name__})>"

@dataclass
class OpenVpnPeer(Injectable):
    """A model for another router we are connecting to
    """
    settings: dict = field(default_factory=lambda: [])

@dataclass
class OpenVpnClient(Injectable):
    """A model for a machine that connects to our VPN
    Mostly a container for settings and access control
    """
    settings: dict = field(default_factory=lambda: [])
