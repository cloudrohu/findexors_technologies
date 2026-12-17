from django.urls import path
from .views import home , qr_generator ,  color_code , calculator , cv_maker , note_pad

app_name = "core"

urlpatterns = [

    path("",home,name="home"),
    path("qr_generator/", qr_generator, name="qr_generator"),
    path("color_code/", color_code, name="color_code"),
    path("cv_maker/", cv_maker, name="cv_maker"),
    path("calculator/", calculator, name="calculator"),
    path("note_pad/", note_pad, name="note_pad"),

]