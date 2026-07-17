from typing import Protocol

from rest_framework.generics import GenericAPIView, RetrieveUpdateAPIView, CreateAPIView
from rest_framework.request import Request
from qantto_api.serializers import *
from qantto_api.pagination import CustomPagination, WelcomePagination
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken


class UserLoginAPIView(GenericAPIView):
    """
    An endpoint to authenticate existing users using their email and password.
    """

    permission_classes = (AllowAny,)
    serializer_class = UserLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data
        serializer = UserSerializer(user)
        token = RefreshToken.for_user(user)
        data = serializer.data
        data["tokens"] = {"refresh": str(token), "access": str(token.access_token)}
        return Response(data, status=status.HTTP_200_OK)


class UserLogoutAPIView(GenericAPIView):
    """
    An endpoint to logout users.
    """

    permission_classes = (IsAuthenticated,)

    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class HasRequest(Protocol):
    request = Request


class ReadAccessibleView(object):
    def get_permissions(self: HasRequest):
        if self.request.method in [
            "GET",
        ]:
            return [
                AllowAny(),
            ]
        return [
            IsAuthenticated(),
        ]


class UserCreateView(CreateAPIView):
    serializer_class = UserSerializer


class UserAPIView(RetrieveUpdateAPIView, ReadAccessibleView):
    """
    Get, Update user information
    """

    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user


class AnalyticViewSet(viewsets.ModelViewSet):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = AnalyticSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = CustomPagination

    def get_queryset(self):
        queryset = Analytic.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = Analytic.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(
            owner=self.request.user,
            createdBy=self.request.user,
            updatedBy=self.request.user,
        )


class LeadViewSet(viewsets.ModelViewSet):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = LeadSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = CustomPagination

    def get_queryset(self):
        queryset = Lead.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = Lead.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(
            owner=self.request.user,
            createdBy=self.request.user,
            updatedBy=self.request.user,
        )


class ServiceViewSet(viewsets.ModelViewSet, ReadAccessibleView):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = ServiceSerializer
    pagination_class = CustomPagination

    def get_queryset(self):
        queryset = Analytic.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = Service.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(
            owner=self.request.user,
            createdBy=self.request.user,
            updatedBy=self.request.user,
        )


class SubServiceViewSet(viewsets.ModelViewSet, ReadAccessibleView):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = SubServiceSerializer
    pagination_class = CustomPagination

    def get_queryset(self):
        queryset = SubService.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = SubService.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(
            owner=self.request.user,
            createdBy=self.request.user,
            updatedBy=self.request.user,
        )


class SectionViewSet(viewsets.ModelViewSet, ReadAccessibleView):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = SectionSerializer

    def get_queryset(self):
        queryset = Analytic.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = Analytic.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        # Get the answer data from the request data
        answer_data_list = self.request.data.get("answers")
        serializer.save(owner=self.request.user)
        # Save answers related to the question
        if answer_data_list:
            for answer_data in answer_data_list:
                Answer.objects.create(section=serializer.instance, **answer_data)


class AnswerViewSet(viewsets.ModelViewSet):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = AnswerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Answer.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = Answer.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class WelcomeViewSet(viewsets.ModelViewSet, ReadAccessibleView):
    """
    This viewset automatically provides `list`, `create`, `retrieve`,
    `update` and `destroy` actions.
    """

    serializer_class = WelcomeSerializer
    pagination_class = WelcomePagination

    def get_queryset(self):
        queryset = Welcome.objects.none()  # Default empty queryset
        if self.request.user.is_authenticated:
            user = self.request.user
            # Filter to obtain only the owned objects
            queryset = Welcome.objects.filter(owner=user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(
            owner=self.request.user,
            createdBy=self.request.user,
            updatedBy=self.request.user,
        )
