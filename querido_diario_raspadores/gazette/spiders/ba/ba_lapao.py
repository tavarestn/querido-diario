from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaLapaoSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2919157"
    name = "ba_lapao"
    allowed_domains = ["lapao.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://lapao.ba.gov.br"
    start_date = date(2015, 9, 11)
