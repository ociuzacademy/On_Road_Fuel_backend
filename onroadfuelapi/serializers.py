from rest_framework import serializers
from onroadfuelapi.models import*
from onroadfuels.models import*

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = tb_user_register
        fields = '__all__'

    def create(self, validated_data):
        user = tb_user_register.objects.create(**validated_data)
        user.usr_id = str(user.id)   # save auto id into usr_id
        user.save()
        return user


class FuelRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = tb_fuel_register
        fields = '__all__'

    def create(self, validated_data):
        fuel = tb_fuel_register.objects.create(**validated_data)
        fuel.fuel_id = str(fuel.id)   # save auto-generated id into fuel_id
        fuel.save()
        return fuel

class ProdectSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_add_prdct
		fields='__all__'

class BuyProdectSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_buy_prdct
		fields='__all__'

class OrderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = tb_buy_prdct
        fields = ['id', 'type', 'price' ,'date', 'time']		
	
# class LocationSerializer(serializers.ModelSerializer):
# 	class Meta:
# 		model=tb_location
# 		fields='__all__'

# class FuelLocationSerializer(serializers.ModelSerializer):
# 	class Meta:
# 		model=tb_fuel_location
# 		fields='__all__'


class UserLocationUpdateSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_user_register
		fields=('usr_loc',)
		
class FuelLocationUpdateSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_fuel_register
		fields=('fuel_loc',)
		
class DeliveryStatusSerializer(serializers.ModelSerializer):
	class Meta:
		model=tb_buy_prdct
		fields=('dlvry_status',)
		
# class DeliveryCompletedSerializer(serializers.ModelSerializer):
# 	class Meta:
# 		model=tb_booking
# 		fields=('dlvry_cmpltd',)


