import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from tasks.models import Task

def index(request):
    return render(request, 'index.html')

@csrf_exempt
def task_api(request):
    if request.method == 'GET':
        tasks = Task.objects.all().values('id', 'title', 'status', 'priority')
        return JsonResponse(list(tasks), safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        task = Task.objects.create(
            title=data.get('title'),
            priority=data.get('priority', 'medium')
        )
        return JsonResponse({'id': task.id, 'title': task.title, 'status': task.status, 'priority': task.priority}, status=201)

    elif request.method == 'DELETE':
        data = json.loads(request.body)
        task_id = data.get('id')
        try:
            task = Task.objects.get(id=task_id)
            task.delete()
            return JsonResponse({'success': True})
        except Task.DoesNotExist:
            return JsonResponse({'error': 'Not found'}, status=404)

    return JsonResponse({'error': 'Method not allowed'}, status=405)