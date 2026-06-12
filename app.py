from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    hasil = None

    if request.method == "POST":

        gaji = float(
            request.form["gaji"].replace(".", "")
        )

        jam_per_hari = float(request.form["jam_per_hari"])

        hari_per_minggu = float(
            request.form["hari_per_minggu"]
        )

        nama_barang = request.form["nama_barang"]

        harga_barang = float(
            request.form["harga_barang"].replace(".", "")
        )

        # Perhitungan

        jam_per_bulan = (
            jam_per_hari *
            hari_per_minggu *
            4.33
        )

        upah_per_jam = gaji / jam_per_bulan

        total_jam = harga_barang / upah_per_jam

        total_hari = total_jam / jam_per_hari

        total_minggu = total_hari / hari_per_minggu

        total_bulan = total_hari / (
            hari_per_minggu * 4.33
        )

        # Persentase gaji

        persen_gaji = (
            harga_barang / gaji
        ) * 100

        # Insight

        if persen_gaji < 50:
            insight = (
                "Pembelian ini kurang dari setengah "
                "gaji bulanan Anda."
            )

        elif persen_gaji < 100:
            insight = (
                "Pembelian ini setara hampir "
                "satu bulan gaji."
            )

        elif persen_gaji < 300:
            insight = (
                "Pembelian ini membutuhkan lebih "
                "dari satu bulan penghasilan."
            )

        else:
            insight = (
                "Pembelian ini membutuhkan "
                "beberapa bulan penghasilan Anda."
            )

        hasil = {
            "barang": nama_barang,
            "harga": f"{harga_barang:,.0f}",
            "jam": round(total_jam, 1),
            "hari": round(total_hari, 1),
            "minggu": round(total_minggu, 1),
            "bulan": round(total_bulan, 1),
            "persen_gaji": round(persen_gaji, 1),
            "insight": insight
        }

    return render_template(
        "index.html",
        hasil=hasil
    )


if __name__ == "__main__":
    app.run(debug=True)