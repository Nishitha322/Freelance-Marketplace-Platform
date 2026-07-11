from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from bson import ObjectId
from datetime import datetime
from db import get_collection


def serialize_doc(doc):
    if doc:
        doc['_id'] = str(doc['_id'])
    return doc


def serialize_docs(docs):
    return [serialize_doc(doc) for doc in docs]


# ============================================================
# MODULE 1 - FREELANCER MANAGEMENT
# ============================================================

@api_view(['POST'])
def freelancer_add(request):
    data = request.data
    required = ['full_name', 'email', 'phone', 'skills', 'experience', 'hourly_rate']
    for field in required:
        if field not in data:
            return Response({'error': f'{field} is required'}, status=status.HTTP_400_BAD_REQUEST)

    collection = get_collection('freelancers')
    existing = collection.find_one({'email': data['email']})
    if existing:
        return Response({'error': 'Freelancer with this email already exists'}, status=status.HTTP_400_BAD_REQUEST)

    freelancer = {
        'freelancer_id': data.get('freelancer_id', 101),
        'full_name': data['full_name'],
        'email': data['email'],
        'phone': data['phone'],
        'skills': data['skills'],
        'experience': int(data['experience']),
        'hourly_rate': float(data['hourly_rate']),
        'created_at': datetime.now().isoformat(),
    }
    result = collection.insert_one(freelancer)
    freelancer['_id'] = str(result.inserted_id)
    return Response({'message': 'Freelancer registered successfully', 'freelancer': freelancer}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def freelancer_list(request):
    collection = get_collection('freelancers')
    freelancers = list(collection.find())
    return Response(serialize_docs(freelancers), status=status.HTTP_200_OK)


@api_view(['PUT'])
def freelancer_update(request, id):
    data = request.data
    collection = get_collection('freelancers')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    existing = collection.find_one({'_id': obj_id})
    if not existing:
        return Response({'error': 'Freelancer not found'}, status=status.HTTP_404_NOT_FOUND)

    update_data = {k: v for k, v in data.items() if k != '_id' and k != 'id'}
    collection.update_one({'_id': obj_id}, {'$set': update_data})
    updated = collection.find_one({'_id': obj_id})
    return Response({'message': 'Freelancer updated successfully', 'freelancer': serialize_doc(updated)}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def freelancer_delete(request, id):
    collection = get_collection('freelancers')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    result = collection.delete_one({'_id': obj_id})
    if result.deleted_count == 0:
        return Response({'error': 'Freelancer not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response({'message': 'Freelancer deleted successfully'}, status=status.HTTP_200_OK)


# ============================================================
# MODULE 2 - CLIENT MANAGEMENT
# ============================================================

@api_view(['POST'])
def client_add(request):
    data = request.data
    required = ['company_name', 'contact_person', 'email', 'phone', 'location']
    for field in required:
        if field not in data:
            return Response({'error': f'{field} is required'}, status=status.HTTP_400_BAD_REQUEST)

    collection = get_collection('clients')
    existing = collection.find_one({'email': data['email']})
    if existing:
        return Response({'error': 'Client with this email already exists'}, status=status.HTTP_400_BAD_REQUEST)

    client_doc = {
        'client_id': data.get('client_id', 201),
        'company_name': data['company_name'],
        'contact_person': data['contact_person'],
        'email': data['email'],
        'phone': data['phone'],
        'location': data['location'],
        'created_at': datetime.now().isoformat(),
    }
    result = collection.insert_one(client_doc)
    client_doc['_id'] = str(result.inserted_id)
    return Response({'message': 'Client registered successfully', 'client': client_doc}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def client_list(request):
    collection = get_collection('clients')
    clients = list(collection.find())
    return Response(serialize_docs(clients), status=status.HTTP_200_OK)


@api_view(['PUT'])
def client_update(request, id):
    data = request.data
    collection = get_collection('clients')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    existing = collection.find_one({'_id': obj_id})
    if not existing:
        return Response({'error': 'Client not found'}, status=status.HTTP_404_NOT_FOUND)

    update_data = {k: v for k, v in data.items() if k != '_id' and k != 'id'}
    collection.update_one({'_id': obj_id}, {'$set': update_data})
    updated = collection.find_one({'_id': obj_id})
    return Response({'message': 'Client updated successfully', 'client': serialize_doc(updated)}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def client_delete(request, id):
    collection = get_collection('clients')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    result = collection.delete_one({'_id': obj_id})
    if result.deleted_count == 0:
        return Response({'error': 'Client not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response({'message': 'Client deleted successfully'}, status=status.HTTP_200_OK)


# ============================================================
# MODULE 3 - PROJECT MANAGEMENT
# ============================================================

@api_view(['POST'])
def project_add(request):
    data = request.data
    required = ['project_title', 'description', 'category', 'budget', 'deadline', 'client_name']
    for field in required:
        if field not in data:
            return Response({'error': f'{field} is required'}, status=status.HTTP_400_BAD_REQUEST)

    collection = get_collection('projects')
    project = {
        'project_id': data.get('project_id', 301),
        'project_title': data['project_title'],
        'description': data['description'],
        'category': data['category'],
        'budget': float(data['budget']),
        'deadline': data['deadline'],
        'client_name': data['client_name'],
        'created_at': datetime.now().isoformat(),
    }
    result = collection.insert_one(project)
    project['_id'] = str(result.inserted_id)
    return Response({'message': 'Project posted successfully', 'project': project}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def project_list(request):
    collection = get_collection('projects')
    category = request.GET.get('category', None)
    search = request.GET.get('search', None)

    query = {}
    if category:
        query['category'] = category
    if search:
        query['$or'] = [
            {'project_title': {'$regex': search, '$options': 'i'}},
            {'description': {'$regex': search, '$options': 'i'}},
        ]

    projects = list(collection.find(query))
    return Response(serialize_docs(projects), status=status.HTTP_200_OK)


@api_view(['PUT'])
def project_update(request, id):
    data = request.data
    collection = get_collection('projects')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    existing = collection.find_one({'_id': obj_id})
    if not existing:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)

    update_data = {k: v for k, v in data.items() if k != '_id' and k != 'id'}
    collection.update_one({'_id': obj_id}, {'$set': update_data})
    updated = collection.find_one({'_id': obj_id})
    return Response({'message': 'Project updated successfully', 'project': serialize_doc(updated)}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def project_delete(request, id):
    collection = get_collection('projects')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    result = collection.delete_one({'_id': obj_id})
    if result.deleted_count == 0:
        return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response({'message': 'Project deleted successfully'}, status=status.HTTP_200_OK)


# ============================================================
# MODULE 4 - BID MANAGEMENT
# ============================================================

@api_view(['POST'])
def bid_add(request):
    data = request.data
    required = ['project_title', 'freelancer_name', 'bid_amount', 'proposal']
    for field in required:
        if field not in data:
            return Response({'error': f'{field} is required'}, status=status.HTTP_400_BAD_REQUEST)

    collection = get_collection('bids')
    bid = {
        'bid_id': data.get('bid_id', 401),
        'project_title': data['project_title'],
        'freelancer_name': data['freelancer_name'],
        'bid_amount': float(data['bid_amount']),
        'proposal': data['proposal'],
        'status': data.get('status', 'Pending'),
        'created_at': datetime.now().isoformat(),
    }
    result = collection.insert_one(bid)
    bid['_id'] = str(result.inserted_id)
    return Response({'message': 'Bid submitted successfully', 'bid': bid}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def bid_list(request):
    collection = get_collection('bids')
    project = request.GET.get('project', None)
    freelancer = request.GET.get('freelancer', None)
    bid_status = request.GET.get('status', None)

    query = {}
    if project:
        query['project_title'] = {'$regex': project, '$options': 'i'}
    if freelancer:
        query['freelancer_name'] = {'$regex': freelancer, '$options': 'i'}
    if bid_status:
        query['status'] = bid_status

    bids = list(collection.find(query))
    return Response(serialize_docs(bids), status=status.HTTP_200_OK)


@api_view(['PUT'])
def bid_update(request, id):
    data = request.data
    collection = get_collection('bids')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    existing = collection.find_one({'_id': obj_id})
    if not existing:
        return Response({'error': 'Bid not found'}, status=status.HTTP_404_NOT_FOUND)

    update_data = {k: v for k, v in data.items() if k != '_id' and k != 'id'}
    collection.update_one({'_id': obj_id}, {'$set': update_data})
    updated = collection.find_one({'_id': obj_id})
    return Response({'message': 'Bid updated successfully', 'bid': serialize_doc(updated)}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def bid_delete(request, id):
    collection = get_collection('bids')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    result = collection.delete_one({'_id': obj_id})
    if result.deleted_count == 0:
        return Response({'error': 'Bid not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response({'message': 'Bid deleted successfully'}, status=status.HTTP_200_OK)


# ============================================================
# MODULE 5 - CONTRACT MANAGEMENT
# ============================================================

@api_view(['POST'])
def contract_add(request):
    data = request.data
    required = ['project_title', 'freelancer_name', 'client_name', 'agreed_budget', 'start_date', 'end_date']
    for field in required:
        if field not in data:
            return Response({'error': f'{field} is required'}, status=status.HTTP_400_BAD_REQUEST)

    collection = get_collection('contracts')
    contract = {
        'contract_id': data.get('contract_id', 501),
        'project_title': data['project_title'],
        'freelancer_name': data['freelancer_name'],
        'client_name': data['client_name'],
        'agreed_budget': float(data['agreed_budget']),
        'start_date': data['start_date'],
        'end_date': data['end_date'],
        'contract_status': data.get('contract_status', 'Active'),
        'created_at': datetime.now().isoformat(),
    }
    result = collection.insert_one(contract)
    contract['_id'] = str(result.inserted_id)
    return Response({'message': 'Contract created successfully', 'contract': contract}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def contract_list(request):
    collection = get_collection('contracts')
    client = request.GET.get('client', None)
    freelancer = request.GET.get('freelancer', None)
    c_status = request.GET.get('status', None)

    query = {}
    if client:
        query['client_name'] = {'$regex': client, '$options': 'i'}
    if freelancer:
        query['freelancer_name'] = {'$regex': freelancer, '$options': 'i'}
    if c_status:
        query['contract_status'] = c_status

    contracts = list(collection.find(query))
    return Response(serialize_docs(contracts), status=status.HTTP_200_OK)


@api_view(['PUT'])
def contract_update(request, id):
    data = request.data
    collection = get_collection('contracts')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    existing = collection.find_one({'_id': obj_id})
    if not existing:
        return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)

    update_data = {k: v for k, v in data.items() if k != '_id' and k != 'id'}
    collection.update_one({'_id': obj_id}, {'$set': update_data})
    updated = collection.find_one({'_id': obj_id})
    return Response({'message': 'Contract updated successfully', 'contract': serialize_doc(updated)}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def contract_delete(request, id):
    collection = get_collection('contracts')
    try:
        obj_id = ObjectId(id)
    except:
        return Response({'error': 'Invalid ID'}, status=status.HTTP_400_BAD_REQUEST)

    result = collection.delete_one({'_id': obj_id})
    if result.deleted_count == 0:
        return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response({'message': 'Contract deleted successfully'}, status=status.HTTP_200_OK)


# ============================================================
# DASHBOARD STATS
# ============================================================

@api_view(['GET'])
def dashboard_stats(request):
    freelancers = get_collection('freelancers').count_documents({})
    clients = get_collection('clients').count_documents({})
    projects = get_collection('projects').count_documents({})
    bids = get_collection('bids').count_documents({})
    contracts = get_collection('contracts').count_documents({})
    active_contracts = get_collection('contracts').count_documents({'contract_status': 'Active'})
    pending_bids = get_collection('bids').count_documents({'status': 'Pending'})

    return Response({
        'freelancers': freelancers,
        'clients': clients,
        'projects': projects,
        'bids': bids,
        'contracts': contracts,
        'active_contracts': active_contracts,
        'pending_bids': pending_bids,
    })
