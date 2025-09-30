import { NextRequest, NextResponse } from 'next/server';

// Types
interface Order {
id: number;
userId: number;
productId: number;
quantity: number;
}

interface OrderCreateRequest {
  userId: number;  productId: number;  quantity: number;}

interface OrderUpdateRequest {
  userId?: number;  productId?: number;  quantity?: number;}

// Simulation d'une base de données en mémoire
let orders: Order[] = [];
let nextId = 1;

// GET /api/orders - Lister tous les orders
export async function GET() {
  return NextResponse.json({ 
    success: true, 
    data: orders 
  });
}

// POST /api/orders - Créer un order
export async function POST(request: NextRequest) {
  try {
    const body: OrderCreateRequest = await request.json();
    
    const newOrder: Order = {
      id: nextId++,
      ...body
    };
    
    orders.push(newOrder);
    
    return NextResponse.json({ 
      success: true, 
      data: newOrder 
    }, { status: 201 });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request body' 
    }, { status: 400 });
  }
}

// PUT /api/orders/[id] - Mettre à jour un order
export async function PUT(request: NextRequest) {
  try {
    const url = new URL(request.url);
    const id = parseInt(url.pathname.split('/').pop() || '0');
    const body: OrderUpdateRequest = await request.json();
    
    const index = orders.findIndex(item => item.id === id);
    
    if (index === -1) {
      return NextResponse.json({ 
        success: false, 
        error: 'Order not found' 
      }, { status: 404 });
    }
    
    orders[index] = { ...orders[index], ...body };
    
    return NextResponse.json({ 
      success: true, 
      data: orders[index] 
    });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request' 
    }, { status: 400 });
  }
}

// DELETE /api/orders/[id] - Supprimer un order
export async function DELETE(request: NextRequest) {
  try {
    const url = new URL(request.url);
    const id = parseInt(url.pathname.split('/').pop() || '0');
    
    const index = orders.findIndex(item => item.id === id);
    
    if (index === -1) {
      return NextResponse.json({ 
        success: false, 
        error: 'Order not found' 
      }, { status: 404 });
    }
    
    const deletedOrder = orders.splice(index, 1)[0];
    
    return NextResponse.json({ 
      success: true, 
      data: deletedOrder 
    });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request' 
    }, { status: 400 });
  }
}