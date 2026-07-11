import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db import get_collection
from datetime import datetime

def seed():
    freelancers = get_collection('freelancers')
    clients = get_collection('clients')
    projects = get_collection('projects')
    bids = get_collection('bids')
    contracts = get_collection('contracts')

    freelancers.drop()
    clients.drop()
    projects.drop()
    bids.drop()
    contracts.drop()

    freelancers_data = [
        {
            "freelancer_id": 101,
            "full_name": "Rahul Sharma",
            "email": "rahul@gmail.com",
            "phone": "9876543210",
            "skills": "MERN Stack, Django",
            "experience": 3,
            "hourly_rate": 20,
            "created_at": datetime.now().isoformat(),
        },
        {
            "freelancer_id": 102,
            "full_name": "Priya Patel",
            "email": "priya@gmail.com",
            "phone": "9876543211",
            "skills": "React, Node.js, MongoDB",
            "experience": 5,
            "hourly_rate": 30,
            "created_at": datetime.now().isoformat(),
        },
        {
            "freelancer_id": 103,
            "full_name": "Amit Kumar",
            "email": "amit@gmail.com",
            "phone": "9876543212",
            "skills": "Python, Django, PostgreSQL",
            "experience": 4,
            "hourly_rate": 25,
            "created_at": datetime.now().isoformat(),
        },
        {
            "freelancer_id": 104,
            "full_name": "Sneha Reddy",
            "email": "sneha@gmail.com",
            "phone": "9876543213",
            "skills": "UI/UX Design, Figma, CSS",
            "experience": 6,
            "hourly_rate": 35,
            "created_at": datetime.now().isoformat(),
        },
        {
            "freelancer_id": 105,
            "full_name": "Vikram Singh",
            "email": "vikram@gmail.com",
            "phone": "9876543214",
            "skills": "Full Stack, Angular, AWS",
            "experience": 7,
            "hourly_rate": 40,
            "created_at": datetime.now().isoformat(),
        },
    ]

    clients_data = [
        {
            "client_id": 201,
            "company_name": "Tech Solutions Pvt Ltd",
            "contact_person": "Anjali Verma",
            "email": "client@techsolutions.com",
            "phone": "9988776655",
            "location": "Bangalore",
            "created_at": datetime.now().isoformat(),
        },
        {
            "client_id": 202,
            "company_name": "Digital Innovations Inc",
            "contact_person": "Rajesh Gupta",
            "email": "rajesh@digitalinnovations.com",
            "phone": "9988776656",
            "location": "Mumbai",
            "created_at": datetime.now().isoformat(),
        },
        {
            "client_id": 203,
            "company_name": "StartUp Hub",
            "contact_person": "Meera Joshi",
            "email": "meera@startuphub.com",
            "phone": "9988776657",
            "location": "Hyderabad",
            "created_at": datetime.now().isoformat(),
        },
    ]

    projects_data = [
        {
            "project_id": 301,
            "project_title": "E-Commerce Website",
            "description": "Develop a responsive e-commerce platform with payment integration, product catalog, and admin dashboard.",
            "category": "Web Development",
            "budget": 50000,
            "deadline": "2026-08-30",
            "client_name": "Tech Solutions Pvt Ltd",
            "created_at": datetime.now().isoformat(),
        },
        {
            "project_id": 302,
            "project_title": "Mobile App for Food Delivery",
            "description": "Build a cross-platform mobile app for food ordering and delivery tracking.",
            "category": "Mobile Development",
            "budget": 75000,
            "deadline": "2026-09-15",
            "client_name": "Digital Innovations Inc",
            "created_at": datetime.now().isoformat(),
        },
        {
            "project_id": 303,
            "project_title": "Brand Identity Design",
            "description": "Create complete brand identity including logo, color palette, typography, and brand guidelines.",
            "category": "Graphic Design",
            "budget": 20000,
            "deadline": "2026-08-10",
            "client_name": "StartUp Hub",
            "created_at": datetime.now().isoformat(),
        },
        {
            "project_id": 304,
            "project_title": "SEO Optimization Campaign",
            "description": "Complete SEO audit and optimization for improved search rankings and organic traffic.",
            "category": "Digital Marketing",
            "budget": 15000,
            "deadline": "2026-08-20",
            "client_name": "Tech Solutions Pvt Ltd",
            "created_at": datetime.now().isoformat(),
        },
        {
            "project_id": 305,
            "project_title": "Blog Content Writing",
            "description": "Write 20 SEO-optimized blog posts for a tech startup blog.",
            "category": "Content Writing",
            "budget": 10000,
            "deadline": "2026-08-25",
            "client_name": "Digital Innovations Inc",
            "created_at": datetime.now().isoformat(),
        },
    ]

    bids_data = [
        {
            "bid_id": 401,
            "project_title": "E-Commerce Website",
            "freelancer_name": "Rahul Sharma",
            "bid_amount": 45000,
            "proposal": "I can complete the project in 25 days with full responsiveness and payment integration.",
            "status": "Pending",
            "created_at": datetime.now().isoformat(),
        },
        {
            "bid_id": 402,
            "project_title": "E-Commerce Website",
            "freelancer_name": "Priya Patel",
            "bid_amount": 48000,
            "proposal": "With 5 years of experience in MERN stack, I can deliver a high-quality e-commerce platform.",
            "status": "Pending",
            "created_at": datetime.now().isoformat(),
        },
        {
            "bid_id": 403,
            "project_title": "Mobile App for Food Delivery",
            "freelancer_name": "Vikram Singh",
            "bid_amount": 70000,
            "proposal": "I have built similar food delivery apps. Can deliver in 40 days with real-time tracking.",
            "status": "Accepted",
            "created_at": datetime.now().isoformat(),
        },
        {
            "bid_id": 404,
            "project_title": "Brand Identity Design",
            "freelancer_name": "Sneha Reddy",
            "bid_amount": 18000,
            "proposal": "I will create a unique and memorable brand identity that resonates with your target audience.",
            "status": "Pending",
            "created_at": datetime.now().isoformat(),
        },
        {
            "bid_id": 405,
            "project_title": "SEO Optimization Campaign",
            "freelancer_name": "Amit Kumar",
            "bid_amount": 12000,
            "proposal": "I have 4 years of SEO experience and can deliver measurable results within the deadline.",
            "status": "Rejected",
            "created_at": datetime.now().isoformat(),
        },
    ]

    contracts_data = [
        {
            "contract_id": 501,
            "project_title": "Mobile App for Food Delivery",
            "freelancer_name": "Vikram Singh",
            "client_name": "Digital Innovations Inc",
            "agreed_budget": 70000,
            "start_date": "2026-08-05",
            "end_date": "2026-09-15",
            "contract_status": "Active",
            "created_at": datetime.now().isoformat(),
        },
    ]

    freelancers.insert_many(freelancers_data)
    clients.insert_many(clients_data)
    projects.insert_many(projects_data)
    bids.insert_many(bids_data)
    contracts.insert_many(contracts_data)

    print("Database seeded successfully!")
    print(f"  Freelancers: {len(freelancers_data)}")
    print(f"  Clients: {len(clients_data)}")
    print(f"  Projects: {len(projects_data)}")
    print(f"  Bids: {len(bids_data)}")
    print(f"  Contracts: {len(contracts_data)}")


if __name__ == '__main__':
    seed()
