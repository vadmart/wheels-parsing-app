from typing_extensions import List, Optional, Any, Tuple, TypedDict

from backend.src.db.new_models import BaseModel


class AdditionalParamsDict(TypedDict):
    lang_id: str
    page: int
    view_type_id: int
    target: str
    section: str
    catalog_name: str
    elastica: bool
    nodejs: bool
    searchByTypeAction: bool


class SearchResultCommonData(BaseModel):
    id: str
    type: str


class SearchResultCommonDict(BaseModel):
    count: Optional[int]
    last_id: Optional[int]
    data: List[SearchResultCommonData]  # Generic type since the content is variable


class SearchResultDict(TypedDict):
    ids: List[str]
    count: int
    last_id: int


class ActiveMarkaDict(TypedDict):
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


class SearchParamsAllDict(TypedDict):
    auto_ids_search_position: int
    powerFrom: int
    print_qs: int
    auto_id_str: str
    page: int
    old_only: bool
    with_discount: bool
    is_online: bool
    mm_model_filtr: list
    withoutStatus: bool
    can_be_checked: int
    modification_id: list
    year: int
    custom: int
    is_hot: int
    currency: int
    s_yers: list
    person_id: int
    black_user_id: int
    confiscated_car: int
    marka_id: list
    event: str
    limit_page: int
    price_do: int
    abroad: bool
    po_yers: list
    mm_marka_filtr: list
    top: int
    under_credit: int
    star_auto: int
    searchType: int
    currencies_arr: list
    saledParam: int
    user_id: list
    power_name: int
    excludeMM: list
    with_video: bool
    lang_id: str
    target: str
    generation_id: list
    damage: int
    order_by: int
    deletedAutoSearch: int
    price_ot: int
    exchange_filter: list
    with_photo: bool
    withoutCache: bool
    powerTo: int
    last_id: int
    countpage: int
    auto_options: list
    with_last_id: bool
    hide_black_list: list
    useOrigAutoTable: bool
    model_id: list
    currency_id: int


class CleanedDict(TypedDict):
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


class SearchParamsDict(TypedDict):
    all: SearchParamsAllDict
    cleaned: CleanedDict


class AdditionalDict(TypedDict):
    query_string: str
    # user_auto_positions: UserAutoPositions
    search_params: SearchParamsDict


class Result(BaseModel):
    search_result_common: SearchResultCommonDict
    isCommonSearch: bool
    # additional: AdditionalDict


class SearchedAuto(BaseModel):
    # additional_params: AdditionalParamsDict
    result: Result

# –––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––-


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
    all: List[Optional[int]]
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
    # equipmentName: str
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


class AnnouncementInfo(BaseModel):
    markId: int
    prices: List[Optional[Price]]
    infoBarText: str
    title: str
    videoMessageID: str
    dontComment: int
    updateDate: str
    expireDate: str
    UAH: int
    exchangePossible: bool
    moderatedAbroad: bool
    infotechReport: Optional[InfotechReport]
    isLeasing: int
    cityLocative: str
    linkToView: str
    technicalChecked: bool
    EUR: int
    modelName: str
    plateNumberData: Optional[PlateNumberData]
    soldDate: str
    VIN: str
    USD: int
    levelData: Optional[LevelData]
    optionStyles: List[Optional[str]]
    photoData: Optional[PhotoData]
    locationCityName: str
    userPhoneData: Optional[UserPhoneData]
    subCategoryName: str
    markNameEng: str
    modelId: int
    exchangeTypeId: int
    deliveryStatus: int
    # userBlocked: List
    userId: int
    stateData: Optional[StateData]
    dealer: Optional[Dealer]
    markName: str
    realtyExchange: bool
    technicalCondition: Optional[TechnicalCondition]
    plateNumber: str
    autoData: Optional[AutoData]
    modelNameEng: str
    verifiedByInspectionCenter: bool
    canSetSpecificPhoneToAdvert: bool
    userHideADSStatus: bool
    partnerId: int
    auctionPossible: bool
    withInfoBar: bool
    haveInfotechReport: bool
    firstTime: bool
    badges: List[Optional[str]]
    vinSvg: str
    autoInfoBar: Optional[AutoInfoBar]
    isAutoAddedByPartner: bool
    addDate: str
    agreeShowVIN: int
    sendComments: int
    codedVin: Optional[CodedVin]
    secureKey: str
    exchangeType: str
    color: Optional[Color]
    checkedVin: Optional[CheckedVin]
