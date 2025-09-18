from django.shortcuts import render
from .serializers import UserRegistrationSerializer, UserLoginSerialization, NoteSerializer, UserNoteSerialization
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from .auth import CustomJWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.utils import aware_utcnow
from datetime import timedelta
from .models import ValidTokens, Note, User
from rest_framework_simplejwt.exceptions import TokenError


# Create your views here.
class NoteView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [CustomJWTAuthentication]
    
    def get(self, request):
        try:
           user = request.user

           note = Note.objects.filter(user=user).all()

           serializer = NoteSerializer(note, many=True)
           
           return Response(serializer.data, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        try:
            serializer = NoteSerializer(data=request.data)

            if serializer.is_valid():
                serializer.save(user=request.user)

                return Response({"msg": "Note created."}, status=status.HTTP_201_CREATED)
            
            return Response({"details": serializer.errors,"msg": "Invalid credentials or format."}, status=status.HTTP_406_NOT_ACCEPTABLE)
        
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, id):
        try:
            note = Note.objects.get(id=id)
        except Note.DoesNotExist:
            return Response({"msg": "Note does not exist."}, status=status.HTTP_204_NO_CONTENT)

        if note.user == request.user:
            serializer = NoteSerializer(data=request.data)

            if serializer.is_valid():
                try:
                    note.title, note.content = serializer.data["title"], serializer.data['content']
                    note.save()

                    return Response({"msg": "Note updated successfully."}, status=status.HTTP_201_CREATED)
                except Exception as e:
                    return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({"error": "You can't make changed to note you didn't make."}, status=status.HTTP_401_UNAUTHORIZED)

    def delete(self, request, id):
        try:
            note = Note.objects.get(pk=id)
        except Note.DoesNotExist:
            return Response({"msg": "Note not found."}, status=status.HTTP_204_NO_CONTENT)
        
        if note.user == request.user:
            try:
                note.delete()

                return Response({"msg": "Note have been successfully deleted"}, status=status.HTTP_200_OK)
            
            except Exception as e:
                return Response({"msg": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        return Response({"error": "You cannot delete note you didn't create."}, status=status.HTTP_401_UNAUTHORIZED)
    

class NoteExploreView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    authentication_classes = [CustomJWTAuthentication]

    def get(self, request):
        try:
            user = User.objects.all().prefetch_related("notes")

            serializer = UserNoteSerialization(user, many=True)

            return Response(serializer.data, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({"msg": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class ResgistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            serializers = UserRegistrationSerializer(data=request.data)

            if serializers.is_valid():
                serializers.save()

                return Response({"msg": "Registration Successfull."}, status=status.HTTP_201_CREATED)
            
            return Response({"error": serializers.errors}, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        try:
            serializers = UserLoginSerialization(data=request.data, context={'request': request})

            if serializers.is_valid():

                user = serializers.validated_data["user"]

                token = RefreshToken()

                token["user_id"] = user.id
                token["exp"] = aware_utcnow() + timedelta(days=1)

                access = token.access_token

                access["user_id"] = user.id
                access["exp"] = aware_utcnow() + timedelta(minutes=5)

                ValidTokens.objects.create(user=user, refresh_token=token)
                ValidTokens.objects.create(user=user, jti=token["jti"])
                ValidTokens.objects.create(user=user, jti=access["jti"])
                

                return Response({
                    "mgs": "Logged in Successfully.",
                    "refresh": str(token),
                    "access": str(access)
                }, status=status.HTTP_200_OK)

            else:
                return Response({
                    "msg": "Invalid credential; Cannot log in."
                }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                "msg": "We are experiencing an error now, please exercise patience while we fix it immediately.",
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [CustomJWTAuthentication]
   

    def post(self, request):
        try:
           user_token = ValidTokens.objects.filter(user=request.user)

           for token in user_token:
               rtoken = RefreshToken(token.refresh_token)
               rtoken.blacklist()
               
           user_token.delete()
           
           return Response({'msg': 'Logged out successfully.'}, status=status.HTTP_205_RESET_CONTENT)
        
        except TokenError as e:

            return Response({
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        except Exception as e:

            return Response({
                "error": "Having issue logging out.",
                "details": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
