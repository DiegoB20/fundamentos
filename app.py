from flask import Flask, render_template_string

app = Flask(__name__)

html = """

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pollería El Sabor</title>

    <style>

        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
        }

        body{
            font-family:Arial, sans-serif;
            background-color:#fff8f0;
            color:#333;
        }

        header{
            background-color:#d62828;
            color:white;
            text-align:center;
            padding:30px 20px;
        }

        header h1{
            font-size:42px;
            margin-bottom:10px;
        }

        nav{
            background-color:#f77f00;
            padding:15px;
            text-align:center;
        }

        nav a{
            color:white;
            text-decoration:none;
            margin:0 15px;
            font-weight:bold;
        }

        nav a:hover{
            color:yellow;
        }

        .banner{
            background-image:url('https://img.magnific.com/vector-gratis/banner-chicken-farm-personaje-dibujos-animados-pollo-blanco_1308-90659.jpg?semt=ais_hybrid&w=740&q=80');

            background-size:cover;
            background-position:center;

            height:350px;

            display:flex;
            justify-content:center;
            align-items:center;
        }

        .banner h2{
            background-color:rgba(0,0,0,0.6);
            color:white;

            padding:20px 30px;
            border-radius:10px;

            font-size:32px;
        }

        section{
            padding:50px 20px;
        }

        section h2{
            text-align:center;
            margin-bottom:40px;
            color:#d62828;
            font-size:35px;
        }

        .contenedor{
            display:flex;
            justify-content:center;
            gap:30px;
            flex-wrap:wrap;
        }

        .card{
            background-color:white;
            width:320px;

            border-radius:15px;
            overflow:hidden;

            box-shadow:0px 4px 15px rgba(0,0,0,0.2);

            transition:0.3s;
        }

        .card:hover{
            transform:translateY(-10px);
        }

        .card img{
            width:100%;
            height:220px;
            object-fit:cover;
        }

        .card h3{
            margin:15px;
            color:#d62828;
        }

        .card p{
            margin:0 15px 15px;
        }

        .card span{
            display:block;
            margin:15px;

            color:#f77f00;
            font-size:24px;
            font-weight:bold;
        }

        .btn{
            display:block;

            width:85%;

            margin:20px auto;

            background-color:#25D366;
            color:white;

            text-align:center;
            text-decoration:none;

            padding:12px;

            border-radius:10px;

            font-weight:bold;
        }

        .btn:hover{
            background-color:#1da851;
        }

        footer{
            background-color:#222;
            color:white;

            text-align:center;

            padding:25px;
            margin-top:30px;
        }

    </style>

</head>

<body>

    <header>
        <h1>🍗 Pollería Polla Con Sabor</h1>
        <p>El mejor pollo a la brasa de San Juan de Lurigancho</p>
    </header>

    <nav>
        <a href="#menu">Menú</a>
        <a href="#promociones">Promociones</a>
        <a href="#bebidas">Bebidas</a>
        <a href="#contacto">Contacto</a>
    </nav>

    <section class="banner">
        <h2>¡Disfruta nuestro delicioso pollo con papas fritas!</h2>
    </section>

    <section id="menu">

        <h2>Nuestros Platos</h2>

        <div class="contenedor">

            <div class="card">

                <img src="https://tofuu.getjusto.com/orioneat-local/resized2/3FkrLBcr5Y6AYnyLN-1080-x.webp">

                <h3>1/4 Pollo a la Brasa</h3>

                <p>Incluye papas fritas + ensalada + gaseosa.</p>

                <span>S/ 26.90</span>

                <a href="https://wa.me/51987654321" class="btn">
                    Pedir por Delivery
                </a>

            </div>

            <div class="card">

                <img src="https://tofuu.getjusto.com/orioneat-local/resized2/anQaPp9nyDFBguzta-1080-x.webp">

                <h3>1/2 Pollo con Papas</h3>

                <p>Incluye papas fritas + ensalada.</p>

                <span>S/ 45.00</span>

                <a href="https://wa.me/51987654321" class="btn">
                    Pedir por Delivery
                </a>

            </div>

        </div>

    </section>

    <footer id="contacto">

        <p>📍 San Juan de Lurigancho - Lima</p>

        <p>📞 987 654 321</p>

        <p>© 2026 Pollería El Sabor</p>

    </footer>

</body>

</html>

"""

@app.route("/")
def inicio():
    return render_template_string(html)

app = app

if __name__ == "__main__":
    app.run(debug=True)