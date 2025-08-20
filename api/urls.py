from accounts.urls import urlpatterns as account
from audit.urls import urlpatterns as audit
from catalog.urls import urlpatterns as catalog
app_name = 'api'

urlpatterns = [

]

urlpatterns += account
urlpatterns += audit
urlpatterns += catalog