from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    groups = request.user.groups.values_list('name', flat=True)

    return Response({
        'message': 'Giriş uğurludur!',
        'username': request.user.username,
        'roles': list(groups),
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_only(request):
    if not (request.user.is_superuser or request.user.groups.filter(name='Admin').exists()):
        return Response(
            {'error': 'Bu səhifəyə yalnız Admin daxil ola bilər!'},
            status=403
        )

    return Response({
        'message': 'Admin panelinə xoş gəlmisiniz!'
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def teacher_only(request):
    if not request.user.groups.filter(name='Teacher').exists():
        return Response(
            {'error': 'Bu səhifəyə yalnız Teacher daxil ola bilər!'},
            status=403
        )

    return Response({
        'message': 'Müəllim bölməsinə xoş gəlmisiniz!'
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def student_only(request):
    if not request.user.groups.filter(name='Student').exists():
        return Response(
            {'error': 'Bu səhifəyə yalnız Student daxil ola bilər!'},
            status=403
        )

    return Response({
        'message': 'Tələbə bölməsinə xoş gəlmisiniz!'
    })