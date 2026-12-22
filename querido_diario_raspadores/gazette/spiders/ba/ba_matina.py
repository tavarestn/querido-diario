from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaMatinaSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2921054"
    name = "ba_matina"
    allowed_domains = ["matina.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://matina.ba.gov.br"
    start_date = date(2015, 1, 16)
