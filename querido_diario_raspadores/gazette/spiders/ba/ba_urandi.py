from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaUrandiSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2932606"
    name = "ba_urandi"
    allowed_domains = ["urandi.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://urandi.ba.gov.br"
    start_date = date(2014, 5, 19)
