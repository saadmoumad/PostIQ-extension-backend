def map_home_type(home_type_str, home_type_list):
    """
    Maps a string like 'SINGLE_FAMILY' to the most appropriate value in home_type_list.
    Handles underscores and various casing formats.
    """
    import difflib

    # Normalize input (handle underscores and capitalization)
    hts = home_type_str.replace('_', ' ').replace('-', ' ').lower().strip()

    mappings = {
        'house': 'House',
        'single family': 'House',
        'single-family': 'House',
        'detached': 'House',
        'townhouse': 'Townhouse',
        'town home': 'Townhouse',
        'townhome': 'Townhouse',
        'apartment': 'Flat/apartment',
        'flat': 'Flat/apartment',
        'condo': 'Flat/apartment',
        'condominium': 'Flat/apartment',
        'room': 'Room only',
        'shared': 'Room only',
    }

    # Try direct mappings
    for k, v in mappings.items():
        if k in hts:
            return v

    # Try fuzzy matching on normalized home_type_string and home_type_list
    best_match = difflib.get_close_matches(hts, [x.lower() for x in home_type_list], n=1, cutoff=0.5)
    if best_match:
        idx = [x.lower() for x in home_type_list].index(best_match[0])
        return home_type_list[idx]
    return None

def map_laundry_feature(laundry_features, washing_machine_list):
    """
    Takes a list of laundry features and finds the most appropriate match from the washing_machine_list.
    If laundry_features is empty, returns 'None' (as string).
    """
    if not laundry_features or len(laundry_features) == 0:
        return 'None'
    
    import difflib
    
    # Concatenate all features into one string, lowercased, for matching contextually
    laundry_string = " ".join(laundry_features).lower()

    # Build a mapping of common keywords to options
    keywords_mapping = {
        'in unit': 'Washing machine/dryer',
        'in-unit': 'Washing machine/dryer',
        'inunit': 'Washing machine/dryer',
        'laundry closet': 'Washing machine/dryer',
        'hookup': 'Washing machine/dryer',
        'launderette': 'Launderette in building',
        'laundromat': 'Launderette available',
        'laundry': 'Washing machine/dryer'
    }
    for k, v in keywords_mapping.items():
        if k in laundry_string:
            # Ensure we match to an available value in washing_machine_list
            for item in washing_machine_list:
                if v.lower() == item.lower():
                    return item

    # If no keyword mapping match, use fuzzy matching on all options
    best_score = 0
    best_match = None
    for wm_option in washing_machine_list:
        for feat in laundry_features:
            matches = difflib.get_close_matches(feat.lower(), [wm_option.lower()], n=1, cutoff=0.6)
            if matches:
                # Prefer the first strong match found
                return wm_option
            # Try substring matching as fallback
            if wm_option.lower() in feat.lower() or feat.lower() in wm_option.lower():
                return wm_option
    # If still no match, default to first option
    return washing_machine_list[0]

def map_parking_feature(parking_features, parking_list):
    """
    Takes a list of parking features and finds the most appropriate match from the parking_list.
    If parking_features is empty, returns 'None' (as string).
    """
    if not parking_features or len(parking_features) == 0:
        return 'None'
    
    import difflib

    # Concatenate all features into one string, lowercased, for matching contextually
    parking_string = " ".join(parking_features).lower()

    # Build a mapping of common keywords to options
    keywords_mapping = {
        'garage': 'Garage parking',
        'attached garage': 'Garage parking',
        'detached garage': 'Garage parking',
        'street': 'Street parking',
        'off-street': 'Off-street parking',
        'off street': 'Off-street parking',
        'driveway': 'Parking available',
        'parking': 'Parking available',
        'carport': 'Parking available',
        'lot': 'Parking available',
        'assigned': 'Parking available',
    }
    for k, v in keywords_mapping.items():
        if k in parking_string:
            # Ensure we match to an available value in parking_list
            for item in parking_list:
                if v.lower() == item.lower():
                    return item

    # If no keyword mapping match, use fuzzy matching on all options
    for park_option in parking_list:
        for feat in parking_features:
            matches = difflib.get_close_matches(feat.lower(), [park_option.lower()], n=1, cutoff=0.6)
            if matches:
                return park_option
            # Try substring matching as fallback
            if park_option.lower() in feat.lower() or feat.lower() in park_option.lower():
                return park_option
    # If still no match, default to first option
    return parking_list[0]


def map_heating_feature(heating_features, heating_list):
    """
    Takes a list of heating features and finds the most appropriate match from the heating_list.
    If heating_features is empty, returns 'None' (as string).
    """
    if not heating_features or len(heating_features) == 0:
        return 'None'

    import difflib

    # Lowercased features for better matching
    feature_lc = [feat.lower() for feat in heating_features]

    # Improved mapping to avoid misclassifying 'Baseboard'
    keywords_mapping = {
        'central heat': 'Central heating',
        'central heating': 'Central heating',
        'electric': 'Electric heating',
        'electric heat': 'Electric heating',
        'gas': 'Gas heating',
        'gas heat': 'Gas heating',
        'radiator': 'Radiator heating',
        'radiant': 'Radiator heating',
        'heater': 'Heating available',
        'heating': 'Heating available'
    }
    # First look for explicit, non-conflicting mappings
    for feat in feature_lc:
        # Exclude 'baseboard' from central heating grouping
        if 'central' in feat and 'baseboard' not in feat:
            for item in heating_list:
                if 'central heating' == item.lower():
                    return item
    for feat in feature_lc:
        for k, v in keywords_mapping.items():
            if k in feat:
                for item in heating_list:
                    if v.lower() == item.lower():
                        return item

    # Next, fuzzy and substring matching fallback (excluding baseboard->central)
    for heat_option in heating_list:
        for feat in heating_features:
            heat_option_lc = heat_option.lower()
            feat_lc = feat.lower()
            # Prevent matching 'baseboard' to 'central heating'
            if heat_option_lc == 'central heating' and 'baseboard' in feat_lc:
                continue
            matches = difflib.get_close_matches(feat_lc, [heat_option_lc], n=1, cutoff=0.6)
            if matches:
                return heat_option
            if heat_option_lc in feat_lc or feat_lc in heat_option_lc:
                # Again avoid mapping baseboard to central
                if heat_option_lc == 'central heating' and 'baseboard' in feat_lc:
                    continue
                return heat_option
    return heating_list[0]


def get_pet_friendly_flags(allowed_pets):
    """
    Takes a list of allowed_pets (e.g. ["Cats", "Dogs", "Small Dogs"])
    Returns:
        is_cat_friendly (bool)
        is_dog_friendly (bool)
    """
    is_cat_friendly = any('cat' in pet.lower() for pet in allowed_pets)
    is_dog_friendly = any('dog' in pet.lower() for pet in allowed_pets)
    return is_cat_friendly, is_dog_friendly



def get_images_urls(data):
    r= {800: list(),
        1024: list(),
        1344: list(),
        1536: list()}
    for item in data['responsivePhotosOriginalRatio']:
        item_webps = item['mixedSources']['webp']
        for url_width in item_webps:
            r[url_width['width']].append(url_width['url'])
    return r

ac_list= ['Central AC', 'AC available']
def map_ac_feature(cooling_features, ac_list):
    """
    Takes a list of cooling features and finds the most appropriate match from the ac_list.
    If cooling_features is empty, returns 'None' (as string).
    """
    if not cooling_features or len(cooling_features) == 0:
        return 'None'

    import difflib

    # Concatenate all features into one string, lowercased, for matching contextually
    cooling_string = " ".join(cooling_features).lower()

    # Build a mapping of common keywords to options
    keywords_mapping = {
        'central': 'Central AC',
        'central ac': 'Central AC',
        'central air': 'Central AC',
        'ac': 'AC available',
        'a/c': 'AC available',
        'air conditioning': 'AC available'
    }
    for k, v in keywords_mapping.items():
        if k in cooling_string:
            for item in ac_list:
                if v.lower() == item.lower():
                    return item

    # Fuzzy and substring matching fallback
    for ac_option in ac_list:
        for feat in cooling_features:
            matches = difflib.get_close_matches(feat.lower(), [ac_option.lower()], n=1, cutoff=0.6)
            if matches:
                return ac_option
            if ac_option.lower() in feat.lower() or feat.lower() in ac_option.lower():
                return ac_option
    return ac_list[0]
