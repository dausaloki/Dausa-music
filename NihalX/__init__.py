class DummyAPI:
    def __getattr__(self, name):
        async def _noop(*args, **kwargs): return None
        return _noop
CarbonAPI = SpotifyAPI = AppleAPI = RessoAPI = SoundAPI = DummyAPI

from NihalX.core.bot import NihalXBot
from NihalX.core.dir import dirr
from NihalX.core.git import git
from NihalX.core.userbot import Userbot
from NihalX.misc import dbb, heroku, sudo
from aiohttp import ClientSession

from .logging import LOGGER

# Directories
dirr()

# Check Git Updates
git()

# Initialize Memory DB
dbb()

# Heroku APP
heroku()

# Load Sudo Users from DB
sudo()

# Bot Client
app = NihalXBot()

# Assistant Client
userbot = Userbot()

from .platforms import *

YouTube = YouTubeAPI()
Carbon = CarbonAPI()
Spotify = SpotifyAPI()
Apple = AppleAPI()
Resso = RessoAPI()
SoundCloud = SoundAPI()
Telegram = TeleAPI()

class _LazySession:
    _s = None
    def __getattr__(self, name):
        if self._s is None:
            self._s = ClientSession()
        return getattr(self._s, name)

aiohttpsession = _LazySession()