"""
Unit tests for Data Analysis Agent
"""

import pytest
import pandas as pd
import numpy as np
from unittest.mock import AsyncMock, patch, MagicMock
from datetime import datetime
from agents.data_analysis_agent import DataAnalysisAgent


class TestDataAnalysisAgent:
    """Test cases for DataAnalysisAgent class"""
    
    @pytest.fixture
    def data_analysis_agent(self):
        """Create a DataAnalysisAgent instance for testing"""
        return DataAnalysisAgent()
    
    def test_data_analysis_agent_initialization(self, data_analysis_agent):
        """Test DataAnalysisAgent initializes correctly"""
        assert data_analysis_agent is not None
        assert hasattr(data_analysis_agent, 'llm_provider')
        assert hasattr(data_analysis_agent, 'analysis_capabilities')
        
        expected_capabilities = [
            "statistical_analysis", "trend_detection", "anomaly_detection",
            "predictive_modeling", "data_visualization", "insight_generation"
        ]
        assert data_analysis_agent.analysis_capabilities == expected_capabilities
    
    @pytest.mark.asyncio
    async def test_execute_basic_analysis(self, data_analysis_agent):
        """Test basic data analysis execution"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.return_value = {
                "insights": ["Key insight 1", "Key insight 2"],
                "statistics": {"mean": 45.6, "std": 12.3, "count": 1000},
                "visualizations": ["chart1.png", "chart2.png"],
                "recommendations": ["Recommendation 1"],
                "data_quality": {"completeness": 0.95, "accuracy": 0.92},
                "data_points": 1000
            }
            
            result = await data_analysis_agent.execute("Analyze sales data")
            
            assert result["summary"] == "Data analysis completed successfully"
            assert "insights" in result
            assert "statistics" in result
            assert "visualizations" in result
            assert "recommendations" in result
            assert "data_quality" in result
            assert "metadata" in result
    
    @pytest.mark.asyncio
    async def test_execute_with_parameters(self, data_analysis_agent):
        """Test analysis execution with specific parameters"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.return_value = {
                "insights": ["Trend analysis insight"],
                "statistics": {"trend_coefficient": 0.78},
                "visualizations": ["trend_chart.png"],
                "recommendations": ["Continue monitoring trend"],
                "data_quality": {"completeness": 0.98},
                "data_points": 500
            }
            
            parameters = {
                "data_source": "database",
                "analysis_type": "trend_analysis",
                "time_period": "monthly"
            }
            
            result = await data_analysis_agent.execute(
                "Analyze quarterly trends", 
                parameters=parameters
            )
            
            assert result is not None
            mock_analysis.assert_called_once_with("Analyze quarterly trends", None, parameters)
    
    @pytest.mark.asyncio
    async def test_execute_handles_exceptions(self, data_analysis_agent):
        """Test that execute method handles exceptions properly"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.side_effect = Exception("Analysis failed")
            
            with pytest.raises(Exception) as exc_info:
                await data_analysis_agent.execute("Failing analysis")
            
            assert "Analysis failed" in str(exc_info.value)
    
    @pytest.mark.asyncio
    async def test_perform_analysis_method_exists(self, data_analysis_agent):
        """Test that _perform_analysis method exists and can be called"""
        task = "Test analysis"
        context = "Test context"
        parameters = {"analysis_type": "test"}
        
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_method:
            mock_method.return_value = {
                "insights": [],
                "statistics": {},
                "visualizations": [],
                "recommendations": [],
                "data_quality": {}
            }
            
            result = await data_analysis_agent._perform_analysis(task, context, parameters)
            
            assert isinstance(result, dict)
            assert "insights" in result
            assert "statistics" in result
            assert "visualizations" in result
            assert "recommendations" in result
            assert "data_quality" in result
    
    @pytest.mark.asyncio
    @patch('agents.data_analysis_agent.logger')
    async def test_logging_integration(self, mock_logger, data_analysis_agent):
        """Test that data analysis agent logs appropriately"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.return_value = {
                "insights": ["Test insight"],
                "statistics": {"test": 1},
                "visualizations": [],
                "recommendations": [],
                "data_quality": {"score": 0.9},
                "data_points": 100
            }
            
            await data_analysis_agent.execute("Test logging analysis")
            
            # Verify info logging was called
            mock_logger.info.assert_called()
    
    @pytest.mark.asyncio
    @patch('agents.data_analysis_agent.logger')
    async def test_error_logging(self, mock_logger, data_analysis_agent):
        """Test error logging when analysis fails"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.side_effect = RuntimeError("Test error")
            
            with pytest.raises(RuntimeError):
                await data_analysis_agent.execute("Failing analysis")
            
            # Verify error logging was called
            mock_logger.error.assert_called()
    
    def test_analysis_capabilities_configuration(self, data_analysis_agent):
        """Test analysis capabilities are properly configured"""
        capabilities = data_analysis_agent.analysis_capabilities
        
        assert "statistical_analysis" in capabilities
        assert "trend_detection" in capabilities
        assert "anomaly_detection" in capabilities
        assert "predictive_modeling" in capabilities
        assert "data_visualization" in capabilities
        assert "insight_generation" in capabilities
        assert len(capabilities) == 6
    
    @pytest.mark.asyncio
    async def test_execute_with_context(self, data_analysis_agent):
        """Test analysis execution with context"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.return_value = {
                "insights": ["Contextual insight"],
                "statistics": {"contextual_stat": 100},
                "visualizations": [],
                "recommendations": ["Based on context"],
                "data_quality": {"context_relevance": 0.95},
                "data_points": 250
            }
            
            context = "E-commerce sales data from Q4 2024"
            
            result = await data_analysis_agent.execute(
                "Analyze seasonal patterns", 
                context=context
            )
            
            assert result is not None
            mock_analysis.assert_called_once_with("Analyze seasonal patterns", context, {})
    
    @pytest.mark.asyncio
    async def test_default_parameters_handling(self, data_analysis_agent):
        """Test handling of default parameters when none provided"""
        with patch.object(data_analysis_agent, '_perform_analysis') as mock_analysis:
            mock_analysis.return_value = {
                "insights": [],
                "statistics": {},
                "visualizations": [],
                "recommendations": [],
                "data_quality": {},
                "data_points": 0
            }
            
            await data_analysis_agent.execute("Simple analysis")
            
            # Verify default parameters were used
            call_args = mock_analysis.call_args
            assert call_args[0][2] == {}  # Empty dict for parameters