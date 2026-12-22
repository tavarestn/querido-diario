from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaIreceSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2914604"
    name = "ba_irece"
    allowed_domains = ["irece.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://irece.ba.gov.br"
    start_date = date(2019, 5, 9)
