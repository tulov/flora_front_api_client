from .countries import CountriesNamespace
from .tags import TagsNamespace
from .users import UsersNamespace
from .info import InfoNamespace
from .auth import AuthNamespace
from .data_for_auth import DataForAuthNamespace
from .categories import CategoriesNamespace
from .images import ImagesNamespace
from .products import ProductsNamespace
from .cities import CitiesNamespace
from .menu import MenuNamespace
from .mobile_quick_nav import MobileQuickNavNamespace
from .top_bouquets import TopBouquetsNamespace
from .slider import SliderItemsNamespace
from .orders import OrdersNamespace
from .promo_codes import PromoCodesNamespace
from .answers import AnswersNamespace
from .main_page import MainPageNamespace
from .callbacks import CallbacksNamespace
from .full_text_search import FullTextSearchNamespace
from .occasions import OccasionsNamespace
from .subscribe import SubscribesNamespace
from .bills import BillsNamespace
from .seo import SEONamespace
from .pages import PagesNamespace
from .inflects import InflectsNamespace


NAMESPACES = {
    "users": UsersNamespace,
    "info": InfoNamespace,
    "auth": AuthNamespace,
    "data_for_auth": DataForAuthNamespace,
    "categories": CategoriesNamespace,
    "tags": TagsNamespace,
    "images": ImagesNamespace,
    "products": ProductsNamespace,
    "cities": CitiesNamespace,
    "countries": CountriesNamespace,
    "menu": MenuNamespace,
    "mobile_quick_nav": MobileQuickNavNamespace,
    "top_bouquets": TopBouquetsNamespace,
    "slider_items": SliderItemsNamespace,
    "orders": OrdersNamespace,
    "promos": PromoCodesNamespace,
    "answers": AnswersNamespace,
    "main_page": MainPageNamespace,
    "callbacks": CallbacksNamespace,
    "full_text_search": FullTextSearchNamespace,
    "occasions": OccasionsNamespace,
    "subscribes": SubscribesNamespace,
    "bills": BillsNamespace,
    "seo": SEONamespace,
    "pages": PagesNamespace,
    "inflects": InflectsNamespace,
}
