from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.database import get_db
from app.models.models import SearchLog
from sqlalchemy import func, desc, distinct
from datetime import datetime, date

router = APIRouter()


@router.get("/top-searches")
def get_top_searches(limit: int = Query(10, ge=1, le=50), db: Session = Depends(get_db)):
    results = db.query(
        func.lower(func.trim(SearchLog.query)).label("query"),
        func.count(SearchLog.id).label("count"),
        func.avg(SearchLog.result_count).label("avg_results"),
        func.max(SearchLog.searched_at).label("last_searched")
    ).group_by(func.lower(func.trim(SearchLog.query))).order_by(desc("count")).limit(limit).all()

    return [
        {
            "query": r.query,
            "count": r.count,
            "avg_results": float(r.avg_results),
            "last_searched": r.last_searched
        }
        for r in results
    ]


@router.get("/zero-results")
def get_zero_results(db: Session = Depends(get_db)):
    results = db.query(
        func.lower(func.trim(SearchLog.query)).label("query"),
        func.count(SearchLog.id).label("times_searched"),
        func.min(SearchLog.searched_at).label("first_searched"),
        func.max(SearchLog.searched_at).label("last_searched")
    ).group_by(func.lower(func.trim(SearchLog.query))).having(func.max(SearchLog.result_count) == 0).order_by(desc("times_searched")).all()

    return [
        {
            "query": r.query,
            "times_searched": r.times_searched,
            "first_searched": r.first_searched,
            "last_searched": r.last_searched
        }
        for r in results
    ]


@router.get("/category-trends")
def get_category_trends(db: Session = Depends(get_db)):
    results = db.query(
        SearchLog.parsed_category.label("category"),
        func.count(SearchLog.id).label("search_count"),
        func.avg(SearchLog.result_count).label("avg_results")
    ).filter(SearchLog.parsed_category.isnot(None)).group_by(SearchLog.parsed_category).order_by(desc("search_count")).all()

    return [
        {
            "category": r.category,
            "search_count": r.search_count,
            "avg_results": float(r.avg_results)
        }
        for r in results
    ]


@router.get("/summary")
def get_analytics_summary(db: Session = Depends(get_db)):
    total_searches = db.query(func.count(SearchLog.id)).scalar() or 0
    unique_queries = db.query(func.count(distinct(func.lower(func.trim(SearchLog.query))))).scalar() or 0

    # zero_result_queries: distinct queries that always returned 0
    zero_result_queries = db.query(func.lower(func.trim(SearchLog.query))).group_by(func.lower(func.trim(SearchLog.query))).having(func.max(SearchLog.result_count) == 0).count()

    today_str = date.today().isoformat()
    searches_today = db.query(func.count(SearchLog.id)).filter(func.date(SearchLog.searched_at) == today_str).scalar() or 0

    most_searched_today_row = db.query(
        func.lower(func.trim(SearchLog.query)).label("query"),
        func.count(SearchLog.id).label("count")
    ).filter(func.date(SearchLog.searched_at) == today_str).group_by(func.lower(func.trim(SearchLog.query))).order_by(desc("count")).first()

    most_searched_today = most_searched_today_row.query if most_searched_today_row else "none"

    return {
        "total_searches": total_searches,
        "unique_queries": unique_queries,
        "zero_result_queries": zero_result_queries,
        "most_searched_today": most_searched_today,
        "searches_today": searches_today
    }
