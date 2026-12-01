# ✈️ AI Travel Planning Multi-Agent System

An intelligent, AI-powered travel planning application built using **LangGraph, Large Language Models (LLMs), and Model Context Protocol (MCP)**. The system uses multiple specialized agents and external tools to generate personalized travel recommendations, retrieve travel information, and create structured day-wise itineraries.

The application simplifies travel planning by combining flight information, weather updates, destination research, hotel recommendations, and itinerary generation into a unified workflow.

---

<img width="1361" height="658" alt="image" src="https://github.com/user-attachments/assets/c1f49d08-2387-448b-a8c7-d749bfd2a1e8" />


<img width="1357" height="630" alt="image" src="https://github.com/user-attachments/assets/717e0ae2-87fa-4f06-a1dc-f939f4d30c7b" />


<img width="1355" height="642" alt="image" src="https://github.com/user-attachments/assets/ec1b0176-9102-4fdd-a2c3-11db04334bd4" />

<img width="1365" height="678" alt="image" src="https://github.com/user-attachments/assets/dd693598-7674-4721-84ee-44210098ff46" />


<img width="1363" height="674" alt="image" src="https://github.com/user-attachments/assets/d289945b-d4f9-40cd-9739-90dc2f749a30" />



## 📌 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [MCP Server Integrations](#-mcp-server-integrations)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Environment Configuration](#-environment-configuration)
- [Running the Application](#-running-the-application)
- [Example User Query](#-example-user-query)
- [Sample Output](#-sample-output)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [Author](#-author)

---

## 🌍 Overview

Traditional travel planning requires users to visit multiple platforms to research destinations, compare travel options, check weather conditions, find accommodations, and organize daily activities.

This project addresses that challenge through a **Multi-Agent AI Architecture**.

Users provide a natural-language travel request, and the system processes it through a LangGraph workflow. Specialized agents handle different travel-related tasks by interacting with external MCP tools and information sources.

The collected information is then used to generate a comprehensive travel plan with destination recommendations, travel details, weather information, and a day-wise itinerary.

---

## 🚀 Key Features

### 1. Intelligent Travel Planning
- Accepts natural-language travel requests.
- Extracts destination-related information.
- Understands trip duration and travel requirements.
- Generates personalized travel recommendations.

### 2. Flight Information
- Retrieves flight-related information using AviationStack MCP tools.
- Provides airport and airline information.
- Supports flight status and schedule-related queries.

### 3. Weather Information
- Retrieves current weather conditions.
- Provides weather forecast information.
- Helps travelers prepare according to destination weather.

### 4. Hotel and Accommodation Research
- Retrieves accommodation-related information.
- Provides hotel recommendations.
- Helps users explore suitable places to stay.

### 5. Destination Research
- Uses Tavily MCP for web search and information retrieval.
- Discovers popular tourist attractions.
- Provides destination-specific travel information and recommendations.

### 6. Day-Wise Itinerary Generation
- Creates structured daily travel plans.
- Organizes sightseeing activities.
- Suggests destinations and travel routes.
- Combines information collected by specialized agents.

### 7. Multi-Agent Orchestration
- Uses LangGraph to coordinate agent execution.
- Maintains a structured workflow.
- Integrates external MCP tools.
- Uses an LLM to process user requests and generate responses.

---

## 🏗️ System
