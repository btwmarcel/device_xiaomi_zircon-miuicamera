#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2026 btwmarcel
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

blob_fixups: blob_fixups_user_type = {
    # Surface::connect moved by one slot in Android 17 libgui
    'system_ext/lib64/libcamera_ispinterface_jni.xiaomi.so': blob_fixup()
        .binary_regex_replace(b'\x08\xad\x40\xf9', b'\x08\xa9\x40\xf9'),
    'system_ext/lib64/libcamera_algoup_jni.xiaomi.so': blob_fixup()
        .binary_regex_replace(b'\x08\xad\x40\xf9', b'\x08\xa9\x40\xf9'),
    'system_ext/lib64/libcamera_mianode_jni.xiaomi.so': blob_fixup()
        .binary_regex_replace(b'\x08\xad\x40\xf9', b'\x08\xa9\x40\xf9'),
}

module = ExtractUtilsModule(
    'zircon-miuicamera',
    'xiaomi',
    blob_fixups=blob_fixups,
    namespace_imports=['device/xiaomi/zircon-miuicamera', 'vendor/xiaomi/zircon'],
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
