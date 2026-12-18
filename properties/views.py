from django.shortcuts import render
from rest_framework.decorators import (api_view,permission_classes,parser_classes)
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.parsers import (MultiPartParser,FormParser,JSONParser)
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from .permissions import has_property_permission


# 1. LIST AND CREATE APARTMENTS

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def apartment_list_create(request):

    # GET ALL APARTMENTS
    if request.method == 'GET':

        if not has_property_permission(
            request.user,
            'view_all_properties'
        ):
            return Response(
                {"error": "You do not have permission to view all properties."},
                status=status.HTTP_403_FORBIDDEN
            )

        apartments = Apartment.objects.all()

        serializer = ApartmentSerializer(
            apartments,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # CREATE AN APARTMENT
    if request.method == 'POST':

        if not has_property_permission(
            request.user,
            'add_property'
        ):
            return Response(
                {"error": "You do not have permission to add apartments."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ApartmentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            apartment = serializer.save(
                landlord=request.user
            )

            return Response(
                {
                    "message": "Apartment created successfully.",
                    "apartment": ApartmentSerializer(apartment).data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# 2. RETRIEVE, UPDATE AND DELETE AN APARTMENT

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def apartment_detail(request, pk):

    try:
        apartment = Apartment.objects.get(pk=pk)

    except Apartment.DoesNotExist:
        return Response(
            {"error": "Apartment not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    # RETRIEVE ONE APARTMENT
    if request.method == 'GET':

        if not has_property_permission(
            request.user,
            'view_all_properties'
        ):
            return Response(
                {"error": "You cannot view this apartment."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ApartmentSerializer(apartment)

        return Response(serializer.data)

    # UPDATE AN APARTMENT
    elif request.method in ['PUT', 'PATCH']:

        if not has_property_permission(
            request.user,
            'change_property'
        ):
            return Response(
                {"error": "You do not have permission to update apartments."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ApartmentSerializer(
            apartment,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():

            serializer.save()

            return Response({
                "message": "Apartment updated successfully.",
                "apartment": serializer.data
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE AN APARTMENT
    elif request.method == 'DELETE':

        if not has_property_permission(
            request.user,
            'delete_property'
        ):
            return Response(
                {"error": "You do not have permission to delete apartments."},
                status=status.HTTP_403_FORBIDDEN
            )

        apartment.delete()

        return Response(
            {"message": "Apartment deleted successfully."},
            status=status.HTTP_200_OK
        )


# 3. PUBLISH AN APARTMENT

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def publish_apartment(request, pk):

    if not has_property_permission(
        request.user,
        'publish_property'
    ):
        return Response(
            {"error": "You do not have permission to publish apartments."},
            status=status.HTTP_403_FORBIDDEN
        )

    try:
        apartment = Apartment.objects.get(pk=pk)

    except Apartment.DoesNotExist:
        return Response(
            {"error": "Apartment not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    apartment.is_published = True
    apartment.save()

    return Response({
        "message": "Apartment published successfully.",
        "is_published": apartment.is_published
    })