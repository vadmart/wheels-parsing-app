import logging
import os

import redis

logging.basicConfig(filename="wheels.log",
                    encoding="UTF-8",
                    level=logging.WARNING,
                    format="%(asctime)s %(levelname)s %(message)s")# logger = logging.getLogger(__name__)

AUTO_RIA_API_KEY = os.environ["AUTO_RIA_API_KEY"]
AUTO_RIA_USER_ID = os.environ["AUTO_RIA_USER_ID"]
AUTO_RIA_BASE_URL = os.environ["AUTO_RIA_BASE_URL"]
AUTO_RIA_BASE_API_URL = os.environ["AUTO_RIA_BASE_API_URL"]
WHEEL_SIZE_USER_KEY = os.environ["WHEEL_SIZE_USER_KEY"]
WHEEL_SIZE_BASE_API_URL = os.environ["WHEEL_SIZE_BASE_API_URL"]
REDIS_URL = os.environ["REDIS_URL"]
REDIS_CLIENT = redis.from_url(REDIS_URL)
MARKS_AND_IDS = {'Abarth': 5166, 'Acura': 98, 'Adler': 2396, 'Aero': 5165, 'AION': 55172, 'Aiways': 55399, 'Aixam': 2,
                 'Alfa Romeo': 3, 'Alpine': 100, 'Altamarea': 3988, 'AMC': 5821, 'Anaig': 5769,
                 'Armstrong Siddeley': 5276, 'Aro': 101, 'Artega': 3105, 'Asia': 4, 'AsiaStar': 5793, 'Aston Martin': 5,
                 'ATS Corsa': 6160, 'Audi': 6, 'Austin': 7, 'Austin-Healey': 4355, 'Autobianchi': 102, 'Avatr': 55330,
                 'BAIC': 55051, 'Baojun': 6228, 'Baoya': 5245, 'Barkas (Баркас)': 103, 'Baw': 1540, 'Beijing': 105,
                 'Bentley': 8, 'Bentley Mulliner': 55530, 'Bertone': 106, 'Bio Auto': 3127, 'Blonell': 108,
                 'BlueCar': 55266, 'BMW': 9, 'BMW-Alpina': 99, 'Bollinger': 6310, 'Borgward': 5240, 'Brilliance': 329,
                 'Bristol': 10, 'Bugatti': 109, 'Buick': 110, 'BYD': 386, 'Byton': 6260, 'Cadillac': 11,
                 'Caterham': 3221, 'CATL': 55284, 'Cenntro': 6294, 'CEVO-C': 55610, 'Chana': 407, 'Changan': 1580,
                 'Changfeng': 55143, 'Changhe': 1567, 'Chanje': 55171, 'Chery': 190, 'Chevrolet': 13, 'Chrysler': 14,
                 'Citroen': 15, 'Cupra': 1451, 'Dacia': 17, 'Dadi': 198, 'Daechang': 55242, 'Daewoo': 18, 'DAF': 115,
                 'DAF / VDL': 1441, 'Dagger': 3717, 'Daihatsu': 19, 'Daimler': 20, 'Datsun': 4206, 'De Lorean': 3071,
                 'Denza': 55216, 'Derways': 4328, 'Detroit Electric': 4883, 'DFSK': 4077, 'Diandongwu': 55538,
                 'DKW': 2243, 'Dodge': 118, 'Dongfeng': 308, 'Dr. Motor': 5051, 'DS': 4495, 'e.Go': 55653, 'Eagle': 120,
                 'Elwinn': 5469, 'Emgrand EV 350': 55513, 'Enovate': 55225, 'Ernst Auwarter': 1413, 'Estrima': 3921,
                 'Excalibur': 55483, 'FAW': 121, 'FAW Bestune': 55208, 'FCB': 55640, 'Ferrari': 22, 'Fiat': 23,
                 'Fiat-Abarth': 4459, 'Fisker': 3444, 'Ford': 24, 'Fornasari': 3104, 'Forthing': 55370, 'Foton': 187,
                 'FSO': 25, 'FUQI': 197, 'Gac': 4506, 'GAC-Honda': 55252, 'Geely': 185, 'Genesis': 2604, 'Geo': 2790,
                 'GMC': 123, 'Golf Car': 4316, 'Gonow': 183, 'Great Wall': 124, 'Groz': 1575, 'Hafei': 191,
                 'Haima': 3674, 'Hanomag': 1784, 'Hansa': 2053, 'Hanteng': 55308, 'Haval': 5456, 'Hawtai': 5791,
                 'Hindustan': 3411, 'HiPhi': 55403, 'Honda': 28, 'Hong Xing': 5572, 'Hongqi': 55205, 'Horch': 5624,
                 'Hozon': 55108, 'Hozon Neta': 55173, 'Huabei': 2595, 'Huanghai': 388, 'Huawei': 55557, 'Hudson': 55619,
                 'Human Horizons': 55303, 'Humber': 3002, 'Hummer': 127, 'Humvee': 4663, 'Hyundai': 29, 'IM': 55563,
                 'Ineos': 55587, 'Infiniti': 128, 'Innocenti': 4273, 'Iran Khodro': 3821, 'Isuzu': 30, 'ItalCar': 3757,
                 'Iveco': 175, 'JAC': 317, 'JAC-Volkswagen': 55217, 'Jaguar': 31, 'JCB': 1590, 'Jeep': 32,
                 'Jetour': 55069, 'Jiangnan': 335, 'Jinbei': 2231, 'Jinbei Minibusus': 4549, 'JMC': 3018,
                 'Jonway': 1574, 'Karosa': 412, 'Karry': 55200, 'Keyton': 55282, 'KG Mobility': 55489, 'Kia': 33,
                 'King Long': 2676, 'KingWoo': 4606, 'Kirkham': 4843, 'Koenigsegg': 2643, 'Konecranes': 4000,
                 'Lamborghini': 35, 'Lancia': 36, 'Land Rover': 37, 'Landwind': 406, 'LDV': 134, 'Leap': 55215,
                 'Leapmotor': 55409, 'Leopaard': 55213, 'Lesheng': 55230, 'Letin': 55375, 'Lexus': 38, 'Li Auto': 55440,
                 'Lichi': 5339, 'Lifan': 334, 'Lincoln': 135, 'Lingpao': 55341, 'Link Tour': 55197, 'Lixiang': 55579,
                 'Lotus': 41, 'LTI': 136, 'Lucid': 6317, 'Luxgen': 4269, 'Lynk&Co': 55594, 'Mahindra': 3578,
                 'Marshell': 4064, 'Maruti': 139, 'Maserati': 45, 'Maxus': 55270, 'Maybach': 46, 'Mazda': 47,
                 'McLaren': 3101, 'MEGA': 1904, 'Mercedes-Benz': 48, 'Mercury': 144, 'Merkur': 3948, 'MG': 49,
                 'Microcar': 6055, 'Miles': 4528, 'MINI': 147, 'Mitsubishi': 52, 'Mitsuoka': 402,
                 'Mobility Ventures': 4069, 'Modern Auto': 55599, 'Morgan': 53, 'Morris': 54, 'MPM Motors': 5039,
                 'MYBRO': 5138, 'NEO': 55114, 'Neta': 55214, 'NIO': 55080, 'Nissan': 55, 'Norster': 2489,
                 'Nysa (Ниса)': 2045, 'Oldsmobile': 148, 'Oltcit': 2963, 'Opel': 56, 'ORA': 2974, 'Otosan': 55313,
                 'Packard': 3193, 'Pagani': 2644, 'Peerless': 1852, 'Peg-Perego': 3446, 'Peterbilt': 346, 'Peugeot': 58,
                 'Pininfarina': 3590, 'Pinzgauer': 3215, 'Plymouth': 181, 'Polestar': 6131, 'Polestone': 55589,
                 'Pontiac': 149, 'Porsche': 59, 'Praga Baby': 2728, 'Proton': 60, 'Puli': 55412, 'Qifeng': 5340,
                 'Quicksilver': 1332, 'Ram': 4369, 'Ravon': 4681, 'Raysince': 55374, 'Renault': 62, 'Rezvani': 4466,
                 'Rich': 55281, 'Rimac': 3330, 'Rivian': 6227, 'Robeta': 5761, 'Roewe': 55063, 'Rolls-Royce': 63,
                 'Rover': 64, 'RSWG': 55637, 'Runhorse': 55377, 'Saab': 65, 'Saipa': 3437, 'Saleen': 196, 'Samand': 192,
                 'Samsung': 325, 'Saturn': 331, 'Sceo': 2734, 'Scion': 3268, 'SEAT': 67, 'Secma': 2492, 'Selena': 1726,
                 'Seres': 55597, 'Shelby': 3100, 'Shineray': 1572, 'Shuanghuan': 195, 'Sidetracker': 4003,
                 'Sihao (Sol)': 55218, 'Skoda': 70, 'Skywell': 55199, 'SMA': 311, 'Smart': 71, 'SouEast': 194,
                 'South-East': 55115, 'Soyat': 3212, 'Spyker': 411, 'SRM': 55553, 'SsangYong': 73, 'Star': 214,
                 'Studebaker': 3228, 'Subaru': 75, 'Suda': 2879, 'Suda Hanen': 55068, 'Sunbeam': 385, 'Suzuki': 76,
                 'T-King': 5341, 'Talbot': 77, 'Tarpan Honker': 2497, 'TATA': 78, 'Tatra': 204, 'Tazzari': 3922,
                 'Tesla': 2233, 'Think': 6092, 'Think Global': 4237, 'Thunder Tiger': 4033, 'Tianma': 1578,
                 'Tiffany': 55081, 'Tiger': 2050, 'Tofas': 2552, 'Toyota': 79, 'Trabant': 345, 'Triumph': 80, 'TVR': 81,
                 'Ultima': 3017, 'Van Hool': 206, 'Vantage': 5873, 'Vauxhall': 82, 'Venturi': 83, 'Venucia': 184,
                 'Vepr': 3320, 'Volkswagen': 84, 'Volvo': 85, 'Voyah': 55279, 'Wanderer': 2021, 'Wanfeng': 2403,
                 'Wartburg': 339, 'Weiao': 55539, 'Weilan': 55113, 'Weltmeister': 55088, 'Wiesmann': 1992,
                 'Willys': 1820, 'Wuling': 2653, 'XEV': 55337, 'Xiaolong': 3452, 'Xiaomi': 5107, 'Xinkai': 338,
                 'Xpeng': 107, 'Yema': 55201, 'Yogomo': 5285, 'Yudo': 55546, 'Yugo': 87, 'Zastava': 2309,
                 'Zeekr': 55280, 'Zhidou': 182, 'Zimmer': 2958, 'Zotye': 3610, 'Zuk': 3089, 'ZX': 322, 'ЄРАЗ': 170,
                 'Богдан': 188, 'Бронто': 3000, 'ВАЗ / Lada': 88, 'ГАЗ': 91, 'ГолАЗ': 410, 'Жук': 169, 'ЗАЗ': 89,
                 'ЗИЛ': 168, 'ЗИМ': 1544, 'ЗИС': 186, 'ИЖ': 92, 'ЛуАЗ': 189, 'Москвич/АЗЛК': 94, 'РАФ': 327,
                 'Ретро автомобілі': 199, 'Саморобний': 2863, 'СеАЗ': 96, 'СМЗ': 2491, 'СПЭВ / SPEV': 1351,
                 'ТагАЗ': 4537, 'ТогАЗ': 2638, 'Тренер': 4038, 'УАЗ': 93, 'Циклон': 4021, 'Эстония': 2307}

red = REDIS_CLIENT
