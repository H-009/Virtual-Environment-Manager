import os


# 获取系统路径
def get_system_drive_path():
    system_drive = os.getenv('SystemDrive')

    if not system_drive:
        return ""

    return system_drive

# 获取应用漫游路径
def get_appdata_roaming_path(filename,app_name="STD Studio"):
    appdata = os.getenv('APPDATA')

    if not appdata:
        return ""

    full_path = os.path.join(appdata, app_name, filename)

    return full_path

# 获取应用本地路径
def get_appdata_local_path(filename,app_name="STD Studio"):
    appdata = os.getenv('LOCALAPPDATA')

    if not appdata:
        return ""

    full_path = os.path.join(appdata, app_name, filename)

    return full_path