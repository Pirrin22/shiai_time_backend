from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from security import get_password_hash, get_current_user
from database import get_db
import models, schemas

router = APIRouter(
    prefix='/usuarios',
    tags=['Usuarios']
)

# Funcion para crear usuarios
@router.post('/', response_model=schemas.UsuarioResponse)
def create_users(user: schemas.UsuarioCreate, db: Session = Depends(get_db)):

    # Convertimos los datos de Pydantic a un diccionario manipulable
    user_dict = user.model_dump()

    # Encriptamos la contraseña y la guardamos en el mismo diccionario
    user_dict['password'] = get_password_hash(user_dict['password'])
    
    # Creamos el modelo de base de datos pasándole el diccionario modificado
    new_user = models.User(**user_dict)

    db.add(new_user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='El email o el nickname ya está en uso')
    
    db.refresh(new_user)

    return new_user

@router.get('/me', response_model=schemas.UsuarioResponse)
def obtener_perfil(current_user: models.User = Depends(get_current_user)):
    return current_user

# Funcion para recibir la información del usuario
@router.get('/{usuario_id}', response_model=schemas.UsuarioResponse)
def read_user(usuario_id:int, db: Session = Depends(get_db)):
    user_found = db.query(models.User).filter(models.User.id==usuario_id).first()

    if user_found is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Usuario no encontrado')

    return user_found
# Funcion para actualizar datos de Usuarios
@router.patch('/{usuario_id}', response_model=schemas.UsuarioResponse)
def update_user(usuario_id: int, user_update: schemas.UsuarioUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    user_found = db.query(models.User).filter(models.User.id==usuario_id).first()

    if user_found is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Usuario no encontrado')
    if user_found.id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='No tienes permiso para modificar este usuario')

    update_data = user_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user_found, key, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='El email o nickname ya está en uso')
    
    db.refresh(user_found)

    return user_found
# Funcion para eliminar Usuarios
@router.delete('/{usuario_id}')
def delete_user(usuario_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    user_found = db.query(models.User).filter(models.User.id==usuario_id).first()

    if user_found is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Usuario no encontrado')
    if user_found.id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='No tienes permiso para eliminar este usuario')

    db.delete(user_found)
    db.commit()

    return {'Mensaje': 'Usuario eliminado de Shiai Time'}


