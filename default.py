import sys

import xbmcplugin


if __name__ == "__main__":
    xbmcplugin.endOfDirectory(int(sys.argv[1]), succeeded=True, updateListing=False, cacheToDisc=False)
