"""
API views for content generation and downloads.
"""
from django.http import HttpResponse, JsonResponse
from django.template.loader import render_to_string
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import json
import csv
from io import StringIO

from .content_ideas import generate_plan, get_all_categories
from .models import ContentRequest, Download


def get_client_ip(request):
    """Extract client IP address from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


@api_view(['GET'])
def categories_list(request):
    """
    GET /api/categories/
    Return list of all available categories.
    """
    categories = get_all_categories()
    return Response({
        'categories': categories,
        'count': len(categories)
    })


@api_view(['POST'])
def generate_plan_view(request):
    """
    POST /api/generate/
    Generate a 7-day content plan for the given category.

    Request body: {"category": "Fitness"}
    Response: {"category": "Fitness", "plan": [...]}
    """
    category = request.data.get('category', 'Fitness')

    # Validate category
    if category not in get_all_categories():
        return Response(
            {'error': f'Invalid category. Choose from: {", ".join(get_all_categories())}'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Generate plan
    plan = generate_plan(category)

    # Log request (optional)
    try:
        ContentRequest.objects.create(
            category=category,
            ip_address=get_client_ip(request)
        )
    except Exception as e:
        # Don't fail if logging fails
        print(f"Error logging request: {e}")

    return Response({
        'category': category,
        'plan': plan
    })


@csrf_exempt
@require_http_methods(["GET"])
def download_pdf(request):
    """
    GET /api/download/pdf/?category=Fitness
    Download content plan as PDF.

    Note: In production, verify Stripe payment before allowing download.
    """
    category = request.GET.get('category', 'Fitness')

    # Validate category
    if category not in get_all_categories():
        return JsonResponse({'error': 'Invalid category'}, status=400)

    try:
        # Import weasyprint only when needed (it's a heavy dependency)
        from weasyprint import HTML

        plan = generate_plan(category)

        # Render HTML template
        html_content = render_to_string('plan_pdf.html', {
            'plan': plan,
            'category': category
        })

        # Generate PDF
        pdf = HTML(string=html_content).write_pdf()

        # Log download
        try:
            Download.objects.create(
                category=category,
                format='pdf'
            )
        except Exception as e:
            print(f"Error logging download: {e}")

        # Return PDF response
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{category}_content_plan.pdf"'
        return response

    except ImportError:
        return JsonResponse({
            'error': 'PDF generation not available. Install weasyprint.'
        }, status=500)
    except Exception as e:
        return JsonResponse({
            'error': f'Error generating PDF: {str(e)}'
        }, status=500)


@csrf_exempt
@require_http_methods(["GET"])
def download_csv(request):
    """
    GET /api/download/csv/?category=Fitness
    Download content plan as CSV.
    """
    category = request.GET.get('category', 'Fitness')

    # Validate category
    if category not in get_all_categories():
        return JsonResponse({'error': 'Invalid category'}, status=400)

    try:
        plan = generate_plan(category)

        # Create CSV in memory
        output = StringIO()
        writer = csv.writer(output)

        # Write header
        writer.writerow(['Day', 'Content Idea'])

        # Write data
        for i, idea in enumerate(plan, 1):
            writer.writerow([f'Day {i}', idea])

        # Log download
        try:
            Download.objects.create(
                category=category,
                format='csv'
            )
        except Exception as e:
            print(f"Error logging download: {e}")

        # Return CSV response
        response = HttpResponse(output.getvalue(), content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{category}_content_plan.csv"'
        return response

    except Exception as e:
        return JsonResponse({
            'error': f'Error generating CSV: {str(e)}'
        }, status=500)


@api_view(['GET'])
def health_check(request):
    """
    GET /api/health/
    Simple health check endpoint.
    """
    return Response({
        'status': 'healthy',
        'service': 'Content Calendar Generator API'
    })
