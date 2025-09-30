model User {
  id: number
  name: string
  email: string
}

model Product {
  id: number
  title: string
  price: number
  inStock: boolean
}

model Order {
  id: number
  userId: number
  productId: number
  quantity: number
}
