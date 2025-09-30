import { NextRequest, NextResponse } from 'next/server';

// Types
interface User {
id: number;
name: string;
email: string;
}

interface UserCreateRequest {
  name: string;  email: string;}

interface UserUpdateRequest {
  name?: string;  email?: string;}

// Simulation d'une base de données en mémoire
let users: User[] = [];
let nextId = 1;

// GET /api/users - Lister tous les users
export async function GET() {
  return NextResponse.json({ 
    success: true, 
    data: users 
  });
}

// POST /api/users - Créer un user
export async function POST(request: NextRequest) {
  try {
    const body: UserCreateRequest = await request.json();
    
    const newUser: User = {
      id: nextId++,
      ...body
    };
    
    users.push(newUser);
    
    return NextResponse.json({ 
      success: true, 
      data: newUser 
    }, { status: 201 });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request body' 
    }, { status: 400 });
  }
}

// PUT /api/users/[id] - Mettre à jour un user
export async function PUT(request: NextRequest) {
  try {
    const url = new URL(request.url);
    const id = parseInt(url.pathname.split('/').pop() || '0');
    const body: UserUpdateRequest = await request.json();
    
    const index = users.findIndex(item => item.id === id);
    
    if (index === -1) {
      return NextResponse.json({ 
        success: false, 
        error: 'User not found' 
      }, { status: 404 });
    }
    
    users[index] = { ...users[index], ...body };
    
    return NextResponse.json({ 
      success: true, 
      data: users[index] 
    });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request' 
    }, { status: 400 });
  }
}

// DELETE /api/users/[id] - Supprimer un user
export async function DELETE(request: NextRequest) {
  try {
    const url = new URL(request.url);
    const id = parseInt(url.pathname.split('/').pop() || '0');
    
    const index = users.findIndex(item => item.id === id);
    
    if (index === -1) {
      return NextResponse.json({ 
        success: false, 
        error: 'User not found' 
      }, { status: 404 });
    }
    
    const deletedUser = users.splice(index, 1)[0];
    
    return NextResponse.json({ 
      success: true, 
      data: deletedUser 
    });
    
  } catch (error) {
    return NextResponse.json({ 
      success: false, 
      error: 'Invalid request' 
    }, { status: 400 });
  }
}