
export class Product {
public id: number;
public title: string;
public price: number;
public inStock: boolean;

  constructor(    id: number,    title: string,    price: number,    inStock: boolean  ) {
this.id = id;
this.title = title;
this.price = price;
this.inStock = inStock;
  }

  // Méthode pour convertir en objet plain
  toObject(): ProductData {
    return {
id: this.id,title: this.title,price: this.price,inStock: this.inStock    };
  }

  // Méthode statique pour créer depuis un objet
  static fromObject(data: ProductData): Product {
    return new Product(
data.id,data.title,data.price,data.inStock    );
  }
}

export interface ProductData {
id: number;
title: string;
price: number;
inStock: boolean;
}