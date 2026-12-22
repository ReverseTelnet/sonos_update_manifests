# ╭────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
# │                                                                                                                                    │
# │     Known Sonos macOS Desktop Software Versions                                                                                    │
# │                                                                                                                                    │
# │         This is a list of known macOS DMG Files as of the latest headless run of the `check_for_new_manifest_file` script.         │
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
# │             2. To provide a quick reference to Versions and the DMG URL.                                                           │
# │                                                                                                                                    │
# │                A Python Dictionary is arguably easier to read then XML.                                                            │
# │                                                                                                                                    │
# ╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯



known_macos_versions = {
    '28.1-86141': 'http://update-firmware.sonos.com/firmware/Prod/28.1-86141-v5.3.2-twphva-LR-1/28.1-86141-1-4.dmg',
    '34.16-37101': 'http://update-firmware.sonos.com/firmware/Prod/34.16-37101-v7.1-nzhemz-LR-1/34.16-37101-1-4.dmg',
    '36.4-41270': 'http://update-firmware.sonos.com/firmware/Gold/36.4-42130-v7.3-atqtwy-GA-1/36.4-41270-1-4.dmg',
    '38.9-46251': 'http://update-firmware.sonos.com/firmware/Prod/38.9-46251-v8.1.1-mvckho-LR-1/38.9-46251-1-4.dmg',
    '47.2-59120': 'http://update-firmware.sonos.com/firmware/Prod/47.2-59120-v9.3-fctsul-LR-1/47.2-59120-1-4.dmg',
    '57.3-79060': 'http://update-firmware.sonos.com/firmware/Prod/57.3-79200-v11.2.2-vjulqe-GA-1/57.3-79060-1-4.dmg',
    '57.5-87010': 'http://update-firmware.sonos.com/firmware/Prod/57.5-87010-v11.2.6-aocdfj-GA-1/57.5-87010-1-4.dmg',
    '57.9-23010': 'http://update-firmware.sonos.com/firmware/Prod/57.9-23010-v11.2.13-ykeqad-GA-1/57.9-23010-1-4.dmg',
    '57.14-37030': 'http://update-firmware.sonos.com/firmware/Prod/57.14-37030-v11.7-oxmdyztc-GA-1/57.14-37030-1-4.dmg',
    '57.15-39070': 'http://update-firmware.sonos.com/firmware/Prod/57.15-39070-v11.8-vghahcgk-GA-1/57.15-39070-1-4.dmg',
    '57.18-44230': 'http://update-firmware.sonos.com/firmware/Prod/57.18-44230-v11.11-rdiahrpn-GA-1/57.18-44230-1-4.dmg',
    '57.19-46310': 'http://update-firmware.sonos.com/firmware/Prod/57.19-46310-v11.12-rozcvdwa-GA-1/57.19-46310-1-4.dmg',
    '57.21-50280': 'http://update-firmware.sonos.com/firmware/Prod/57.21-50280-v11.14-LGeb8h0Gma-GA-1/57.21-50280-1-4.dmg',
    '57.22-59130': 'http://update-firmware.sonos.com/firmware/Prod/57.22-59130-v11.15-72ynP0v9lu-GA-2/57.22-59130-1-4.dmg',
    '57.22-65130': 'http://update-firmware.sonos.com/firmware/Prod/57.22-65130-v11.15.3-2TxNp6BQia-SP-5/57.22-65130-1-4.dmg',
    '57.22-67080': 'http://update-firmware.sonos.com/firmware/Prod/57.22-67080-v11.15.4-yNhAXS5QQR-SP-6/57.22-67080-1-4.dmg',
    '57.23-74170': 'http://update-firmware.sonos.com/firmware/Prod/57.23-74170-v11.16.1-DILU1Q33hC-GA-1/57.23-74170-1-4.dmg',
    '57.23-80060': 'http://update-firmware.sonos.com/firmware/Prod/57.23-80060-v11.16.2-9tmT45qD4t-SP-1/57.23-80060-1-4.dmg',
    '57.23-83121': 'http://update-firmware.sonos.com/firmware/Prod/57.23-83121-v11.16.2-40G2W5Dpkq-GA-1/57.23-83121-1-4.dmg',
    '62.1-86220': 'http://update-firmware.sonos.com/firmware/Prod/62.1-86220-v13.0-mtbvge-GA-1/62.1-86220-1-4.dmg',
    '63.2-90210': 'http://update-firmware.sonos.com/firmware/Prod/63.2-90210-v13.1.4-jaffit-GA-1/63.2-90210-1-4.dmg',
    '64.3-19080': 'http://update-firmware.sonos.com/firmware/Prod/64.3-19080-v13.2-udvsve-GA-1/64.3-19080-1-4.dmg',
    '65.1-21040': 'http://update-firmware.sonos.com/firmware/Prod/65.1-21040-v13.3-maswnk-GA-1/65.1-21040-1-4.dmg',
    '66.4-23090': 'http://update-firmware.sonos.com/firmware/Prod/66.4-23090-v13.4-xgqmdq-GA-1/66.4-23090-1-4.dmg',
    '67.1-27100': 'http://update-firmware.sonos.com/firmware/Prod/67.1-27100-v14.4-bjaiyg-GA-1/67.1-27100-1-4.dmg',
    '68.2-28040': 'http://update-firmware.sonos.com/firmware/Prod/68.2-28040-v14.6-tksirh-GA-1/68.2-28040-1-4.dmg',
    '70.1-34112': 'http://update-firmware.sonos.com/firmware/Prod/70.1-34112-v14.18-imaqiycw-GA-1/70.1-34112-1-4.dmg',
    '70.3-35070': 'http://update-firmware.sonos.com/firmware/Prod/70.3-35070-v14.19-epqbkaso-GA-1/70.3-35070-1-4.dmg',
    '73.0-41050': 'http://update-firmware.sonos.com/firmware/Prod/73.0-41050-v15.4-iwkvpnqy-GA-1/73.0-41050-1-4.dmg',
    '73.0-42060': 'http://update-firmware.sonos.com/firmware/Prod/73.0-42060-v15.5-eqsrsbpq-GA-1/73.0-42060-1-4.dmg',
    '74.0-43110': 'http://update-firmware.sonos.com/firmware/Prod/74.0-43110-v15.6-srahdpcj-GA-1/74.0-43110-1-4.dmg',
    '75.1-46030': 'http://update-firmware.sonos.com/firmware/Prod/75.1-46030-v15.9-irbxsaud-GA-1/75.1-46030-1-4.dmg',
    '76.2-47270': 'http://update-firmware.sonos.com/firmware/Prod/76.2-47270-v15.11-zypefwbr-GA-1/76.2-47270-1-4.dmg',
    '77.4-49290': 'http://update-firmware.sonos.com/firmware/Prod/77.4-49290-v16.0-IkQJJWUcVE-GA-1/77.4-49290-1-4.dmg',
    '78.1-51030': 'http://update-firmware.sonos.com/firmware/Prod/78.1-51030-v16.1-nvasc21FQF-GA-1/78.1-51030-1-4.dmg',
    '79.0-52294': 'http://update-firmware.sonos.com/firmware/Prod/79.0-52294-v16.2-nAtvycichO-GA-1/79.0-52294-1-4.dmg',
    '79.1-53290': 'http://update-firmware.sonos.com/firmware/Prod/79.1-53290-v16.2-6T0nrTOYJg-SP-1/79.1-53290-1-4.dmg',
    '80.1-55014': 'http://update-firmware.sonos.com/firmware/Prod/80.1-55014-v16.3-xqkmivn9QB-GA-1/80.1-55014-1-4.dmg',
    '80.1-56190': 'http://update-firmware.sonos.com/firmware/Dev/80.1-56190-v16.3.3-2rZ4DF8eqv-RC-2/80.1-56190-1-4.dmg',
    '81.1-58074': 'http://update-firmware.sonos.com/firmware/Prod/81.1-58074-v16.4.2-R3MV5bKh64-GA-1/81.1-58074-1-4.dmg',
    '81.1-58210': 'http://update-firmware.sonos.com/firmware/Prod/81.1-58210-v16.4.4-mXM1doJeKr-GA-2/81.1-58210-1-4.dmg',
    '82.2-59204': 'http://update-firmware.sonos.com/firmware/Prod/82.2-59204-v16.5-tNGSLOBaIg-GA-1/82.2-59204-1-4.dmg',
    '82.3-60160': 'http://update-firmware.sonos.com/firmware/Prod/82.3-60160-v16.5.1-BMh6lQokUO-GA-1/82.3-60160-1-4.dmg',
    '83.1-61210': 'http://update-firmware.sonos.com/firmware/Prod/83.1-61210-v16.6-m4BvN2Mx7s-GA-1/83.1-61210-1-4.dmg',
    '84.1-63110': 'http://update-firmware.sonos.com/firmware/Prod/84.1-63110-v16.7-20BaICzCKO-GA-1/84.1-63110-1-4.dmg',
    '85.0-64200': 'http://update-firmware.sonos.com/firmware/Dev/85.0-64200-v17.0-2dVdiIkMSm-RC-1/85.0-64200-1-4.dmg',
    '90.0-65110': 'http://update-firmware.sonos.com/firmware/Dev/90.0-65110-v17.2-whwYLjEZmn-Alpha-4/90.0-65110-1-4.dmg',
    '90.0-67171': 'http://update-firmware.sonos.com/firmware/Prod/90.0-67171-v17.2-ZethjbGivZ-GA-1/90.0-67171-1-4.dmg',
    '90.0-75190': 'http://update-firmware.sonos.com/firmware/Prod/90.0-75190-v17.2.3-lDpGfsxQdy-RC-5/90.0-75190-1-4.dmg',
    '90.0-77070': 'http://update-firmware.sonos.com/firmware/Prod/90.0-77070-v17.2.3-rT0797IawE-RC-6/90.0-77070-1-4.dmg',
    '90.0-79210': 'http://update-firmware.sonos.com/firmware/Prod/90.0-79210-v17.2.3-HBVQeC4A1l-RC-1/90.0-79210-1-4.dmg',
    '90.0-81181': 'http://update-firmware.sonos.com/firmware/Prod/90.0-81181-v17.2.4-7GphjB3HVD-RC-1/90.0-81181-1-4.dmg',
    '90.0-82050': 'http://update-firmware.sonos.com/firmware/Prod/90.0-82050-v17.2.5-vHbjDs9q4X-RC-1/90.0-82050-1-4.dmg'
}


