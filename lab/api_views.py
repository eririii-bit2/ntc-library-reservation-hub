import json
from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Reservation


@csrf_exempt
def api_login(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    data = json.loads(request.body)
    user = authenticate(
        request,
        username=data.get('username'),
        password=data.get('password'),
    )

    if user is not None and user.is_staff:
        login(request, user)
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'error': 'Invalid credentials or not a staff account.'}, status=401)


def api_reservations(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    reservations = Reservation.objects.select_related('student', 'item').order_by('-created_at')
    data = [
        {
            'id': r.id,
            'student_username': r.student.username,
            'item_name': r.item.name,
            'time_slot': r.time_slot,
            'status': r.status,
        }
        for r in reservations
    ]
    return JsonResponse(data, safe=False)


@csrf_exempt
def api_update_reservation(request, pk):
    if not request.user.is_authenticated or not request.user.is_staff:
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    data = json.loads(request.body)
    action = data.get('action')
    reservation = get_object_or_404(Reservation, pk=pk)
    item = reservation.item

    if action == 'approve':
        reservation.status = 'Active'
        item.status = 'Reserved'
    elif action == 'return':
        reservation.status = 'Returned'
        item.status = 'Available'
    elif action == 'flag_damaged':
        reservation.status = 'Flagged Damaged'
        item.status = 'Damaged'
    else:
        return JsonResponse({'error': 'Unknown action'}, status=400)

    reservation.save()
    item.save()
    return JsonResponse({'status': 'ok'})