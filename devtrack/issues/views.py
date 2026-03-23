from django.shortcuts import render

# Create your views here.
import json
import os
from datetime import datetime

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

REPORTERS_FILE = os.path.join(BASE_DIR, 'reporters.json')
ISSUES_FILE = os.path.join(BASE_DIR, 'issues.json')


# ---------- Helper ----------
def read_json(file):
    if not os.path.exists(file):
        return []
    with open(file, 'r') as f:
        return json.load(f)


def write_json(file, data):
    with open(file, 'w') as f:
        json.dump(data, f, indent=4)


# ===========================
# REPORTERS API
# ===========================
@api_view(['GET', 'POST'])
def reporters_api(request):

    if request.method == 'POST':
        data = request.data

        try:
            reporter = Reporter(
                data.get('id'),
                data.get('name'),
                data.get('email'),
                data.get('team')
            )
            reporter.validate()

            reporters = read_json(REPORTERS_FILE)
            reporters.append(reporter.to_dict())
            write_json(REPORTERS_FILE, reporters)

            return Response(reporter.to_dict(), status=201)

        except Exception as e:
            return Response({'error': str(e)}, status=400)

    # GET
    reporters = read_json(REPORTERS_FILE)
    reporter_id = request.GET.get('id')

    if reporter_id:
        for r in reporters:
            if r['id'] == int(reporter_id):
                return Response(r, status=200)
        return Response({'error': 'Reporter not found'}, status=404)

    return Response(reporters, status=200)


# ===========================
# ISSUES API
# ===========================
@api_view(['GET', 'POST'])
def issues_api(request):

    if request.method == 'POST':
        data = request.data

        try:
            # Subclass logic
            if data['priority'] == 'critical':
                issue = CriticalIssue(**data)
            elif data['priority'] == 'low':
                issue = LowPriorityIssue(**data)
            else:
                issue = Issue(**data)

            issue.validate()

            issue_dict = issue.to_dict()
            issue_dict['created_at'] = str(datetime.now())
            issue_dict['message'] = issue.describe()

            issues = read_json(ISSUES_FILE)
            issues.append(issue_dict)
            write_json(ISSUES_FILE, issues)

            return Response(issue_dict, status=201)

        except Exception as e:
            return Response({'error': str(e)}, status=400)

    # GET
    issues = read_json(ISSUES_FILE)

    issue_id = request.GET.get('id')
    status_filter = request.GET.get('status')

    if issue_id:
        for i in issues:
            if i['id'] == int(issue_id):
                return Response(i, status=200)
        return Response({'error': 'Issue not found'}, status=404)

    if status_filter:
        filtered = [i for i in issues if i['status'] == status_filter]
        return Response(filtered, status=200)

    return Response(issues, status=200)