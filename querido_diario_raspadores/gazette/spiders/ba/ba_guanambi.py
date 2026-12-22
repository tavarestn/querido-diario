from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaGuanambiSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2911709"
    name = "ba_guanambi"
    allowed_domains = ["guanambi.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://guanambi.ba.gov.br"
    start_date = date(2013, 7, 8)
