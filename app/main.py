from pathlib import Path

from fastapi import Depends, FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.api.v1.restaurants import router as restaurants_router
from app.core.config import settings
from app.services.restaurant_service import RestaurantService, get_service

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title=settings.APP_NAME)
app.include_router(restaurants_router, prefix="/api/v1")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "app" / "templates")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/")
async def home(
    request: Request,
    city: str | None = None,
    category: str | None = None,
    price: str | None = None,
    order_by: str = "name",
    service: RestaurantService = Depends(get_service),
):
    price_int = int(price) if price and price.isdigit() and 1 <= int(price) <= 3 else None
    restaurants = service.list(category=category, city=city, price=price_int,
                               order_by=order_by if order_by in ("name", "avgRating") else "name")
    filters = {"city": city or "", "category": category or "", "price": price_int, "order_by": order_by}
    return templates.TemplateResponse(
        request, "restaurants.html", {"restaurants": restaurants, "filters": filters}
    )


# /new debe declararse antes de /{restaurant_id}
@app.get("/restaurants/new")
async def new_restaurant(request: Request):
    return templates.TemplateResponse(request, "restaurant_form.html", {"restaurant": None})


@app.get("/restaurants/{restaurant_id}")
async def restaurant_detail(request: Request, restaurant_id: str,
                            service: RestaurantService = Depends(get_service)):
    restaurant = service.get(restaurant_id)
    return templates.TemplateResponse(request, "restaurant_detail.html", {"restaurant": restaurant})


@app.get("/restaurants/{restaurant_id}/edit")
async def edit_restaurant(request: Request, restaurant_id: str,
                          service: RestaurantService = Depends(get_service)):
    restaurant = service.get(restaurant_id)
    return templates.TemplateResponse(request, "restaurant_form.html", {"restaurant": restaurant})
