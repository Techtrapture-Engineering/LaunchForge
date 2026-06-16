# marketing_agency/state_manager.py

PACKAGE_STORE = {
    "ProjectBrief": None,
    "BrandIdentityPackage": None,
    "WebsiteBlueprint": None,
    "LinkedInLaunchPackage": None,
    "MarketingCreativePackage": None,
    "AssetManagerPackage": None,
}


def save_package(package_name, data):
    PACKAGE_STORE[package_name] = data


def get_package(package_name):
    return PACKAGE_STORE.get(package_name)


def get_all_packages():
    return PACKAGE_STORE


def clear_packages():
    global PACKAGE_STORE

    PACKAGE_STORE = {
        "ProjectBrief": None,
        "BrandIdentityPackage": None,
        "WebsiteBlueprint": None,
        "LinkedInLaunchPackage": None,
        "MarketingCreativePackage": None,
        "AssetManagerPackage": None,
    }