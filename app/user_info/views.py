# /app/user_info/views.py

import string, random, base64
from email_validator  import validate_email

from django.contrib.auth.decorators import login_required, user_passes_test 

from django.core.mail       import send_mail
from django.core.files.base import ContentFile
 
from django.http      import HttpResponse, HttpResponseRedirect, JsonResponse 
from django.shortcuts import render, redirect # Added for images
from django.urls      import reverse
from django.conf      import settings
from django.contrib             import messages
from django.contrib.auth        import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User, Group

from core_utils.helpers         import is_garden_editor, DEBUG_print_request_session

from user_info.models import UserInfo
from mygarden.models  import Garden
from myplants.models  import MyPlant
from myplants.models  import MyPlantToDo
""" 
from plants.models    import MyPlant        as MyPlant_orig
from plants.models    import MyPlantLog     as MyPlantLog_orig
from plants.models    import MyPlantToDo    as MyPlantToDo_orig
from plants.models    import MyPlantComment as MyPlantComment_orig

from myplants.models  import MyPlant        as MyPlant_new
from myplants.models  import MyPlantLog     as MyPlantLog_new
from myplants.models  import MyPlantToDo    as MyPlantToDo_new
from myplants.models  import MyPlantComment as MyPlantComment_new
 """
from .forms import UserEditForm
from .forms import UserProfileForm, UserLoginForm, UserPwdResetForm, EmailVerificationForm

# User sign-up, login, and logout views

def user_profile_step1(request):
    """ Render the User Profile Page for Gateway Gardens app """
    if request.user.is_authenticated:
        profile_creation = False
    else:
        profile_creation = True

    if request.method == "POST":
        form = UserProfileForm(request.POST)
        if form.is_valid():
            # ----------------------------------------------------------------------
            # Get profile information from request
            # ----------------------------------------------------------------------
            profile_username   = form.cleaned_data.get('profile_username')
            profile_password_1 = form.cleaned_data.get('profile_password_1')
            profile_password_2 = form.cleaned_data.get('profile_password_2')
            profile_email      = form.cleaned_data.get('profile_email')
            profile_first_name = form.cleaned_data.get('profile_first_name')
            profile_last_name  = form.cleaned_data.get('profile_last_name')
            if 'profile_photo' in request.FILES:
                profile_photo = request.FILES['profile_photo']
                # Read binary and encode to base64 string for session storage
                profile_photo_encoded = base64.b64encode(profile_photo.read()).decode('utf-8')
            # ----------------------------------------------------------------------
            # Input validation
            # ----------------------------------------------------------------------
            profile_error_message = ""
            USERNAME_ALLOWED_CHARS  = set(string.ascii_letters + string.digits + "-")
            PASSWORD_ALLOWED_CHARS  = set(string.ascii_letters + string.digits + "!@#$&")
            FIRSTNAME_ALLOWED_CHARS = set(string.ascii_letters + "-")
            LASTNAME_ALLOWED_CHARS  = set(string.ascii_letters + "-")
            # Input validation - Username
            if (profile_error_message == ""):
                profile_error_message = username_validation(profile_creation, profile_username, USERNAME_ALLOWED_CHARS)
            # Input validation - Passwords
            if (profile_error_message == ""):
                profile_error_message = password_validation(profile_password_1, PASSWORD_ALLOWED_CHARS)
            if (profile_error_message == ""):
                profile_error_message = password_validation(profile_password_2, PASSWORD_ALLOWED_CHARS)
            if (profile_error_message == ""):
                profile_error_message = password_match(profile_password_1, profile_password_2)
            # Input validation - email
            if (profile_error_message == ""):
                profile_error_message = email_validation(profile_creation, profile_email)
            # Input validation - first name
            if (profile_error_message == ""):
                profile_error_message = firstname_validation(profile_first_name, FIRSTNAME_ALLOWED_CHARS)
            # Input validation - last name
            if (profile_error_message == ""):
                profile_error_message = lastname_validation(profile_last_name, LASTNAME_ALLOWED_CHARS)
            # ----------------------------------------------------------------------
            # If there is a profile error send message back to client.
            # Else if all profile inputs are valid:
            # 1. Generate MFA code
            # 2. Store user profile inputs in session
            # 3. email MFA code to user 
            # 4. Inform client to open MFA modal
            # ----------------------------------------------------------------------
            if (profile_error_message != ""):
                # Return failure status to client
                response_data = {
                    'status': 'failure',
                    'message': profile_error_message,
                }
                return JsonResponse(response_data)
            else:
                # Generate a random 6-digit OTP code
                otp_code = str(random.randint(100000, 999999))
                print("INFO: MFA code =", otp_code)
                # Store pending user data and OTP in the session (expire in 10 minutes)
                if 'profile_photo' in request.FILES:
                    request.session['pending_user'] = {
                                                        'profile_username'      : profile_username,
                                                        'profile_email'         : profile_email,
                                                        'profile_password_1'    : profile_password_1,
                                                        'profile_first_name'    : profile_first_name,
                                                        'profile_last_name'     : profile_last_name,
                                                        'profile_photo_encoded' : profile_photo_encoded,
                                                        'profile_photo_name'    : profile_photo.name,
                                                        'otp_code'              : otp_code,
                    }
                else:
                    request.session['pending_user'] = {
                                                        'profile_username'   : profile_username,
                                                        'profile_email'      : profile_email,
                                                        'profile_password_1' : profile_password_1,
                                                        'profile_first_name' : profile_first_name,
                                                        'profile_last_name'  : profile_last_name,
                                                        'otp_code'          : otp_code,
                    }
                request.session.set_expiry(600)
                DEBUG_print_request_session(request)
                # Send the code via email
                send_mail(
                    subject='Your Verification Code',
                    message=f'Your OTP code is {otp_code}',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[profile_email],
                )
                # Return email validation code request to client
                response_data = {
                    'status' : 'email-validation',
                    'message': 'email validation code sent'
                }
                return JsonResponse(response_data)
    else:
        form = UserProfileForm()
        # User profile update or creation
        if request.user.is_authenticated:
            # Obtain the user's saved configuration information
            user_info = request.user.userinfo
            form = UserProfileForm(initial = { 'profile_username'   : request.user.username,
                                               'profile_email'      : request.user.email,
                                               'profile_first_name' : request.user.first_name,
                                               'profile_last_name'  : request.user.last_name
                                             })
            context = { 'form' : form, 'user_info' : user_info }
        else:
            form = UserProfileForm()
            context = { 'form' : form }
        messages.error(request, "")
        return render(request, 'user_info/user_profile_modal_step1.html', context)
  
def user_profile_step2(request):
    """ AR: fill this in """

    if request.user.is_authenticated:
        profile_creation = False
    else:
        profile_creation = True

    pending_data = request.session.get('pending_user')

    if not pending_data:
        messages.error(request, 'No registration session found. Please register again.')
        return render(request, 'general/index.html')
    
    if request.method == "POST":
        form = EmailVerificationForm(request.POST)
        if form.is_valid():
            entered_code = form.cleaned_data.get('entered_code')
            # ----------------------------------------------------------------------
            # If the user entered the MFA code correctly, setup the user
            # ----------------------------------------------------------------------
            if entered_code == pending_data['otp_code']:
                # Retrieve the user information from the session setup in step 1
                profile_username        = pending_data['profile_username']
                profile_password_1      = pending_data['profile_password_1']
                profile_email           = pending_data['profile_email']
                profile_first_name      = pending_data['profile_first_name']
                profile_last_name       = pending_data['profile_last_name']
                if 'profile_photo_name' in  pending_data:
                    profile_photo_name      = pending_data['profile_photo_name']
                    # Decode base64 back to binary
                    profile_photo_unencoded =  base64.b64decode(pending_data['profile_photo_encoded'])
                    # Create a Django ContentFile
                    profile_photo_obj = ContentFile(profile_photo_unencoded, name=profile_photo_name)
                else:
                    profile_photo_obj = None
                #
                if profile_creation:
                    user = User.objects.create_user(profile_username, profile_email, profile_password_1)
                    user.first_name = profile_first_name
                    user.last_name  = profile_last_name
                    user.save()
                else:
                    user = User.objects.get(username = request.user.username)
                    user.username = profile_username
                    user.set_password("profile_password_1")
                    user.email    = profile_email
                    user.first_name = profile_first_name
                    user.last_name  = profile_last_name
                    user.save()
                    # Only update password if it was changed
                    # Keep user logged if if password was changed
                    new_password = "profile_password_1"
                    # Only update if the password is actually different
                    if not user.check_password(new_password):
                        user.set_password(new_password)
                    user.save()
                    update_session_auth_hash(request, user)
                #
                if profile_creation:
                    # Add the user to the "Gardener" group - default
                    group = Group.objects.get(name='Gardener')
                    group.user_set.add(user)
                    # Create a Garden object for the user
                    garden = Garden()
                    garden.owner = profile_username
                    garden.name  = profile_username + "'s Garden"
                    garden.save()
                    # Create a UserInfo object for the user
                    user_info = UserInfo()
                    user_info.user = user
                    if profile_photo_obj is not None and profile_photo_obj != "":
                        user_info.profile_photo = profile_photo_obj
                    user_info.save()
                else:
                    # Obtain the user's saved configuration information
                    user_info = request.user.userinfo
                    if profile_photo_obj is not None and profile_photo_obj != "":
                        user_info.profile_photo = profile_photo_obj
                    user_info.save()
                
                # Clean up session
                del request.session['pending_user']
                # Return success status to client
                if profile_creation:
                    response_data = {
                        'status'  : 'user-creation-success',
                        'message' : 'User creation successful',
                    }
                else:
                    response_data = {
                        'status'  : 'user-profile-update-success',
                        'message' : 'User profile update successful',
                    }
                return JsonResponse(response_data)
            else:
                response_data = {
                    'status'  : 'authentication-failure',
                    'message' : 'User authentication failed',
                }
                return JsonResponse(response_data)
    else:
        form = EmailVerificationForm()
        context = { 'form' : form }
        return render(request, 'user_info/user_profile_modal_step2.html', context)

def user_profile_mfa(request):
    """ Provide new authorization code """
    session_data = request.session.get('pending_user')
    if not session_data:
        messages.error(request, 'No registration session found. Please register again.')
        # return redirect('register_view')
        return render(request, 'general/index.html')
    
    if request.method == 'GET':
        # Generate a random 6-digit OTP code
        otp_code = str(random.randint(100000, 999999))
        print("INFO: otp_code = ", otp_code)
        # Store pending user OTP in the current session (expire in 10 minutes)
        request.session['pending_user']['otp_code'] = otp_code
        # Force Django to save the changes
        request.session.modified = True 
        # Reset expiration for 10 minutes
        request.session.set_expiry(600)
        DEBUG_print_request_session(request)
        # Retrieve all data for the current session
        session_data = request.session.get('pending_user')
        
        # Send the code via email
        profile_email = session_data['profile_email']
        send_mail(
            subject='Your Verification Code',
            message=f'Your OTP code is {otp_code}',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[profile_email],
        )
        response_data = {
            'status' : 'auth-code-resent',
            'message': 'Authentication code sent via email'
        }
        return JsonResponse(response_data)
    else:
        response_data = {
            'status' : 'auth-code-failure',
            'message': 'Authentication code failure'
        }
        return JsonResponse(response_data)
   
def user_pwd_rst_step1(request):
    """ Render the User Password Reset Page for Gateway Gardens app """
    if request.method == "POST":
        form = UserPwdResetForm(request.POST)
        if form.is_valid():
            # ----------------------------------------------------------------------
            # Get password reset information from request
            # ----------------------------------------------------------------------
            pwd_rst_password_1 = form.cleaned_data.get('pwd_rst_password_1')
            pwd_rst_password_2 = form.cleaned_data.get('pwd_rst_password_2')
            pwd_rst_email      = form.cleaned_data.get('pwd_rst_email')
            # ----------------------------------------------------------------------
            # Input validation
            # ----------------------------------------------------------------------
            pwd_rst_error_message = ""
            PASSWORD_ALLOWED_CHARS  = set(string.ascii_letters + string.digits + "!@#$&")
            # Input validation - Passwords
            if (pwd_rst_error_message == ""):
                pwd_rst_error_message = password_validation(pwd_rst_password_1, PASSWORD_ALLOWED_CHARS)
            if (pwd_rst_error_message == ""):
                pwd_rst_error_message = password_validation(pwd_rst_password_2, PASSWORD_ALLOWED_CHARS)
            if (pwd_rst_error_message == ""):
                pwd_rst_error_message = password_match(pwd_rst_password_1, pwd_rst_password_2)
            # Input validation - email
            try:
                emailinfo = validate_email(pwd_rst_email, check_deliverability=False)
                pwd_rst_email= emailinfo.normalized
            except:
                pwd_rst_error_message = "invalid e-mail address"
            # ----------------------------------------------------------------------
            # If all password reset inputs are valid:
            # 1. Generate MFA code
            # 2. Store user password input and MFA code in session
            # 3. email MFA code to user 
            # 4. Inform client to open MFA modal
            # ----------------------------------------------------------------------
            if (pwd_rst_error_message != ""):
                print("INFO: input validation failure")
                # Return failure status to client
                response_data = {
                    'status': 'failure',
                    'message': pwd_rst_error_message,
                }
                return JsonResponse(response_data)
            else:
                print("INFO: input validation success")
                # Generate a random 6-digit OTP code
                otp_code = str(random.randint(100000, 999999))
                print("INFO: MFA code =", otp_code)
                request.session['pending_user'] = { 'pwd_rst_password_1' : pwd_rst_password_1 }
                request.session['pending_user'] = { 'pwd_rst_email'      : pwd_rst_email }
                request.session['pending_user'] = { 'otp_code'           : otp_code }

                request.session['pending_user'] = {
                    'pwd_rst_email'      : pwd_rst_email,
                    'pwd_rst_password_1' : pwd_rst_password_1,
                    'otp_code'           : otp_code
                }

                request.session.set_expiry(600)
                DEBUG_print_request_session(request)
                # Send the code via email
                send_mail(
                    subject='Your Verification Code',
                    message=f'Your OTP code is {otp_code}',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[pwd_rst_email],
                )
                # Return email validation code request to client
                response_data = {
                    'status' : 'email-validation',
                    'message': 'email validation code sent'
                }
                return JsonResponse(response_data)
    else:
        form = UserPwdResetForm()
        context = { 'form' : form }
        return render(request, 'user_info/pwd_rst_modal_step1.html', context)

def user_pwd_rst_step2(request):
    """ AR: fill this in """

    pending_data = request.session.get('pending_user')

    if not pending_data:
        messages.error(request, 'No registration session found. Please register again.')
        return render(request, '')

    if request.method == "POST":
        form = EmailVerificationForm(request.POST)
        if form.is_valid():
            entered_code = form.cleaned_data.get('entered_code')
            # ----------------------------------------------------------------------
            # If the user entered the MFA code correctly, setup the user
            # ----------------------------------------------------------------------
            if entered_code == pending_data['otp_code']:
                # Retrieve the user information from the session setup in step 1
                pwd_rst_password_1 = pending_data['pwd_rst_password_1']
                pwd_rst_email      = pending_data['pwd_rst_email']
                #
                user = User.objects.get(email = pwd_rst_email)
                user.set_password(pwd_rst_password_1)
                user.save()
                #
                update_session_auth_hash(request, user)
                # Clean up session
                del request.session['pending_user']
                # Return success status to client
                response_data = {
                    'status'  : 'pwd_rst-success',
                    'message' : 'User password reset successful',
                }
                return JsonResponse(response_data)
            else:
                print("INFO: user_pwd_rst_step2 - codes do not match")
                response_data = {
                    'status'  : 'pwd_rst-failure',
                    'message' : 'User password reset failed',
                }
                return JsonResponse(response_data)
    else:
        form = EmailVerificationForm()
        context = { 'form' : form }
        return render(request, 'plants/pwd_rst_modal_step2.html', context)
    
def user_pwd_rst_mfa(request):
    """ Provide new authorization code """
    pending_data = request.session.get('pending_user')
    if not pending_data:
        messages.error(request, 'No registration session found. Please register again.')
        # return redirect('register_view')
        return render(request, 'general/index.html')
    
    if request.method == 'GET':
        # Generate a random 6-digit OTP code
        otp_code = str(random.randint(100000, 999999))
        print("INFO: otp_code = ", otp_code)
        # Store pending user OTP in the current session (expire in 10 minutes)
        request.session['pending_user']['otp_code'] = otp_code
        # Force Django to save the changes
        request.session.modified = True 
        # Reset expiration for 10 minutes
        request.session.set_expiry(600)
        DEBUG_print_request_session(request)
        # Retrieve all data for the current session
        pending_data = request.session.get('pending_user')
        
        # Send the code via email
        pwd_rst_email = pending_data['pwd_rst_email']
        send_mail(
            subject='Your Verification Code',
            message=f'Your OTP code is {otp_code}',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[pwd_rst_email],
        )
        response_data = {
            'status' : 'auth-code-resent',
            'message': 'Authentication code sent via email'
        }
        return JsonResponse(response_data)
    else:
        response_data = {
            'status' : 'auth-code-failure',
            'message': 'Authentication code failure'
        }
        return JsonResponse(response_data)

def user_login(request):
    """ Render the User Login Page for Gateway Gardens app """
    if request.method == "POST":
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username   = form.cleaned_data.get('username')
            password   = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            # Login the user if they have been authenticated else indicate login failure
            if user is not None:
                login(request, user)
                request.session.set_expiry(600)
                DEBUG_print_request_session(request)
                return render(request, 'general/index.html')
            else:
                # AR: Indicate on password input form that the username and/or password was invalid
                return render(request, 'general/index.html')
    else:
        form = UserLoginForm()
        context = { 'form' : form }
        return render(request, 'user_info/user_login_modal.html', context)
    
def user_logout(request):
    """ User Logout function for Gateway Gardens app """
    logout(request)
    return render(request, 'general/index.html')

# Admin views

@login_required(redirect_field_name=None)
@user_passes_test(lambda user: user.is_superuser, login_url='general:index', redirect_field_name=None)
def user_admin(request):
    """ Render the User Admin page for Gateway Gardens app """
    users     = User.objects.all()
    context = { 'users' : users, }
    return render(request, 'user_info/user_admin.html', context)

@login_required(redirect_field_name=None)
@user_passes_test(lambda user: user.is_superuser, login_url='general:index', redirect_field_name=None)
def user_edit(request, id):
    """ Edit selected user """
    target_user      = User.objects.get(id=id)
    target_user_info = target_user.userinfo
    if request.method == "POST":
        form = UserEditForm(request.POST, request.FILES)
        if form.is_valid():
            target_user.username     = form.cleaned_data.get('username')
            target_user.email        = form.cleaned_data.get('email')
            target_user.first_name   = form.cleaned_data.get('first_name')
            target_user.last_name    = form.cleaned_data.get('last_name')
            target_user.is_active    = form.cleaned_data.get('is_active')
            target_user.is_staff     = form.cleaned_data.get('is_staff')
            target_user.is_superuser = form.cleaned_data.get('is_superuser')
            # Capture the Groups that the Target User is assigned to
            # In Django, many-to-many relationships require .set()
            # MultipleChoiceField requires that the code queries the Group objects by name before calling .set()
            group_names = form.cleaned_data.get('groups')
            groups = Group.objects.filter(name__in=group_names)
            target_user.groups.set(groups)
            # Process images - check for new image - if yes, delete any existing image
            if 'profile_photo' in request.FILES:
                if (target_user_info.profile_photo):
                    target_user_info.profile_photo.delete(save=False)
                target_user_info.profile_photo = request.FILES['profile_photo']
            # ----------------------------------------------------------------------
            # Input validation
            # ----------------------------------------------------------------------
            error_message = ""
            USERNAME_ALLOWED_CHARS  = set(string.ascii_letters + string.digits + "-")
            FIRSTNAME_ALLOWED_CHARS = set(string.ascii_letters + "-")
            LASTNAME_ALLOWED_CHARS  = set(string.ascii_letters + "-")
            # Input validation - Username
            if (error_message == ""):
                error_message = username_validation(False, target_user.username, USERNAME_ALLOWED_CHARS)
            # Input validation - email
            if (error_message == ""):
                error_message = email_validation(False, target_user.email)
            # Input validation - first name
            if (error_message == ""):
                error_message = firstname_validation(target_user.first_name, FIRSTNAME_ALLOWED_CHARS)
            # Input validation - last name
            if (error_message == ""):
                error_message = lastname_validation(target_user.last_name, LASTNAME_ALLOWED_CHARS)
            # ----------------------------------------------------------------------
            # Save inputs if there are no input errors
            # ----------------------------------------------------------------------   
            if error_message == "":
                target_user.save()
                target_user_info.save()
                # Return success status to client
                response_data = {
                    'status'  : 'user-edit-success',
                    'message' : 'User edit successful',
                }
            else:
                # Return error status to client
                response_data = {
                    'status'  : 'user-edit-error',
                    'message' : error_message,
                    }
            return JsonResponse(response_data)
    else:
        # convert string-based lists (retrieved from db) to true Python lists
        group_list = list(target_user.groups.values_list('name', flat=True))
        # group_list = string2list(target_user.groups.all())
        # Obtain the user's saved configuration information
        form = UserEditForm(initial = { 'username'     : target_user.username,
                                        'email'        : target_user.email,
                                        'first_name'   : target_user.first_name,
                                        'last_name'    : target_user.last_name,
                                        'is_active'    : target_user.is_active,
                                        'is_staff'     : target_user.is_staff,
                                        'is_superuser' : target_user.is_superuser,
                                        'groups'       : group_list,
                                        'photo'        : target_user_info.profile_photo,
                                      })
        context = { 'form'             : form,
                    'target_user'      : target_user, 
                    'target_user_info' : target_user_info}
        return render(request, 'user_info/user_edit_modal.html', context)

@login_required(redirect_field_name=None)
@user_passes_test(lambda user: user.is_superuser, login_url='general:index', redirect_field_name=None)
def user_delete(request, id):
    """ Delete selected user from the User database table """
    user = User.objects.get(id=id)
    if request.method == "POST":
        # Delete the user's "To Do" items
        MyPlantToDo.objects.filter(owner=user.username).delete()

        # Delete the user's "My Plants"
        MyPlant.objects.filter(owner = user.username).delete()

        # Delete the user's garden photos and database information
        if Garden.objects.filter(owner = user.username).exists():
            user_garden = Garden.objects.get(owner = user.username)
            for i in range(1, 9):
                image_field = getattr(user_garden, f"image_{i}", None)
                if image_field:
                    image_field.delete(save=False)
            user_garden.delete()

        # Delete the user's profile photo and auxilliary database information
        if UserInfo.objects.filter(user = user).exists():
            user_info = UserInfo.objects.get(user = user)
            if (user_info.profile_photo):
                user_info.profile_photo.delete(save=False)
            user_info.delete()
            
        # Delete the user
        user.delete()
        return HttpResponseRedirect(reverse('general:index')) 
    else:
        context = {'user': user}
        return render(request, 'user_info/user_delete_modal.html', context)

#

def username_validation(profile_creation, username, USERNAME_ALLOWED_CHARS):
    error_message = ""
    if (username == ""):
        error_message = "Username is required"
    elif profile_creation and User.objects.filter(username = username).exists():
        error_message = "Username has already been taken"
    elif (len(username) < 4):
        error_message = "Username must be at least 4 characters long"
    elif (not all(char in USERNAME_ALLOWED_CHARS for char in username)):
        error_message = "Username can only contain letters, numbers and -"
    return (error_message)
    
def password_validation(password, PASSWORD_ALLOWED_CHARS):
    error_message = ""
    if (not all(char in PASSWORD_ALLOWED_CHARS for char in password)):
        error_message = "password can only contain letters, numbers and @#$&!"
    elif (len(password) < 8):
        error_message = "password must be at least 8 characters long"
    elif not any(char.isupper() for char in password):
        error_message = "password requires at least one uppercase letter"
    elif not any(char.islower() for char in password):
        error_message = "password requires at least one lowercase letter"
    elif not any(char.isdigit() for char in password):
        error_message = "password requires at least one number"
    elif not any(char in "!@#$%^&*()(_+)" for char in password):
        error_message = "password requires at least one special character '@#$&!'"  
    return (error_message)

def password_match(password_1, password_2):
    error_message = ""
    if (password_1 != password_2):
        error_message = "passwords do not match"
    return (error_message)
    
def email_validation(profile_creation, email):
    error_message = ""
    if profile_creation and User.objects.filter(email = email).exists():
        error_message = "Email address has already been taken"
    else:
        try:
            emailinfo = validate_email(email, check_deliverability=False)
            # profile_email= emailinfo.normalized
        except:
            error_message = "Invalid e-mail address"
    return (error_message)

def firstname_validation(firstname, FIRSTNAME_ALLOWED_CHARS):
    error_message = ""
    if (firstname == ""):
        error_message = "First name is required"
    elif (not all(char in FIRSTNAME_ALLOWED_CHARS for char in firstname)):
        error_message = "First name can only contain letters, numbers and -"
    return (error_message)

def lastname_validation(lastname, LASTNAME_ALLOWED_CHARS):
    error_message = ""
    if (lastname == ""):
        error_message = "Last name is required"
    elif (not all(char in LASTNAME_ALLOWED_CHARS for char in lastname)):
        error_message = "Last name can only contain letters, numbers and -"
    return (error_message)
""" 
def myplant_db_xfer(request):
    myplants_orig = MyPlant_orig.objects.all()
    for myplant_orig in myplants_orig:
        myplant_new = MyPlant_new()

        myplant_new.plant        = myplant_orig.plant
        myplant_new.owner        = myplant_orig.owner
        myplant_new.date         = myplant_orig.date
        myplant_new.date_planted = myplant_orig.date_planted
        myplant_new.bloom_color  = myplant_orig.bloom_color
        myplant_new.bloom_start  = myplant_orig.bloom_start
        myplant_new.bloom_end    = myplant_orig.bloom_end
        myplant_new.bloom_months = myplant_orig.bloom_months
        myplant_new.location     = myplant_orig.location
        myplant_new.sun_exposure = myplant_orig.sun_exposure
        myplant_new.water_level  = myplant_orig.water_level
        myplant_new.soil_type    = myplant_orig.soil_type
        myplant_new.pH           = myplant_orig.pH
        myplant_new.happiness    = myplant_orig.happiness
        myplant_new.notes        = myplant_orig.notes
        myplant_new.status       = myplant_orig.status
        myplant_new.show         = myplant_orig.show
        myplant_new.id           = myplant_orig.id

        myplant_new.save()

        myplantlogs_orig = MyPlantLog_orig.objects.filter(myplant = myplant_orig)
        for myplantlog_orig in myplantlogs_orig:
            myplantlog_new = MyPlantLog_new()

            myplantlog_new.author    = myplantlog_orig.author
            myplantlog_new.subject   = myplantlog_orig.subject
            myplantlog_new.date      = myplantlog_orig.date
            myplantlog_new.entry     = myplantlog_orig.entry
            myplantlog_new.image_1   = myplantlog_orig.image_1
            myplantlog_new.caption_1 = myplantlog_orig.caption_1
            myplantlog_new.image_2   = myplantlog_orig.image_2
            myplantlog_new.caption_2 = myplantlog_orig.caption_2
            myplantlog_new.image_3   = myplantlog_orig.image_3
            myplantlog_new.caption_3 = myplantlog_orig.caption_3
            myplantlog_new.image_4   = myplantlog_orig.image_4
            myplantlog_new.caption_4 = myplantlog_orig.caption_4
            myplantlog_new.myplant   = myplant_new

            myplantlog_new.save()

        myplanttodos_orig = MyPlantToDo_orig.objects.filter(myplant = myplant_orig)
        for myplanttodo_orig in myplanttodos_orig:
            myplanttodo_new = MyPlantToDo_new()

            myplanttodo_new.owner      = myplanttodo_orig.owner
            myplanttodo_new.commonName = myplanttodo_orig.commonName
            myplanttodo_new.pruning    = myplanttodo_orig.pruning
            myplanttodo_new.complete   = myplanttodo_orig.complete
            myplanttodo_new.date       = myplanttodo_orig.date
            myplanttodo_new.action     = myplanttodo_orig.action
            myplanttodo_new.details    = myplanttodo_orig.details
            myplanttodo_new.repeat     = myplanttodo_orig.repeat
            myplanttodo_new.myplant    = myplant_new

            myplanttodo_new.save()

        myplantcomments_orig = MyPlantComment_orig.objects.filter(myplant = myplant_orig)
        for myplantcomment_orig in myplantcomments_orig:
            myplantcomment_new = MyPlantComment_new()

            myplantcomment_new.author  = myplantcomment_orig.author
            myplantcomment_new.date    = myplantcomment_orig.date
            myplantcomment_new.subject = myplantcomment_orig.subject
            myplantcomment_new.comment = myplantcomment_orig.comment
            myplantcomment_new.myplant = myplant_new

            myplantcomment_new.save()
        
    return HttpResponseRedirect(reverse('user_info:user_admin'))
 """