from django.shortcuts import render
from.models import*
from onroadfuels. models import*
from .serializers import*
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from django.db.models import F
from django.http import JsonResponse
from math import radians, sin, cos, sqrt, atan2
from django.http import JsonResponse
from rest_framework import status
from .models import tb_user_register, tb_fuel_register  
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator





@api_view(['GET'])
def get_userRegister(request):
	data=tb_user_register.objects.all()
	serializer = UserRegisterSerializer(data, many=True)
	response_data = {"data":serializer.data}
	return Response(response_data )


@api_view(['POST'])
def add_userRegister(request):
    serializer = UserRegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        response_data = {"status": "success"}
        return Response(response_data, status=status.HTTP_200_OK)
    else:
        response_data = {"status": "error"}
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)
	
	


@api_view(['POST'])
def userlogin(request):
    email = request.data.get('email')
    pswd = request.data.get('pswd')
    
    try:
        users = tb_user_register.objects.filter(email=email, pswd=pswd)
        
        if users.exists():
            user = users.first()
            
            response_data ={"data":[{
                "status": "success",
                "message": "Login successful",
                "id":user.id,
                "username": user.uname,
                "email": user.email,
                "name": user.name,
				"phone":user.phn
            }]}
            return Response(response_data)
        else:
           
            response_data =[ {"status": "error", "message": "Invalid credentials", "username": ""}]
            return Response(response_data)
    except tb_user_register.DoesNotExist:
      
        response_data = {"status": "error", "message": "Invalid credentials", "username": ""}
        return Response(response_data)



@api_view(['GET'])
def get_fuelRegister(request):
	data=tb_fuel_register.objects.all()
	serializer = FuelRegisterSerializer(data, many=True)
	response_data = {"data":serializer.data}
	return Response(response_data )


@api_view(['POST'])
def add_fuelRegister(request):
	serializer = FuelRegisterSerializer(data=request.data)
	if serializer.is_valid():
		serializer.save()
		response_data = {"status":"success"}
		return Response(response_data, status=status.HTTP_200_OK)
	else:
		response_data = {"status": "error"}
		return Response(response_data, status=status.HTTP_400_BAD_REQUEST)
	

@api_view(['POST'])
def fuel_login(request):
    email = request.data.get('email')
    pswd = request.data.get('pswd')
    
    try:
        user = tb_fuel_register.objects.get(email=email, pswd=pswd)
        
        response_data ={"data": [{
            "status": "success",
            "message": "Login successful",
            "id":user.id,
            "username": user.uname,
            "email": user.email,
            "phone": user.phn,
            "name": user.name
        }]}
        return Response(response_data)
    except tb_fuel_register.DoesNotExist:
        response_data = [{"status": "error", "message": "Invalid credentials", "username": ""}]
        return Response(response_data)

	
@api_view(['GET'])
def get_prdct(request):
	data=tb_add_prdct.objects.all()
	serializer = ProdectSerializer(data, many=True)
	response_data = {"data":serializer.data}
	return Response(response_data )
 

@api_view(['POST'])
def get_usr_order(request):
    users_id = request.data.get('users_id') 
    try:
        user_orders = tb_buy_prdct.objects.filter(users_id=users_id)
        serializer = BuyProdectSerializer(user_orders, many=True)
        response_data = {"data": serializer.data}
        return Response(response_data)
    except tb_buy_prdct.DoesNotExist:
        response_data = {"error": "User orders not found"}
        return Response(response_data, status=404)



@api_view(['POST'])
def buy_prdct(request):
	serializer = BuyProdectSerializer(data=request.data)
	if serializer.is_valid():
		serializer.save()
		response_data = {"status": "success","data":[serializer.data]}
		return Response(response_data, status=status.HTTP_200_OK)
	else:
		response_data = {"status": "error", "data":[serializer.errors]}
		return Response(response_data, status=status.HTTP_400_BAD_REQUEST)	
      
     
@api_view(['POST'])
def order_list(request):
    fuel_id = request.data.get('fuels_id') 
    data = tb_buy_prdct.objects.filter(fuels_id=fuel_id)
    serializer = BuyProdectSerializer(data, many=True)
    response_data = {"data": serializer.data}
    return Response(response_data)


@api_view(['POST'])
def delivery_status(request):
    id = request.data.get('id')
    try:
        instance = tb_buy_prdct.objects.get(id=id)
    except tb_buy_prdct.DoesNotExist:
        return Response({"error": "Object not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = DeliveryStatusSerializer(instance, data=request.data)
    print('.....',serializer)
    if serializer.is_valid():
        serializer.save()  
        response_data = {"message": "success"}
        return Response(response_data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def location(request):
    if 'id' not in request.data or 'usr_loc' not in request.data:
        response_data = {"status": "error", "message": "id and usr_loc are required in the request data"}
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    user_id = request.data['id']
    usr_loc = request.data['usr_loc']

    if ',' not in usr_loc:
        return Response(
            {"status": "error", "message": "usr_loc must be 'latitude,longitude'"},
            status=status.HTTP_400_BAD_REQUEST
        )


    try:
        user = tb_user_register.objects.get(id=user_id)
    except tb_user_register.DoesNotExist:
        response_data = {"status": "error", "message": "User not found"}
        return Response(response_data, status=status.HTTP_404_NOT_FOUND)

    serializer = UserLocationUpdateSerializer(user, data={"usr_loc": usr_loc}, partial=True)

    if serializer.is_valid():
        serializer.save()
        response_data = {"status": "success", "data": serializer.data}
        return Response(response_data, status=status.HTTP_200_OK)
    else:
        response_data = {"status": "error", "message": serializer.errors}
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def fuel_location(request):
    if 'id' not in request.data or 'fuel_loc' not in request.data:
        response_data = {"status": "error", "message": "id and fuel_loc are required in the request data"}
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    fuel_id = request.data['id']
    fuel_loc = request.data['fuel_loc']

    try:
        user = tb_fuel_register.objects.get(id=fuel_id)
    except tb_fuel_register.DoesNotExist:
        response_data = {"status": "error", "message": "User not found"}
        return Response(response_data, status=status.HTTP_404_NOT_FOUND)

    serializer = FuelLocationUpdateSerializer(user, data={"fuel_loc": fuel_loc}, partial=True)

    if serializer.is_valid():
        serializer.save()
        response_data = {"status": "success", "data": serializer.data}
        return Response(response_data, status=status.HTTP_200_OK)
    else:
        response_data = {"status": "error", "message": serializer.errors}
        return Response(response_data, status=status.HTTP_400_BAD_REQUEST)


@csrf_exempt
@api_view(['POST'])
def get_nearby_locations(request):

    usr_id = request.data.get('usr_id')

    if not usr_id:
        return JsonResponse(
            {"error": "usr_id is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        user = tb_user_register.objects.get(id=usr_id)
    except tb_user_register.DoesNotExist:
        return JsonResponse(
            {"error": "User not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if not user.usr_loc or ',' not in user.usr_loc:
        return JsonResponse(
            {"error": "User location is invalid or not set"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        lat_str, lon_str = user.usr_loc.split(',')
        user_lat = float(lat_str)
        user_lon = float(lon_str)
    except ValueError:
        return JsonResponse(
            {"error": "User location must be in 'lat,lon' format"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user_lat = radians(user_lat)
    user_lon = radians(user_lon)

    fuel_locations = []

    for fuel in tb_fuel_register.objects.all():

        if not fuel.fuel_loc or ',' not in fuel.fuel_loc:
            continue

        try:
            fuel_lat, fuel_lon = map(float, fuel.fuel_loc.split(','))
        except ValueError:
            continue

        fuel_lat = radians(fuel_lat)
        fuel_lon = radians(fuel_lon)

        dlon = fuel_lon - user_lon
        dlat = fuel_lat - user_lat
        a = sin(dlat/2)**2 + cos(user_lat) * cos(fuel_lat) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        distance = 6371 * c

        fuel_locations.append({
            "id": fuel.id,
            "name": fuel.name,
            "phone": fuel.phn,
            "distance_km": round(distance, 2),
        })

    fuel_locations.sort(key=lambda x: x["distance_km"])

    return JsonResponse({"fuel_locations": fuel_locations})


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .ai_service import predict_fuel_consumption


@api_view(['POST'])
def ai_fuel_prediction(request):
    required_fields = [
        "model_year",
        "make",
        "model",
        "vehicle_class",
        "engine_size",
        "cylinders",
        "transmission",
        "fuel_type",
        "distance_km",
        "fuel_price"
    ]

    missing = [
        field for field in required_fields
        if field not in request.data
    ]

    if missing:
        return Response(
            {
                "status": "error",
                "message": "Missing required fields",
                "fields": missing
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        vehicle = {
            "model_year": int(request.data["model_year"]),
            "make": str(request.data["make"]),
            "model": str(request.data["model"]),
            "vehicle_class": str(request.data["vehicle_class"]),
            "engine_size": float(request.data["engine_size"]),
            "cylinders": int(request.data["cylinders"]),
            "transmission": str(request.data["transmission"]),
            "fuel_type": str(request.data["fuel_type"]),
        }

        distance = float(request.data["distance_km"])
        price = float(request.data["fuel_price"])

        if (
            vehicle["model_year"] < 1900
            or vehicle["engine_size"] <= 0
            or vehicle["cylinders"] <= 0
            or distance <= 0
            or price < 0
        ):
            raise ValueError("Invalid numeric values")

        consumption = predict_fuel_consumption(vehicle)

        litres = consumption * distance / 100
        cost = litres * price

        return Response({
            "status": "success",
            "prediction": {
                "consumption_l_per_100km": consumption,
                "distance_km": distance,
                "estimated_litres": round(litres, 2),
                "fuel_price_per_litre": price,
                "estimated_cost": round(cost, 2)
            }
        })

    except (ValueError, TypeError, KeyError):
        return Response(
            {
                "status": "error",
                "message": "Invalid vehicle or journey details"
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception:
        return Response(
            {
                "status": "error",
                "message": "Prediction service is temporarily unavailable"
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )