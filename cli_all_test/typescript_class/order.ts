
export class Order {
public id: number;
public userId: number;
public productId: number;
public quantity: number;

  constructor(    id: number,    userId: number,    productId: number,    quantity: number  ) {
this.id = id;
this.userId = userId;
this.productId = productId;
this.quantity = quantity;
  }

  // Méthode pour convertir en objet plain
  toObject(): OrderData {
    return {
id: this.id,userId: this.userId,productId: this.productId,quantity: this.quantity    };
  }

  // Méthode statique pour créer depuis un objet
  static fromObject(data: OrderData): Order {
    return new Order(
data.id,data.userId,data.productId,data.quantity    );
  }
}

export interface OrderData {
id: number;
userId: number;
productId: number;
quantity: number;
}