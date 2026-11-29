# ╭────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
# │                                                                                                                                    │
# │     Known Sonos Windows Desktop Software Versions                                                                                  │
# │                                                                                                                                    │
# │         This is a list of known Windows EXE Files as of the latest headless run of the `check_for_new_manifest_file` script.       │
# │                                                                                                                                    │
# │         This list is not used by the `download_specific_desktop_version` script.                                                   │
# │         That script reads the Manifest Files themselves.                                                                           │
# │                                                                                                                                    │
# │         This Utility has two purposes:                                                                                             │
# │                                                                                                                                    │
# │             1. To ensure links are populate in search engine results                                                               │
# │                when searching for Sonos Manifest Files and Sonos Windows Desktop software downloads.                               │
# │                                                                                                                                    │
# │                The hope is to make things easier for the next engineer or user who needs these files.                              │
# │                                                                                                                                    │
# │             2. To provide a quick reference to Versions and the EXE URL.                                                           │
# │                                                                                                                                    │
# │                A Python Dictionary is arguably easier to read then XML.                                                            │
# │                                                                                                                                    │
# ╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯



known_windows_versions = {
    '34.16-37101': 'http://update-firmware.sonos.com/firmware/Prod/34.16-37101-v7.1-nzhemz-LR-1/34.16-37101-1-3.exe',
    '36.4-41272': 'http://update-firmware.sonos.com/firmware/Gold/36.4-42130-v7.3-atqtwy-GA-1/36.4-41272-1-3.exe',
    '57.3-79060': 'http://update-firmware.sonos.com/firmware/Prod/57.3-79200-v11.2.2-vjulqe-GA-1/57.3-79060-1-3.exe',
    '57.5-87010': 'http://update-firmware.sonos.com/firmware/Prod/57.5-87010-v11.2.6-aocdfj-GA-1/57.5-87010-1-3.exe',
    '57.9-23010': 'http://update-firmware.sonos.com/firmware/Prod/57.9-23010-v11.2.13-ykeqad-GA-1/57.9-23010-1-3.exe',
    '57.14-37030': 'http://update-firmware.sonos.com/firmware/Prod/57.14-37030-v11.7-oxmdyztc-GA-1/57.14-37030-1-3.exe',
    '57.15-39070': 'http://update-firmware.sonos.com/firmware/Prod/57.15-39070-v11.8-vghahcgk-GA-1/57.15-39070-1-3.exe',
    '57.18-44230': 'http://update-firmware.sonos.com/firmware/Prod/57.18-44230-v11.11-rdiahrpn-GA-1/57.18-44230-1-3.exe',
    '57.19-46310': 'http://update-firmware.sonos.com/firmware/Prod/57.19-46310-v11.12-rozcvdwa-GA-1/57.19-46310-1-3.exe',
    '57.21-50280': 'http://update-firmware.sonos.com/firmware/Prod/57.21-50280-v11.14-LGeb8h0Gma-GA-1/57.21-50280-1-3.exe',
    '57.22-59130': 'http://update-firmware.sonos.com/firmware/Prod/57.22-59130-v11.15-72ynP0v9lu-GA-2/57.22-59130-1-3.exe',
    '57.22-67080': 'http://update-firmware.sonos.com/firmware/Prod/57.22-67080-v11.15.4-yNhAXS5QQR-SP-6/57.22-67080-1-3.exe',
    '57.22-68080': 'http://update-firmware.sonos.com/firmware/Prod/57.22-68080-v11.15.6-NUPz7mPXln-SP-8/57.22-68080-1-3.exe',
    '57.23-74170': 'http://update-firmware.sonos.com/firmware/Prod/57.23-74170-v11.16.1-DILU1Q33hC-GA-1/57.23-74170-1-3.exe',
    '57.23-83121': 'http://update-firmware.sonos.com/firmware/Prod/57.23-83121-v11.16.2-40G2W5Dpkq-GA-1/57.23-83121-1-3.exe',
    '62.1-86220': 'http://update-firmware.sonos.com/firmware/Prod/62.1-86220-v13.0-mtbvge-GA-1/62.1-86220-1-3.exe',
    '63.2-90210': 'http://update-firmware.sonos.com/firmware/Prod/63.2-90210-v13.1.4-jaffit-GA-1/63.2-90210-1-3.exe',
    '64.3-19080': 'http://update-firmware.sonos.com/firmware/Prod/64.3-19080-v13.2-qelzft-LR-1/64.3-19080-1-3.exe',
    '64.3-21150': 'http://update-firmware.sonos.com/firmware/Prod/64.3-21150-v13.2.3-hkzgqn-LR-1/64.3-21150-1-3.exe',
    '65.1-21040': 'http://update-firmware.sonos.com/firmware/Prod/65.1-21040-v13.3-maswnk-GA-1/65.1-21040-1-3.exe',
    '66.4-23090': 'http://update-firmware.sonos.com/firmware/Prod/66.4-23090-v13.4-xgqmdq-GA-1/66.4-23090-1-3.exe',
    '67.1-27100': 'http://update-firmware.sonos.com/firmware/Prod/67.1-27100-v14.4-bjaiyg-GA-1/67.1-27100-1-3.exe',
    '68.2-28040': 'http://update-firmware.sonos.com/firmware/Prod/68.2-28040-v14.6-tksirh-GA-1/68.2-28040-1-3.exe',
    '70.1-34112': 'http://update-firmware.sonos.com/firmware/Prod/70.1-34112-v14.18-imaqiycw-GA-1/70.1-34112-1-3.exe',
    '70.3-35070': 'http://update-firmware.sonos.com/firmware/Prod/70.3-35070-v14.19-epqbkaso-GA-1/70.3-35070-1-3.exe',
    '73.0-41050': 'http://update-firmware.sonos.com/firmware/Prod/73.0-41050-v15.4-iwkvpnqy-GA-1/73.0-41050-1-3.exe',
    '73.0-42060': 'http://update-firmware.sonos.com/firmware/Prod/73.0-42060-v15.5-eqsrsbpq-GA-1/73.0-42060-1-3.exe',
    '74.0-43110': 'http://update-firmware.sonos.com/firmware/Prod/74.0-43110-v15.6-srahdpcj-GA-1/74.0-43110-1-3.exe',
    '75.1-46030': 'http://update-firmware.sonos.com/firmware/Prod/75.1-46030-v15.9-irbxsaud-GA-1/75.1-46030-1-3.exe',
    '76.2-47270': 'http://update-firmware.sonos.com/firmware/Prod/76.2-47270-v15.11-zypefwbr-GA-1/76.2-47270-1-3.exe',
    '77.4-49290': 'http://update-firmware.sonos.com/firmware/Prod/77.4-49290-v16.0-IkQJJWUcVE-GA-1/77.4-49290-1-3.exe',
    '78.1-51030': 'http://update-firmware.sonos.com/firmware/Prod/78.1-51030-v16.1-nvasc21FQF-GA-1/78.1-51030-1-3.exe',
    '79.0-52294': 'http://update-firmware.sonos.com/firmware/Prod/79.0-52294-v16.2-nAtvycichO-GA-1/79.0-52294-1-3.exe',
    '79.1-53290': 'http://update-firmware.sonos.com/firmware/Prod/79.1-53290-v16.2-6T0nrTOYJg-SP-1/79.1-53290-1-3.exe',
    '80.1-55014': 'http://update-firmware.sonos.com/firmware/Prod/80.1-55014-v16.3-xqkmivn9QB-GA-1/80.1-55014-1-3.exe',
    '80.1-56190': 'http://update-firmware.sonos.com/firmware/Dev/80.1-56190-v16.3.3-2rZ4DF8eqv-RC-2/80.1-56190-1-3.exe',
    '81.1-58074': 'http://update-firmware.sonos.com/firmware/Prod/81.1-58074-v16.4.2-R3MV5bKh64-GA-1/81.1-58074-1-3.exe',
    '81.1-58210': 'http://update-firmware.sonos.com/firmware/Prod/81.1-58210-v16.4.4-mXM1doJeKr-GA-2/81.1-58210-1-3.exe',
    '82.2-59204': 'http://update-firmware.sonos.com/firmware/Prod/82.2-59204-v16.5-tNGSLOBaIg-GA-1/82.2-59204-1-3.exe',
    '82.3-60160': 'http://update-firmware.sonos.com/firmware/Prod/82.3-60160-v16.5.1-BMh6lQokUO-GA-1/82.3-60160-1-3.exe',
    '83.1-61210': 'http://update-firmware.sonos.com/firmware/Prod/83.1-61210-v16.6-m4BvN2Mx7s-GA-1/83.1-61210-1-3.exe',
    '84.1-63110': 'http://update-firmware.sonos.com/firmware/Prod/84.1-63110-v16.7-20BaICzCKO-GA-1/84.1-63110-1-3.exe',
    '85.0-64200': 'http://update-firmware.sonos.com/firmware/Dev/85.0-64200-v17.0-2dVdiIkMSm-RC-1/85.0-64200-1-3.exe',
    '90.0-65110': 'http://update-firmware.sonos.com/firmware/Dev/90.0-65110-v17.2-whwYLjEZmn-Alpha-4/90.0-65110-1-3.exe',
    '90.0-67171': 'http://update-firmware.sonos.com/firmware/Prod/90.0-67171-v17.2-ZethjbGivZ-GA-1/90.0-67171-1-3.exe',
    '90.0-67300': 'http://update-firmware.sonos.com/firmware/Prod/90.0-67300-v17.2.1-Lp7WoQPkxr-RC-1/90.0-67300-1-3.exe',
    '90.0-68190': 'http://update-firmware.sonos.com/firmware/Prod/90.0-68190-v17.2.2-y0RcLefNNu-RC-1/90.0-68190-1-3.exe',
    '90.0-75190': 'http://update-firmware.sonos.com/firmware/Prod/90.0-75190-v17.2.3-lDpGfsxQdy-RC-5/90.0-75190-1-3.exe',
    '90.0-77070': 'http://update-firmware.sonos.com/firmware/Prod/90.0-77070-v17.2.3-rT0797IawE-RC-6/90.0-77070-1-3.exe'
}


