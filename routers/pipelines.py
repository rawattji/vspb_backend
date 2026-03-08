from fastapi import APIRouter
from schemas.pipeline import PipelineParseRequest, PipelineParseResponse
from services.dag_validator import is_dag

router = APIRouter(prefix="/pipelines", tags=["pipelines"])


@router.post("/parse", response_model=PipelineParseResponse)
def parse_pipeline(request: PipelineParseRequest):
    nodes = request.nodes
    edges = request.edges
    num_nodes = len(nodes)
    num_edges = len(edges)
    dag_result = is_dag(nodes, edges)
    return PipelineParseResponse(
        num_nodes=num_nodes,
        num_edges=num_edges,
        is_dag=dag_result,
    )
