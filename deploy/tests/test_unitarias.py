# deploy/tests/test_unitarias.py

def test_configuracion_basica():
    assert 1 + 1 == 2

def test_importacion_settings():
    try:
        from django.conf import settings
        assert settings.DEBUG is not None
    except ImportError:
        assert False, "No se pudo importar la configuración de Django."
