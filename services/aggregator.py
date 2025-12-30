from services.olx import get_olx
from services.otodom import get_otodom
from services.lun import get_lun

def collect(filters):
    listings = []

    listings += get_olx(filters)

    return listings