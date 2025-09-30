import { NextRequest, NextResponse } from 'next/server';

// Types
interface Product {
id: number;
title: string;
price: number;
inStock: boolean;
}

interface ProductCreateRequest {
  title: string;  price: number;  inStock: boolean;}

interface ProductUpdateRequest {
  title?: string;  price?: number;  inStock?: boolean;}

// Simulation d'une base de données en mémoire
let products: Product[] = [];
let nextId = 1;

// GET /api/products - Lister tous les products
export async function GET() {
  return NextResponse.json({ 
    success: true, 
    data: products 
  });
}

// POST /api/products - Créer un product
export async function POST(request: NextRequest) {
  try {
    const body: ProductCreateRequest = await request.json();
    
    const newProduct: Product = {
      id: nextId++,
      ...body
    };
    
    products.push(newProduct);
    
    return NextResponse.json({ 
      success: true, 
      data: newProduct 
    }, { status: 201 });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request body' 
    }, { status: 400 });
  }
}

// PUT /api/products/[id] - Mettre à jour un product
export async function PUT(request: NextRequest) {
  try {
    const url = new URL(request.url);
    const id = parseInt(url.pathname.split('/').pop() || '0');
    const body: ProductUpdateRequest = await request.json();
    
    const index = products.findIndex(item => item.id === id);
    
    if (index === -1) {
      return NextResponse.json({ 
        success: false, 
        error: 'Product not found' 
      }, { status: 404 });
    }
    
    products[index] = { ...products[index], ...body };
    
    return NextResponse.json({ 
      success: true, 
      data: products[index] 
    });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request' 
    }, { status: 400 });
  }
}

// DELETE /api/products/[id] - Supprimer un product
export async function DELETE(request: NextRequest) {
  try {
    const url = new URL(request.url);
    const id = parseInt(url.pathname.split('/').pop() || '0');
    
    const index = products.findIndex(item => item.id === id);
    
    if (index === -1) {
      return NextResponse.json({ 
        success: false, 
        error: 'Product not found' 
      }, { status: 404 });
    }
    
    const deletedProduct = products.splice(index, 1)[0];
    
    return NextResponse.json({ 
      success: true, 
      data: deletedProduct 
    });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request' 
    }, { status: 400 });
  }
}