
necesito que me crees un esquema donde se lame inventarios que contenga una tabla llamada productos y contenga las especificaiones en la imagen dame el codigo completo para crearlo desde codigo

ahora necesito que crrees un esquema donde se llame mantenimiento el cual contega una tabla llamada clientes y tambien una tabla llamada usuario


necesitp que me crees dos tablas indepedientes con las especificaciones que aparecen en las imagenes una tabla se llamara clientes y la otra usuario 

ahora necesito que se conecte la base de datos con mi proyedcto y me compartieron estos archivos no se si me sirvan para conectar con la base de datos que acabode crear

estas son las librerias que tengo instaladas, ademas tarda en cargar la prueba de conexion con la base de datos 

estos son todos los archivos que tengo en python, necesito que me crees un archivo html para que haga una validacion de usuario al iniciar la ágina web, en la pagina de inicio debe de mostrar las opciones de ingresar usuario y contraseña ademas de mostrar u error si la contraseña o el usuario al ingresar es incorrecta, debe de mostrar las opciones que se piden en la imagen

de esta forma debe de quedar le archivo server?    from flask import Flask, render_template, request, redirect, url_for, session
from modelo.conexion.conexionbd import ConexionBD
from flask import Flask, render_template
app = Flask(__name__)app.secret_key = 'tu_clave_secreta'  # Necesaria para usar session


@app.route('/home')def home():
    if 'user' not in session:        return redirect(url_for('login'))
    return render_template(        'index.html',        titulo='Home',        mensaje='Bienvenido a mi sitio web'    )    @app.route('/')def inicio():    return redirect(url_for('login'))
@app.route('/servicios')def servicios():    return render_template('servicios.html', titulo='Servicios', mensaje='Estos son los servicios que ofrecemos')
@app.route('/contacto')def contacto():    return render_template('contacto.html', titulo='Contacto', mensaje='Contáctanos')
@app.route('/productos')def productos():    return render_template('productos.html', titulo='Productos', mensaje='Estos son los productos que ofrecemos')
@app.route('/login', methods=['GET', 'POST'])def login():
    if request.method == 'POST':
        nickname = request.form['nickname']        password = request.form['password']
        bd = ConexionBD()
        if bd.conectar():
            conexion = bd.obtener_conexion()
            try:
                with conexion.cursor() as cursor:
                    cursor.execute("""                        SELECT nickname, nombre                        FROM mantenimiento.usuario                        WHERE nickname = %s                        AND password = %s                    """, (nickname, password))
                    usuario = cursor.fetchone()
                if usuario:
                    session['user'] = nickname
                    return redirect(url_for('home'))
                else:
                    return render_template(                        'login.html',                        error='Usuario o contraseña incorrectos'                    )
            except Exception as e:
                return render_template(                    'login.html',                    error=f'Error: {e}'                )
            finally:                bd.desconectar()
        return render_template(            'login.html',            error='No fue posible conectar con la base de datos'        )
    return render_template('login.html')if __name__ == '__main__':    app.run(debug=True,port=5050)

este es todo el contenido de conecxionbd import psycopg
import os
print("HOST:", os.environ.get("DB_HOST"))print("PUERTO:", os.environ.get("DB_PORT"))print("BASE:", os.environ.get("DB_NAME"))
from psycopg.rows import dict_rowfrom dotenv import load_dotenv
class ConexionBD:    def __init__(self):        self.conexion = None
    def conectar(self):        try:             # Recargar los parámetros del archivo .env            load_dotenv(override=True)                        self.conexion = psycopg.connect(    host=os.environ["DB_HOST"],    port=os.environ.get("DB_PORT", "5000"),    dbname=os.environ["DB_NAME"],    user=os.environ["DB_USER"],    password=os.environ["DB_PASSWORD"],    row_factory=dict_row,    connect_timeout=5)            print("Conexión exitosa a la base de datos.")            return True        except Exception as e:            print(f"Error al conectar a la base de datos: {e}")            return False
    def desconectar(self):        if self.conexion:            self.conexion.close()            print("Conexión cerrada.")
    def obtener_conexion(self):        return self.conexion

ahora ayudame a crear una funcion para dar de alta un nuevo producto