from django.urls import path,include
from .views import *
from Payments.views import *

urlpatterns = [
    path('register_error/', reg_pg, name="reg_pg"),
    path('log_pg/log_error', log_error, name="log_error"),
    path('verify_pg/', verify_pg, name="verify_pg"),
    path('resend_code/', resend_code, name="resend_code"),
    path('log_pg/', log_pg, name="log_pg"),
    path('register/', reg_in, name="reg_in"),
    path('verify_pg/gm_send_code', gm_send_code, name="gm_send_code"),
    path('log_out/', log_out, name="log_out"),
    path("post_create/", cr_post, name="cr_post"),
    path('get_post_el/', get_post_el, name="get_post_el"),
    path('posts_page/<int:page_number>/', posts_page, name="posts_page"),
    path('del_pg/', delete_the_post, name="delete_the_post"),
    path('users_chat/<int:chat_page>/', users_chat, name="users_chat"),
    path('wallet_info/', buy_pg2, name="buy_the_post2"),
    path('wallet_info2/', buy_pg, name="buy_the_post"),
    path('users_chats/', main_chat_user, name="main_chat_user"),
    path('create_checkout_session/', create_checkout_session, name="create_checkout_session"),
    path('wallet_inf/', create_checkout, name="create_checkout"),
    path('new_status/', new_status, name="new_status"),
    path('shop_products/', gener_products, name="gener_products"),
    path('custom_signup_complete/', custom_signup_complete, name='custom_signup_complete'),
    path('signup_through_github/', signup_through_github, name='signup_through_github'),
    path('', main_pg, name="main_pg")
]