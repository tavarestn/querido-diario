from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaFeiraDaMataSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2910776"
    name = "ba_feira_da_mata"
    allowed_domains = ["feiradamata.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://feiradamata.ba.gov.br"
    start_date = date(2021, 1, 3)
