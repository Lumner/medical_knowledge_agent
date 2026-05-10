from pydantic import BaseModel
from typing import Optional

class TextbookParsed(BaseModel):
    textbook_id: str
    filename: str
    title: str
    total_pages: int
    total_chars: int
    chapters: list

class KnowledgeNode(BaseModel):
    id: str
    name: str
    definition: str
    category: str
    chapter: str
    page: int
    textbook_id: str

class Relation(BaseModel):
    source: str
    target: str
    relation_type: str
    description: str

class IntegrationDecision(BaseModel):
    decision_id: str
    action: str
    affected_nodes: list
    result_node: str
    reason: str
    confidence: float
    source_textbooks: list

class Chunk(BaseModel):
    chunk_id: str
    content: str
    textbook_id: str
    textbook_title: str
    chapter: str
    page_start: int
    page_end: int
    char_count: int
