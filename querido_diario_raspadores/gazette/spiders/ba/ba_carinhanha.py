from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaCarinhanhaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2907103"
    name = "ba_carinhanha"
    allowed_domains = ["carinhanha.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://carinhanha.ba.gov.br"
    start_date = date(2015, 1, 15)
