from contextlib import asynccontextmanager
from typing import List

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from config import settings
from database import Product, Cart, CartItem, create_tables, get_db

class ProductCreate(BaseModel):
    name: str
    price: float
    description: str | None = None
    stock: int


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    description: str | None = None
    stock: int

    class Config:
        from_attributes = True


class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = 1


class CartItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: ProductResponse

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    id: int
    items: List[CartItemResponse] = []
    total_price: float = 0.0

    class Config:
        from_attributes = True


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI Products"}


@app.post("/products/", response_model=ProductResponse)
async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.name == product.name))
    db_product = result.first()

    if db_product:
        raise HTTPException(status_code=400, detail="Product already present")

    db_product = Product(name = product.name, description = product.description, price = product.price, stock = product.stock)
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product


@app.get("/products/", response_model=List[ProductResponse])
async def get_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product))
    products = result.scalars().all()
    return products

@app.get("/products/{id}", response_model=ProductResponse)
async def get_product(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == id))
    db_product = result.scalar_one_or_none()
    
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    return db_product

@app.put("/products/{id}", response_model=ProductResponse)
async def update_product(id: int, product: ProductCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == id))
    db_product = result.scalar_one_or_none()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.stock = product.stock
    
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product


@app.delete("/products/{id}", response_model=ProductResponse)
async def delete_product(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).filter(Product.id == id))
    db_product = result.scalar_one_or_none()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    await db.delete(db_product)
    await db.commit()
    return db_product


# Cart endpoints
@app.post("/cart/", response_model=CartResponse)
async def create_cart(db: AsyncSession = Depends(get_db)):
    """Create a new cart"""
    cart = Cart()
    db.add(cart)
    await db.commit()
    await db.refresh(cart)
    return CartResponse(id=cart.id, items=[], total_price=0.0)


@app.get("/cart/{cart_id}", response_model=CartResponse)
async def get_cart(cart_id: int, db: AsyncSession = Depends(get_db)):
    """Get cart with all items"""
    result = await db.execute(
        select(Cart)
        .options(selectinload(Cart.items).selectinload(CartItem.product))
        .filter(Cart.id == cart_id)
    )
    cart = result.scalar_one_or_none()
    
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    # Calculate total price
    total_price = sum(item.quantity * item.product.price for item in cart.items)
    
    return CartResponse(
        id=cart.id,
        items=[
            CartItemResponse(
                id=item.id,
                product_id=item.product_id,
                quantity=item.quantity,
                product=ProductResponse.from_orm(item.product)
            ) for item in cart.items
        ],
        total_price=total_price
    )


@app.post("/cart/{cart_id}/items", response_model=CartItemResponse)
async def add_to_cart(cart_id: int, item_data: CartItemCreate, db: AsyncSession = Depends(get_db)):
    """Add item to cart and reduce product stock"""
    # Check if cart exists
    cart_result = await db.execute(select(Cart).filter(Cart.id == cart_id))
    cart = cart_result.scalar_one_or_none()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    # Check if product exists and has enough stock
    product_result = await db.execute(select(Product).filter(Product.id == item_data.product_id))
    product = product_result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.stock < item_data.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    
    # Check if item already exists in cart
    existing_item_result = await db.execute(
        select(CartItem).filter(
            CartItem.cart_id == cart_id,
            CartItem.product_id == item_data.product_id
        )
    )
    existing_item = existing_item_result.scalar_one_or_none()
    
    if existing_item:
        # Update quantity and check stock
        new_quantity = existing_item.quantity + item_data.quantity
        if product.stock < new_quantity:
            raise HTTPException(status_code=400, detail="Insufficient stock")
        existing_item.quantity = new_quantity
        cart_item = existing_item
    else:
        # Create new cart item
        cart_item = CartItem(
            cart_id=cart_id,
            product_id=item_data.product_id,
            quantity=item_data.quantity
        )
        db.add(cart_item)
    
    # Reduce product stock
    product.stock -= item_data.quantity
    
    await db.commit()
    await db.refresh(cart_item)
    await db.refresh(product)
    
    return CartItemResponse(
        id=cart_item.id,
        product_id=cart_item.product_id,
        quantity=cart_item.quantity,
        product=ProductResponse.from_orm(product)
    )


@app.delete("/cart/{cart_id}/items/{item_id}")
async def remove_from_cart(cart_id: int, item_id: int, db: AsyncSession = Depends(get_db)):
    """Remove item from cart and restore product stock"""
    # Find the cart item
    result = await db.execute(
        select(CartItem)
        .options(selectinload(CartItem.product))
        .filter(CartItem.id == item_id, CartItem.cart_id == cart_id)
    )
    cart_item = result.scalar_one_or_none()
    
    if not cart_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    # Restore product stock
    cart_item.product.stock += cart_item.quantity
    
    # Remove the item
    await db.delete(cart_item)
    await db.commit()
    
    return {"message": "Item removed from cart"}


@app.get("/carts/", response_model=List[CartResponse])
async def get_all_carts(db: AsyncSession = Depends(get_db)):
    """Get all carts (for testing purposes)"""
    result = await db.execute(
        select(Cart)
        .options(selectinload(Cart.items).selectinload(CartItem.product))
    )
    carts = result.scalars().all()
    
    return [
        CartResponse(
            id=cart.id,
            items=[
                CartItemResponse(
                    id=item.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    product=ProductResponse.from_orm(item.product)
                ) for item in cart.items
            ],
            total_price=sum(item.quantity * item.product.price for item in cart.items)
        ) for cart in carts
    ]

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
