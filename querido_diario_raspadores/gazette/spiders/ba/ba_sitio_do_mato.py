from datetime import date

from gazette.spiders.base.procede_portal import BaseProcedePortalSpider


class BaSitioDoMatoSpider(BaseProcedePortalSpider):
    TERRITORY_ID = "2930758"
    name = "ba_sitio_do_mato"
    allowed_domains = ["sitiodomato.ba.gov.br", "procede.api.br", "procede.org"]
    base_url = "https://sitiodomato.ba.gov.br"
    start_date = date(2025, 1, 2)
