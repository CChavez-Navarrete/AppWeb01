from flask import Flask, render_template, request, redirect, url_for, session

from modelo.conexion.conexionbd import ConexionBD

app = Flask(__name__)

app.secret_key = 'tu_clave_secreta'


@app.route('/')
def inicio():
    return redirect(url_for('login'))


@app.route('/home')
def home():

    if 'user' not in session:
        return redirect(url_for('login'))

    return render_template(
        'index.html',
        titulo='Home',
        mensaje='Bienvenido a mi sitio web'
    )


@app.route('/servicios')
def servicios():

    if 'user' not in session:
        return redirect(url_for('login'))

    return render_template(
        'servicios.html',
        titulo='Servicios',
        mensaje='Estos son los servicios que ofrecemos'
    )


@app.route('/contacto')
def contacto():

    if 'user' not in session:
        return redirect(url_for('login'))

    return render_template(
        'contacto.html',
        titulo='Contacto',
        mensaje='Contáctanos'
    )



    
@app.route('/productos')
def productos():

    if 'user' not in session:
        return redirect(url_for('login'))

    bd = ConexionBD()

    if bd.conectar():

        conexion = bd.obtener_conexion()

        try:

            with conexion.cursor() as cursor:

                cursor.execute("""
                    SELECT
                        clave,
                        descripcion,
                        unidad,
                        precio,
                        existencia
                    FROM inventarios.productos
                    ORDER BY clave
                """)

                productos = cursor.fetchall()

            return render_template(
                'productos.html',
                productos=productos,
                titulo='Productos'
            )

        except Exception as e:

            return f"Error: {e}"

        finally:

            bd.desconectar()

    return "No fue posible conectar con la base de datos"

@app.route('/productos/nuevo', methods=['GET', 'POST'])
def nuevo_producto():

    if 'user' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':

        clave = request.form['clave']
        descripcion = request.form['descripcion']
        unidad = request.form['unidad']
        precio = request.form['precio']
        existencia = request.form['existencia']

        bd = ConexionBD()

        if bd.conectar():

            conexion = bd.obtener_conexion()

            try:

                with conexion.cursor() as cursor:

                    cursor.execute("""
                        INSERT INTO inventarios.productos
                        (
                            clave,
                            descripcion,
                            unidad,
                            precio,
                            existencia
                        )
                        VALUES
                        (
                            %s,
                            %s,
                            %s,
                            %s,
                            %s
                        )
                    """,
                    (
                        clave,
                        descripcion,
                        unidad,
                        precio,
                        existencia
                    ))

                conexion.commit()

                return redirect(url_for('productos'))

            except Exception as e:

                return f"Error: {e}"

            finally:

                bd.desconectar()

    return render_template('nuevo_producto.html')

@app.route('/productos/editar/<clave>', methods=['GET', 'POST'])
def editar_producto(clave):

    if 'user' not in session:
        return redirect(url_for('login'))

    bd = ConexionBD()

    if bd.conectar():

        conexion = bd.obtener_conexion()

        try:

            if request.method == 'POST':

                descripcion = request.form['descripcion']
                unidad = request.form['unidad']
                precio = request.form['precio']
                existencia = request.form['existencia']

                with conexion.cursor() as cursor:

                    cursor.execute("""
                        UPDATE inventarios.productos
                        SET
                            descripcion = %s,
                            unidad = %s,
                            precio = %s,
                            existencia = %s
                        WHERE clave = %s
                    """,
                    (
                        descripcion,
                        unidad,
                        precio,
                        existencia,
                        clave
                    ))

                conexion.commit()

                return redirect(url_for('productos'))

            else:

                with conexion.cursor() as cursor:

                    cursor.execute("""
                        SELECT
                            clave,
                            descripcion,
                            unidad,
                            precio,
                            existencia
                        FROM inventarios.productos
                        WHERE clave = %s
                    """, (clave,))

                    producto = cursor.fetchone()

                return render_template(
                    'editar_producto.html',
                    producto=producto
                )

        except Exception as e:

            return f"Error: {e}"

        finally:

            bd.desconectar()

    return "No fue posible conectar a la base de datos"

@app.route('/productos/eliminar/<clave>')
def eliminar_producto(clave):

    if 'user' not in session:
        return redirect(url_for('login'))

    bd = ConexionBD()

    if bd.conectar():

        conexion = bd.obtener_conexion()

        try:

            with conexion.cursor() as cursor:

                cursor.execute("""
                    DELETE FROM inventarios.productos
                    WHERE clave = %s
                """, (clave,))

            conexion.commit()

            return redirect(url_for('productos'))

        except Exception as e:

            return f"Error: {e}"

        finally:

            bd.desconectar()

    return "No fue posible conectar con la base de datos"


@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        nickname = request.form['nickname']
        password = request.form['password']

        bd = ConexionBD()

        if bd.conectar():

            conexion = bd.obtener_conexion()

            try:

                with conexion.cursor() as cursor:

                    cursor.execute("""
                        SELECT nickname, nombre
                        FROM mantenimiento.usuario
                        WHERE nickname = %s
                        AND password = %s
                    """, (nickname, password))

                    usuario = cursor.fetchone()

                if usuario:

                    session['user'] = nickname

                    return redirect(url_for('home'))

                else:

                    return render_template(
                        'login.html',
                        error='Usuario o contraseña incorrectos'
                    )

            except Exception as e:

                return render_template(
                    'login.html',
                    error=f'Error: {e}'
                )

            finally:
                bd.desconectar()

        return render_template(
            'login.html',
            error='No fue posible conectar con la base de datos'
        )

    return render_template('login.html')


@app.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True, port=5050)