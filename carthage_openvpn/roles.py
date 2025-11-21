from carthage.dependency_injection import *
from carthage.network import *
from carthage.modeling import *

from .models import *

class OpenVpnServerRole(MachineModel, template=True):
    """A role given to a Machine that should serve openvpn connections
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.endpoints = []
        self.clients = []
        self.injector.filter_instantiate(OpenVpnEndpoint, [])
        self.injector.filter_instantiate(OpenVpnPeer, [])
        self.injector.filter_instantiate(OpenVpnClient, [])

@inject_autokwargs(pki=InjectionKey(PkiManager))
class OpenVpnIdentityProvider(AsyncInjectable):
    async def get_clients(self, endpoint=None, glob=None):
        """Return a list of known clients
        Args:
            endpoint: An endpoint to filter clients by
            glob: a glob to match client names
        """
        pass

    async def get_client_nft(self, user):
        pass

    async def get_client_settings(self, user):
        pass

    async def get_client_cert(self, user):
        pass


