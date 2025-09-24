"""
Multi-Agent AI endpoints demonstrating CrewAI and LangChain workflows
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
import asyncio
from datetime import datetime

from agents.crew_manager import CrewManager
from agents.research_agent import ResearchAgent
from agents.data_analysis_agent import DataAnalysisAgent
from agents.content_generation_agent import ContentGenerationAgent
from core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)

class AgentTaskRequest(BaseModel):
    """Request model for agent tasks"""
    task: str
    context: Optional[str] = None
    parameters: Optional[Dict[str, Any]] = {}

class AgentTaskResponse(BaseModel):
    """Response model for agent tasks"""
    task_id: str
    status: str
    result: Optional[Dict[str, Any]] = None
    timestamp: datetime
    agent_type: str

class MultiAgentWorkflowRequest(BaseModel):
    """Request model for multi-agent workflows"""
    workflow_type: str
    task_description: str
    agents: List[str]
    parameters: Optional[Dict[str, Any]] = {}

# In-memory task storage (use Redis in production)
task_storage = {}

@router.post("/research", response_model=AgentTaskResponse)
async def research_task(request: AgentTaskRequest, background_tasks: BackgroundTasks):
    """Execute research agent task"""
    task_id = f"research_{datetime.utcnow().timestamp()}"
    
    try:
        logger.info("Starting research task", task_id=task_id, task=request.task)
        
        # Initialize research agent
        research_agent = ResearchAgent()
        
        # Execute task in background
        background_tasks.add_task(
            execute_research_task,
            task_id,
            research_agent,
            request.task,
            request.context,
            request.parameters
        )
        
        # Store initial task status
        task_storage[task_id] = {
            "status": "processing",
            "agent_type": "research",
            "task": request.task,
            "timestamp": datetime.utcnow()
        }
        
        return AgentTaskResponse(
            task_id=task_id,
            status="processing",
            timestamp=datetime.utcnow(),
            agent_type="research"
        )
        
    except Exception as e:
        logger.error("Research task failed", task_id=task_id, error=str(e))
        raise HTTPException(status_code=500, detail=f"Research task failed: {str(e)}")

@router.post("/analyze", response_model=AgentTaskResponse)
async def analysis_task(request: AgentTaskRequest, background_tasks: BackgroundTasks):
    """Execute analysis agent task"""
    task_id = f"analysis_{datetime.utcnow().timestamp()}"
    
    try:
        logger.info("Starting analysis task", task_id=task_id, task=request.task)
        
        # Initialize analysis agent
        analysis_agent = DataAnalysisAgent()
        
        # Execute task in background
        background_tasks.add_task(
            execute_analysis_task,
            task_id,
            analysis_agent,
            request.task,
            request.context,
            request.parameters
        )
        
        # Store initial task status
        task_storage[task_id] = {
            "status": "processing",
            "agent_type": "analysis",
            "task": request.task,
            "timestamp": datetime.utcnow()
        }
        
        return AgentTaskResponse(
            task_id=task_id,
            status="processing",
            timestamp=datetime.utcnow(),
            agent_type="analysis"
        )
        
    except Exception as e:
        logger.error("Analysis task failed", task_id=task_id, error=str(e))
        raise HTTPException(status_code=500, detail=f"Analysis task failed: {str(e)}")

@router.post("/document", response_model=AgentTaskResponse)
async def document_task(request: AgentTaskRequest, background_tasks: BackgroundTasks):
    """Execute document processing agent task"""
    task_id = f"document_{datetime.utcnow().timestamp()}"
    
    try:
        logger.info("Starting document task", task_id=task_id, task=request.task)
        
        # Initialize content generation agent
        content_agent = ContentGenerationAgent()
        
        # Execute task in background
        background_tasks.add_task(
            execute_content_task,
            task_id,
            content_agent,
            request.task,
            request.context,
            request.parameters
        )
        
        # Store initial task status
        task_storage[task_id] = {
            "status": "processing",
            "agent_type": "document",
            "task": request.task,
            "timestamp": datetime.utcnow()
        }
        
        return AgentTaskResponse(
            task_id=task_id,
            status="processing",
            timestamp=datetime.utcnow(),
            agent_type="document"
        )
        
    except Exception as e:
        logger.error("Document task failed", task_id=task_id, error=str(e))
        raise HTTPException(status_code=500, detail=f"Document task failed: {str(e)}")

@router.post("/crew-workflow", response_model=AgentTaskResponse)
async def multi_agent_workflow(request: MultiAgentWorkflowRequest, background_tasks: BackgroundTasks):
    """Execute multi-agent CrewAI workflow"""
    task_id = f"crew_{datetime.utcnow().timestamp()}"
    
    try:
        logger.info("Starting crew workflow", task_id=task_id, workflow=request.workflow_type)
        
        # Initialize crew manager
        crew_manager = CrewManager()
        
        # Execute workflow in background
        background_tasks.add_task(
            execute_crew_workflow,
            task_id,
            crew_manager,
            request.workflow_type,
            request.task_description,
            request.agents,
            request.parameters
        )
        
        # Store initial task status
        task_storage[task_id] = {
            "status": "processing",
            "agent_type": "crew",
            "workflow": request.workflow_type,
            "timestamp": datetime.utcnow()
        }
        
        return AgentTaskResponse(
            task_id=task_id,
            status="processing",
            timestamp=datetime.utcnow(),
            agent_type="crew"
        )
        
    except Exception as e:
        logger.error("Crew workflow failed", task_id=task_id, error=str(e))
        raise HTTPException(status_code=500, detail=f"Crew workflow failed: {str(e)}")

@router.get("/task/{task_id}", response_model=AgentTaskResponse)
async def get_task_status(task_id: str):
    """Get status of an agent task"""
    if task_id not in task_storage:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task_data = task_storage[task_id]
    
    return AgentTaskResponse(
        task_id=task_id,
        status=task_data["status"],
        result=task_data.get("result"),
        timestamp=task_data["timestamp"],
        agent_type=task_data["agent_type"]
    )

@router.get("/tasks")
async def list_tasks():
    """List all agent tasks"""
    return {
        "tasks": [
            {
                "task_id": task_id,
                "agent_type": data["agent_type"],
                "status": data["status"],
                "timestamp": data["timestamp"]
            }
            for task_id, data in task_storage.items()
        ]
    }

# Background task execution functions
async def execute_research_task(task_id: str, agent: ResearchAgent, task: str, context: str, parameters: Dict):
    """Execute research agent task in background"""
    try:
        result = await agent.execute(task, context, parameters)
        task_storage[task_id].update({
            "status": "completed",
            "result": result
        })
    except Exception as e:
        task_storage[task_id].update({
            "status": "failed",
            "error": str(e)
        })

async def execute_analysis_task(task_id: str, agent: DataAnalysisAgent, task: str, context: str, parameters: Dict):
    """Execute analysis agent task in background"""
    try:
        result = await agent.execute(task, context, parameters)
        task_storage[task_id].update({
            "status": "completed",
            "result": result
        })
    except Exception as e:
        task_storage[task_id].update({
            "status": "failed",
            "error": str(e)
        })

async def execute_content_task(task_id: str, agent: ContentGenerationAgent, task: str, context: str, parameters: Dict):
    """Execute document agent task in background"""
    try:
        result = await agent.execute(task, context, parameters)
        task_storage[task_id].update({
            "status": "completed",
            "result": result
        })
    except Exception as e:
        task_storage[task_id].update({
            "status": "failed",
            "error": str(e)
        })

async def execute_crew_workflow(task_id: str, crew_manager: CrewManager, workflow_type: str, 
                               task_description: str, agents: List[str], parameters: Dict):
    """Execute CrewAI workflow in background"""
    try:
        result = await crew_manager.execute_workflow(workflow_type, task_description, agents, parameters)
        task_storage[task_id].update({
            "status": "completed",
            "result": result
        })
    except Exception as e:
        task_storage[task_id].update({
            "status": "failed",
            "error": str(e)
        })