from typing_extensions import TypedDict, Dict, Any, List


class AdditionalParamsDict(TypedDict):
    lang_id: int
    page: int
    view_type_id: int
    target: str
    section: str
    catalog_name: str
    elastica: bool
    nodejs: bool


class SearchResultCommonDataDict(TypedDict):
    id: str
    type: str


class SearchResultCommonDict(TypedDict):
    count: int
    last_id: int
    data: list[SearchResultCommonDataDict]  # Generic type since the content is variable


class SearchResultDict(TypedDict):
    ids: List[int]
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


class ActiveModelDict(TypedDict):
    pass  # Placeholder for future implementation


class ActiveStateDict(TypedDict):
    pass  # Placeholder for future implementation


class ActiveCityDict(TypedDict):
    pass  # Placeholder for future implementation


class ReviesDict(TypedDict):
    pass  # Placeholder for future implementation


class UserAutoPositionsDict(TypedDict):
    pass  # Placeholder for future implementation


class SearchParamsAllDict(TypedDict):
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


class SearchParamsDict(TypedDict):
    all: SearchParamsAllDict
    cleaned: "CleanedDict"


class AdditionalDict(TypedDict):
    user_auto_positions: UserAutoPositionsDict
    search_params: SearchParamsDict


class CleanedDict(TypedDict):
    category_id: int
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


class ResultDict(TypedDict):
    search_result: SearchResultDict
    search_result_common: SearchResultCommonDict
    active_marka: ActiveMarkaDict
    active_model: ActiveModelDict
    active_state: ActiveStateDict
    active_city: ActiveCityDict
    revies: ReviesDict
    isCommonSearch: bool
    additional: AdditionalDict
    query_string: str


class SearchedAutoDict(TypedDict):
    additional_params: AdditionalParamsDict
    result: ResultDict


class Price(TypedDict):
    EUR: str
    UAH: str
    USD: str


class InfotechReport(TypedDict):
    vin: str


class PlateNumberData(TypedDict):
    text: str


class LevelData(TypedDict):
    expireDate: str
    hotType: str
    label: int
    level: int
    period: int


class PhotoData(TypedDict):
    all: List[int]
    count: int
    seoLinkB: str
    seoLinkF: str
    seoLinkM: str
    seoLinkSX: str


class UserPhoneData(TypedDict):
    phone: str


class StateData(TypedDict):
    cityId: int
    linkToCatalog: str
    name: str
    regionName: str
    regionNameEng: str
    stateId: int
    title: str


class Dealer:
    id: int
    isReliable: bool
    link: str
    logo: str
    name: str
    packageId: int
    type: str
    typeId: int
    verified: bool


class TechnicalCondition(TypedDict):
    annotation: str
    id: int
    langId: int
    title: str


class AutoData:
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


class AutoInfoBar(TypedDict):
    abroad: bool
    confiscatedCar: bool
    custom: bool
    damage: bool
    onRepairParts: bool
    underCredit: bool


class CodedVin(TypedDict):
    iv: str
    text: str


class Color(TypedDict):
    eng: str
    hex: str
    name: str


class CheckedVin(TypedDict):
    isShow: bool
    orderId: int
    vin: str


class AutoInfo(TypedDict):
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
