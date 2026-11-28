$(call inherit-product, vendor/xiaomi/zircon-miuicamera/zircon-miuicamera-vendor.mk)

PRODUCT_SOONG_NAMESPACES += device/xiaomi/zircon-miuicamera

PRODUCT_COPY_FILES += \
     device/xiaomi/zircon-miuicamera/configs/permissions/privapp-permissions-miuicamera.xml:$(TARGET_COPY_OUT_SYSTEM_EXT)/etc/permissions/privapp-permissions-miuicamera.xml \
     device/xiaomi/zircon-miuicamera/configs/miuicamera-hiddenapi-package-allowlist.xml:$(TARGET_COPY_OUT_SYSTEM_EXT)/etc/sysconfig/miuicamera-hiddenapi-package-allowlist.xml
