from typing_extensions import List, Optional
from copy import deepcopy
from typing import Optional, Type, TypeVar

from pydantic import BaseModel, create_model

BaseModelT = TypeVar('BaseModelT', bound=BaseModel)


def to_optional(model: Type[BaseModelT], model_name: Optional[str] = None) -> Type[BaseModelT]:
    """
    Create a new BaseModel with the exact same fields as `model`
    but making them all optional
    """
    all_annotations = {}
    # Workaround to retrieve the passed type and not the resolved one
    # (e.g. `str` with constraints that resolved in `ConstrainedStrValue`)
    for base in reversed(model.__bases__):
        all_annotations.update(getattr(base, '__annotations__', {}))
    all_annotations.update(model.__annotations__)

    field_definitions = {}

    for field_name, field in model.model_fields.items():
        optional_field_info = deepcopy(field.field_info)
        # Do not change default value of fields that are already optional
        if optional_field_info.default is ...:
            optional_field_info.default = None

        field_type = all_annotations.get(field_name, field.outer_type_)
        field_definitions[field_name] = (field_type, optional_field_info)

    return create_model(
        model_name or f'Optional{model.__name__}',
        __base__=model,
        **field_definitions  # type: ignore[arg-type]
    )


class AdditionalParams(BaseModel):
    lang_id: Optional[int]
    page: Optional[int]
    view_type_id: Optional[int]
    target: Optional[str]
    section: Optional[str]
    catalog_name: Optional[str]
    elastica: Optional[bool]
    nodejs: Optional[bool]


class SearchResultCommonData(BaseModel):
    id: Optional[str]
    type: Optional[str]


class SearchResultCommon(BaseModel):
    count: Optional[int]
    last_id: Optional[int]
    data: Optional[list[SearchResultCommonData]]  # Generic type since the content is variable


class SearchResult(BaseModel):
    ids: Optional[List[int]]
    count: int
    last_id: int


class ActiveMarka(BaseModel):
    lang_id: int
    marka_id: int
    name: str
    set_cat: str
    main_category: int
    active: int
    country_id: int
    eng: str
    count: int
    fit: int


class ActiveModel(BaseModel):
    pass  # Placeholder for future implementation


class ActiveState(BaseModel):
    pass  # Placeholder for future implementation


class ActiveCity(BaseModel):
    pass  # Placeholder for future implementation


class Revies(BaseModel):
    pass  # Placeholder for future implementation


class UserAutoPositions(BaseModel):
    pass  # Placeholder for future implementation


class SearchParamsAll(BaseModel):
    categori_id: int
    bodystyle: List[int]
    marka_id: List[int]
    model_id: List[int]
    s_yers: List[int]
    po_yers: List[int]
    price_ot: str
    price_do: str
    currency: str
    auctionPossible: str
    state: List[int]
    city: List[int]
    abroad: bool
    custom: int
    auto_options: List[int]
    type: List[str]
    engineVolumeFrom: float
    engineVolumeTo: float
    powerFrom: str
    powerTo: str
    power_name: str
    countPage: int
    with_photo: str
    searchType: int
    target: str
    event: str
    lang_id: int
    page: int
    limit_page: int
    last_id: int
    saledParam: int
    mm_marka_filtr: List
    mm_model_filtr: List
    useOrigAutoTable: bool
    withoutStatus: bool
    with_video: bool
    under_credit: int
    confiscated_car: int
    exchange_filter: List
    old_only: bool
    user_id: List[int]
    person_id: int
    with_discount: bool
    auto_id_str: str
    black_user_id: int
    order_by: int
    is_online: bool
    withoutCache: bool
    with_last_id: bool
    top: int
    currency_id: int
    currencies_arr: List[int]
    hide_black_list: List
    damage: int
    star_auto: int
    year: int
    auto_ids_search_position: int
    print_qs: int
    is_hot: int
    deletedAutoSearch: int
    can_be_checked: int
    excludeMM: List[int]
    generation_id: List[int]
    modification_id: List[int]
    gear_id: List[int]
    fuel_id: List[int]
    country: List[int]

class Cleaned(BaseModel):
    category_id: Optional[int]
    bodystyle: Optional[List[int]]
    marka_id: List[int]
    model_id: List[int]
    s_yers: List[int]
    po_yers: List[int]
    price_ot: str
    price_do: str
    currency: str
    auctionPossible: Optional[str]
    state: Optional[List[int]]
    city: Optional[List[int]]
    auto_options: List[int]
    type: Optional[List[str]]
    engineVolumeFrom: Optional[float]
    engineVolumeTo: Optional[float]
    powerFrom: str
    powerTo: str
    power_name: str
    countPage: int
    with_photo: str
    searchType: int
    target: str
    event: str
    lang_id: int
    mm_marka_filtr: List
    mm_model_filtr: List
    exchange_filter: List
    user_id: List[int]
    currencies_arr: List[int]
    hide_black_list: List
    excludeMM: List[int]
    generation_id: List[int]
    modification_id: List[int]
    gear_id: List[int]
    fuel_id: List[int]
    country: List[int]


class SearchParams(BaseModel):
    all: SearchParamsAll
    cleaned: Cleaned


class Additional(BaseModel):
    user_auto_positions: UserAutoPositions
    search_params: SearchParams


class Result(BaseModel):
    search_result: SearchResult
    search_result_common: SearchResultCommon
    active_marka: ActiveMarka
    active_model: ActiveModel
    active_state: Optional[ActiveState]
    active_city: Optional[ActiveCity]
    revies: Optional[Revies]
    isCommonSearch: bool
    additional: Additional
    query_string: str


class SearchedAuto(BaseModel):
    additional_params: AdditionalParams
    result: Result


class Price(BaseModel):
    EUR: str
    UAH: str
    USD: str


class InfotechReport(BaseModel):
    vin: str


class PlateNumberData(BaseModel):
    text: str


class LevelData(BaseModel):
    expireDate: str
    hotType: str
    label: int
    level: int
    period: int


class PhotoData(BaseModel):
    all: List[int]
    count: int
    seoLinkB: str
    seoLinkF: str
    seoLinkM: str
    seoLinkSX: str


class UserPhoneData(BaseModel):
    phone: str


class StateData(BaseModel):
    cityId: int
    linkToCatalog: str
    name: str
    regionName: str
    regionNameEng: str
    stateId: int
    title: str


class Dealer(BaseModel):
    id: int
    isReliable: bool
    link: str
    logo: str
    name: str
    packageId: int
    type: str
    typeId: int
    verified: bool


class TechnicalCondition(BaseModel):
    annotation: str
    id: int
    langId: int
    title: str


class AutoData(BaseModel):
    fuelNameEng: str
    isSold: bool
    withVideo: bool
    driveName: str
    generationName: str
    categoryNameEng: str
    categoryId: int
    fuelName: str
    year: int
    modificationId: int
    custom: int
    gearboxName: str
    subCategoryNameEng: str
    version: str
    fromArchive: bool
    gearBoxId: int
    raceInt: int
    statusId: int
    vat: bool
    modificationName: str
    race: str
    equipmentId: int
    generationId: int
    bodyId: int
    active: bool
    description: str
    driveId: int
    equipmentName: str
    mainCurrency: str
    withVideoMessages: bool
    autoId: int
    fuelId: int
    onModeration: bool


class AutoInfoBar(BaseModel):
    abroad: bool
    confiscatedCar: bool
    custom: bool
    damage: bool
    onRepairParts: bool
    underCredit: bool


class CodedVin(BaseModel):
    iv: str
    text: str


class Color(BaseModel):
    eng: str
    hex: str
    name: str


class CheckedVin(BaseModel):
    isShow: bool
    orderId: int
    vin: str


class AutoInfo(BaseModel):
    markId: int
    prices: List[Price]
    infoBarText: str
    title: str
    videoMessageID: str
    dontComment: int
    updateDate: str
    expireDate: str
    UAH: int
    exchangePossible: bool
    moderatedAbroad: bool
    infotechReport: InfotechReport
    isLeasing: int
    cityLocative: str
    linkToView: str
    technicalChecked: bool
    EUR: int
    modelName: str
    plateNumberData: PlateNumberData
    soldDate: str
    VIN: str
    USD: int
    levelData: LevelData
    optionStyles: List[str]
    photoData: PhotoData
    locationCityName: str
    userPhoneData: UserPhoneData
    subCategoryName: str
    markNameEng: str
    modelId: int
    exchangeTypeId: int
    deliveryStatus: int
    userBlocked: List
    userId: int
    stateData: StateData
    dealer: Dealer
    markName: str
    realtyExchange: bool
    technicalCondition: TechnicalCondition
    plateNumber: str
    autoData: AutoData
    modelNameEng: str
    verifiedByInspectionCenter: bool
    canSetSpecificPhoneToAdvert: bool
    userHideADSStatus: bool
    partnerId: int
    auctionPossible: bool
    withInfoBar: bool
    haveInfotechReport: bool
    firstTime: bool
    badges: List[str]
    vinSvg: str
    autoInfoBar: AutoInfoBar
    isAutoAddedByPartner: bool
    addDate: str
    agreeShowVIN: int
    sendComments: int
    codedVin: CodedVin
    secureKey: str
    exchangeType: str
    color: Color
    checkedVin: CheckedVin
