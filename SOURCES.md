# SIGHT 2.6 — External data sources

All external images were downloaded, VIEWED, and verified by the agent to be real photos of toy/model vehicles
(real full-size vehicles, drawings, and packaging-only shots were rejected). Boxes: muse.visual_grounding,
verified on drawn overlays for 117/117 Commons images (4 bad boxes dropped by hand) and a 12-image sample
of the HuggingFace subset.

## 1. Wikimedia Commons — toy ambulances (19 kept of 184 candidates)
Queries: 'toy ambulance', 'model ambulance', 'diecast ambulance', brand terms (Tomica/Matchbox/Dinky/Siku).
Per-image license as recorded from Commons extmetadata at harvest time (see dataset/external/pool_manifest.json):

- amb_00: File:70s Memories 3 - Built in 1997.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:70s_Memories_3_-_Built_in_1997.jpg
- amb_01: File:AMS-Busse.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:AMS-Busse.jpg
- amb_02: File:Hawkey 1924 Truck-001.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Hawkey_1924_Truck-001.jpg
- amb_03: File:Hawkey 1924 Truck.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Hawkey_1924_Truck.jpg
- amb_04: File:Joustra-fourgon-Peugeot-J7-ambulance-gyro-bleu-tole-friction-21cm-1975.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Joustra-fourgon-Peugeot-J7-ambulance-gyro-bleu-tole-friction-21cm-1975.jpg
- amb_05: File:Toy car (AM 1996.165.309).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.309).jpg
- amb_06: File:Toy car (AM 1996.165.309-3).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.309-3).jpg
- amb_07: File:Toy car (AM 1996.165.309-4).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.309-4).jpg
- amb_08: File:Toy car (AM 1996.165.309-5).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.309-5).jpg
- amb_09: File:Toy car (AM 1996.165.309-6).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.309-6).jpg
- amb_10: File:Toy car (AM 1996.165.309-8).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.309-8).jpg
- amb_11: File:Matchbox Cadillac Ambulance by Lesney No. 54.jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Matchbox_Cadillac_Ambulance_by_Lesney_No._54.jpg
- amb_12: File:Toyota Alphard Ambulance by Aoli (front).jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Toyota_Alphard_Ambulance_by_Aoli_(front).jpg
- amb_13: File:Toyota Alphard Ambulance by Aoli (rear).jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Toyota_Alphard_Ambulance_by_Aoli_(rear).jpg
- amb_14: File:Fiat 238 (model commercial vehicle) 01.JPG — license: Public domain — https://commons.wikimedia.org/wiki/File:Fiat_238_(model_commercial_vehicle)_01.JPG
- amb_15: File:Jl dodge military ambulance.jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Jl_dodge_military_ambulance.jpg
- amb_16: File:Matchbox ambulance.jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Matchbox_ambulance.jpg
- amb_17: File:Matchox - S & S Cadillac Ambulance.JPG — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Matchox_-_S_%26_S_Cadillac_Ambulance.JPG
- amb_18: File:Efsilandrover.JPG — license: Public domain — https://commons.wikimedia.org/wiki/File:Efsilandrover.JPG

## 2. Wikimedia Commons — toy/model cars (98 kept of 190 downloaded / 279 candidates)
Queries: 'diecast model car', 'toy car model', 'Hot Wheels toy car', 'model racing car toy'.

- car_000: File:1 24 Diecast Car Collection (3986394328).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:1_24_Diecast_Car_Collection_(3986394328).jpg
- car_001: File:4 Dodge Chargers, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:4_Dodge_Chargers,_Diecast_Convention,_Mexico_2017.jpg
- car_002: File:Bburago SF15T Vettel.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Bburago_SF15T_Vettel.jpg
- car_003: File:Camiones de remolque y coches de carreras, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Camiones_de_remolque_y_coches_de_carreras,_Diecast_Convention,_Mexico_2017.jpg
- car_004: File:Camión de carga pesada con trailer para transportar autos, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Cami%C3%B3n_de_carga_pesada_con_trailer_para_transportar_autos,_Diecast_Convention,_Mexico_2017.jpg
- car_005: File:Carro de Fórmula 1 de la escudería Ferrari, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Carro_de_F%C3%B3rmula_1_de_la_escuder%C3%ADa_Ferrari,_Diecast_Convention,_Mexico_2017.jpg
- car_006: File:Coche de carreras NASCAR RedBull, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Coche_de_carreras_NASCAR_RedBull,_Diecast_Convention,_Mexico_2017.jpg
- car_007: File:Diecast BMW M4 DTM BMW Lifestyle IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_BMW_M4_DTM_BMW_Lifestyle_IIMS_2018.jpg
- car_008: File:Diecast BMW M4 DTM Black IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_BMW_M4_DTM_Black_IIMS_2018.jpg
- car_009: File:Diecast BMW M4 DTM H and R IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_BMW_M4_DTM_H_and_R_IIMS_2018.jpg
- car_010: File:Diecast BMW M4 DTM Shell Helix IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_BMW_M4_DTM_Shell_Helix_IIMS_2018.jpg
- car_011: File:Diecast BMW Tom Blomqvist IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_BMW_Tom_Blomqvist_IIMS_2018.jpg
- car_012: File:Diecast BMW besar IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_BMW_besar_IIMS_2018.jpg
- car_013: File:Diecast Ferrari 2012.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Diecast_Ferrari_2012.jpg
- car_014: File:Diecast Mercedes 300 SL IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_Mercedes_300_SL_IIMS_2018.jpg
- car_015: File:Diecast Mercedes Gran Turismo AMG IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_Mercedes_Gran_Turismo_AMG_IIMS_2018.jpg
- car_016: File:Diecast Mercedes Sport IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_Mercedes_Sport_IIMS_2018.jpg
- car_017: File:Diecast Truk Mercedes IIMS 2018.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:Diecast_Truk_Mercedes_IIMS_2018.jpg
- car_018: File:Diecast scale model of a black Mercedes-AMG GT 4-Door Coupe with open hood, doors, and trunk 01.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Diecast_scale_model_of_a_black_Mercedes-AMG_GT_4-Door_Coupe_with_open_hood,_doors,_and_trunk_01.jpg
- car_019: File:Dodge 330 Model.jpg — license: Public domain — https://commons.wikimedia.org/wiki/File:Dodge_330_Model.jpg
- car_020: File:Front view of a black Mercedes-AMG GT 63 4-Door Coupe diecast scale model.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Front_view_of_a_black_Mercedes-AMG_GT_63_4-Door_Coupe_diecast_scale_model.jpg
- car_021: File:Generallee diecast jl 01.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Generallee_diecast_jl_01.jpg
- car_022: File:Generallee diecast jl 02.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Generallee_diecast_jl_02.jpg
- car_023: File:Generallee diecast jl 03.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Generallee_diecast_jl_03.jpg
- car_024: File:Izh-13 "Start" 1972 prototype model diecast (14820322427).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Izh-13_%22Start%22_1972_prototype_model_diecast_(14820322427).jpg
- car_025: File:Jimmy Spencer No7 diecast.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Jimmy_Spencer_No7_diecast.jpg
- car_026: File:Joustra-Toyota-Land-Cruiser-J40-Radio-Control.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Joustra-Toyota-Land-Cruiser-J40-Radio-Control.jpg
- car_027: File:Lionel NASCAR diecast - Kap mesin.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Lionel_NASCAR_diecast_-_Kap_mesin.jpg
- car_028: File:Mark Martin Winn Dixie Car (8721038519).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:Mark_Martin_Winn_Dixie_Car_(8721038519).jpg
- car_029: File:Modelo a escala del coche Herbie, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Modelo_a_escala_del_coche_Herbie,_Diecast_Convention,_Mexico_2017.jpg
- car_030: File:NASCAR diecast.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:NASCAR_diecast.jpg
- car_031: File:Oka scale model-BL.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Oka_scale_model-BL.jpg
- car_032: File:Playartcommuterpolice.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartcommuterpolice.jpg
- car_033: File:Rear view of a black Mercedes-AMG GT 63 4-Door Coupe diecast scale model.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Rear_view_of_a_black_Mercedes-AMG_GT_63_4-Door_Coupe_diecast_scale_model.jpg
- car_034: File:Tonka race car.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Tonka_race_car.jpg
- car_035: File:Vista lateral de un carro de Fórmula 1 de la escudería Ferrari, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Vista_lateral_de_un_carro_de_F%C3%B3rmula_1_de_la_escuder%C3%ADa_Ferrari,_Diecast_Convention,_Mexico_2017.jpg
- car_036: File:Vista lateral de un carro de Fórmula 1 de la escudería Ferrari con coches de fondo, Diecast Convention, Mexico 2017.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Vista_lateral_de_un_carro_de_F%C3%B3rmula_1_de_la_escuder%C3%ADa_Ferrari_con_coches_de_fondo,_Diecast_Convention,_Mexico_2017.jpg
- car_037: File:1957 Corvette (3288685999).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:1957_Corvette_(3288685999).jpg
- car_038: File:1970 Challenger (3288688235).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:1970_Challenger_(3288688235).jpg
- car_039: File:1971 Camaro SS (3288695417).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:1971_Camaro_SS_(3288695417).jpg
- car_040: File:1999 Trans Am (3280078223).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:1999_Trans_Am_(3280078223).jpg
- car_041: File:Actioncollectablesfordtaurus2002dalejarrettups.jpg — license: Public domain — https://commons.wikimedia.org/wiki/File:Actioncollectablesfordtaurus2002dalejarrettups.jpg
- car_042: File:Camry vs Fusion vs SS.jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Camry_vs_Fusion_vs_SS.jpg
- car_043: File:Ford Ranchero, 1972 (15751958983).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Ford_Ranchero,_1972_(15751958983).jpg
- car_044: File:Ford Ranchero, 1972 (16185724459).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Ford_Ranchero,_1972_(16185724459).jpg
- car_045: File:Ford Ranchero, 1972 (16186069987).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Ford_Ranchero,_1972_(16186069987).jpg
- car_046: File:Ford Ranchero, 1972 (16371054462).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Ford_Ranchero,_1972_(16371054462).jpg
- car_047: File:Ford vs Chevrolet (5976407276).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Ford_vs_Chevrolet_(5976407276).jpg
- car_048: File:HOTWHEELS CHEVROLET COPO CAMARO.jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:HOTWHEELS_CHEVROLET_COPO_CAMARO.jpg
- car_049: File:INNO64 Nissan Skyline GT-R R34 Millenium Jade.jpg — license: CC0 — https://commons.wikimedia.org/wiki/File:INNO64_Nissan_Skyline_GT-R_R34_Millenium_Jade.jpg
- car_050: File:Kollectable Kaos, Pooraka 20260109-101652.jpg — license: CC0 — https://commons.wikimedia.org/wiki/File:Kollectable_Kaos,_Pooraka_20260109-101652.jpg
- car_051: File:Kyosho BMW 760Li (E66) - front.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Kyosho_BMW_760Li_(E66)_-_front.jpg
- car_052: File:Kyosho BMW 760Li (E66) - open front.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Kyosho_BMW_760Li_(E66)_-_open_front.jpg
- car_053: File:Kyosho BMW 760Li (E66) - open rear.JPG — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Kyosho_BMW_760Li_(E66)_-_open_rear.JPG
- car_054: File:Kyosho BMW 760Li (E66) - rear.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Kyosho_BMW_760Li_(E66)_-_rear.jpg
- car_055: File:M271 Morris Mini van - UK Police Dog Section generic (4282421651).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:M271_Morris_Mini_van_-_UK_Police_Dog_Section_generic_(4282421651).jpg
- car_056: File:M272 Morris Mini - UK police generic (4283165428).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:M272_Morris_Mini_-_UK_police_generic_(4283165428).jpg
- car_057: File:Nissan Diecasts (8388536058).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:Nissan_Diecasts_(8388536058).jpg
- car_058: File:Nissan Diecasts (8388536186).jpg — license: CC BY-SA 2.0 — https://commons.wikimedia.org/wiki/File:Nissan_Diecasts_(8388536186).jpg
- car_059: File:Northern Arterial protest 320.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Northern_Arterial_protest_320.jpg
- car_060: File:Playartcorvette.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartcorvette.jpg
- car_061: File:Playartdatsun2405sy.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartdatsun2405sy.jpg
- car_062: File:Playartmercedes.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartmercedes.jpg
- car_063: File:Playartthunderbird2.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartthunderbird2.jpg
- car_064: File:Playartthunderbirdmg.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartthunderbirdmg.jpg
- car_065: File:Playartuncleca3.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartuncleca3.jpg
- car_066: File:Playartunclecar4.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:Playartunclecar4.jpg
- car_067: File:Red Wire, Museo Ettore Guatelli.jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Red_Wire,_Museo_Ettore_Guatelli.jpg
- car_068: File:Renault R26 French Minichamps.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:Renault_R26_French_Minichamps.jpg
- car_069: File:Toy jeep (AM 1996.165.280-3).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_jeep_(AM_1996.165.280-3).jpg
- car_070: File:ZissAudiAlpensieger.jpg — license: CC BY-SA 3.0 — https://commons.wikimedia.org/wiki/File:ZissAudiAlpensieger.jpg
- car_071: File:A toy car.jpg — license: CC BY-SA 4.0 — https://commons.wikimedia.org/wiki/File:A_toy_car.jpg
- car_072: File:Antique toy cars (29074440994).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Antique_toy_cars_(29074440994).jpg
- car_073: File:Ferrari 250 GTO, CMC-Model 1-18 (vorn links 2017-03-23).JPG — license: CC BY-SA 2.0 de — https://commons.wikimedia.org/wiki/File:Ferrari_250_GTO,_CMC-Model_1-18_(vorn_links_2017-03-23).JPG
- car_074: File:RC model car racing in Hrotovice, Třebíč District.jpg — license: CC BY 3.0 — https://commons.wikimedia.org/wiki/File:RC_model_car_racing_in_Hrotovice,_T%C5%99eb%C3%AD%C4%8D_District.jpg
- car_075: File:Speelgoedmuseum Deventer, tin toy car, pic1.JPG — license: CC0 — https://commons.wikimedia.org/wiki/File:Speelgoedmuseum_Deventer,_tin_toy_car,_pic1.JPG
- car_076: File:Toy Car (Mercedes-Benz Saloon (Fh M45)) (48708339573).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Toy_Car_(Mercedes-Benz_Saloon_(Fh_M45))_(48708339573).jpg
- car_077: File:Toy Car (Mg Sports Car (Fh M25)) (48708822982).jpg — license: CC BY 2.0 — https://commons.wikimedia.org/wiki/File:Toy_Car_(Mg_Sports_Car_(Fh_M25))_(48708822982).jpg
- car_078: File:Toy car (AM 1996.165.108-2).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.108-2).jpg
- car_079: File:Toy car (AM 1996.165.108-6).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.108-6).jpg
- car_080: File:Toy car (AM 1996.165.108-7).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.108-7).jpg
- car_081: File:Toy car (AM 1996.165.110-9).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.110-9).jpg
- car_082: File:Toy car (AM 1996.165.111-2).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.111-2).jpg
- car_083: File:Toy car (AM 1996.165.143).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.143).jpg
- car_084: File:Toy car (AM 1996.165.143-6).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.143-6).jpg
- car_085: File:Toy car (AM 1996.165.145-5).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.145-5).jpg
- car_086: File:Toy car (AM 1996.165.146-9).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.146-9).jpg
- car_087: File:Toy car (AM 1996.165.147).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.147).jpg
- car_088: File:Toy car (AM 1996.165.168-5).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.168-5).jpg
- car_089: File:Toy car (AM 1996.165.266).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.266).jpg
- car_090: File:Toy car (AM 1996.165.267-12).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.267-12).jpg
- car_091: File:Toy car (AM 1996.165.268-12).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.268-12).jpg
- car_092: File:Toy car (AM 1996.165.270-2).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.270-2).jpg
- car_093: File:Toy car (AM 1996.165.270-3).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.270-3).jpg
- car_094: File:Toy car (AM 1996.165.275-7).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.275-7).jpg
- car_095: File:Toy car (AM 1996.165.276-5).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.276-5).jpg
- car_096: File:Toy car (AM 1996.165.290-3).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.290-3).jpg
- car_097: File:Toy car (AM 1996.165.303-3).jpg — license: CC BY 4.0 — https://commons.wikimedia.org/wiki/File:Toy_car_(AM_1996.165.303-3).jpg

## 3. HuggingFace 'ToyCar-YOLOv7' by ProgrammerGnome (Roboflow export) — 20 images used
URL: https://huggingface.co/datasets/ProgrammerGnome/Toycar-YOLOv7 (zip: dataset/external/raw_hf/toycar_yolov7.zip)
Content: 7,409 pre-labelled images of ONE cartoonish yellow toy beetle (front views, plain background).
Labels verified accurate on a 12-image drawn sample. Only 20 images used (near-duplicate content).
LICENSE: the Roboflow metadata inside the export says 'Private'; the HF dataset card is unclear.
Recorded honestly: treat as license-uncertain; used only as a minor supplement (20/137 external images).

## Rejected sources
- Roboflow Universe ambulance datasets (Leyla emergency-vehicle, Jonab Zaker, Rani Channamma, Mrbernoulie,
  ambulance-detection-y2rfv): real full-size ambulances from traffic footage — wrong domain, rejected.
- Openverse API: worked once (169 'toy ambulance' hits), then HTTP 401 on every later call from this IP.

## Held out
4 ambulance images (amb_04, amb_12, amb_16, amb_18) are NOT trained on — reserved for the Stage 6
ambulance spot-check (dataset/external/spotcheck/).
