
export class User {
public id: number;
public name: string;
public email: string;

  constructor(    id: number,    name: string,    email: string  ) {
this.id = id;
this.name = name;
this.email = email;
  }

  // Méthode pour convertir en objet plain
  toObject(): UserData {
    return {
id: this.id,name: this.name,email: this.email    };
  }

  // Méthode statique pour créer depuis un objet
  static fromObject(data: UserData): User {
    return new User(
data.id,data.name,data.email    );
  }
}

export interface UserData {
id: number;
name: string;
email: string;
}