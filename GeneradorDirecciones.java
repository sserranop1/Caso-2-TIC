import java.io.*;
import java.util.*;

public class GeneradorDirecciones {

    public static void main(String[] args) throws IOException {
        if (args.length < 5) {
            System.out.println("Uso: java GeneradorDirecciones NF1 NC1 NC2 TP archivo_salida");
            System.out.println("  NF1: filas de mat1");
            System.out.println("  NC1: columnas de mat1 (= filas de mat2)");
            System.out.println("  NC2: columnas de mat2");
            System.out.println("  TP:  tamaño de página en bytes");
            System.out.println("  archivo_salida: nombre del archivo de salida");
            return;
        }

        int nf1 = Integer.parseInt(args[0]);
        int nc1 = Integer.parseInt(args[1]);
        int nc2 = Integer.parseInt(args[2]);
        int tp  = Integer.parseInt(args[3]);
        String archivo = args[4];

        int nf2 = nc1;

        long tam1 = (long) nf1 * nc1 * 4;
        long tam2 = (long) nf2 * nc2 * 4;
        long tam3 = (long) nf1 * nc2 * 4;

        long base1 = 0;
        long base2 = base1 + tam1;
        long base3 = base2 + tam2;

        long espacioTotal = tam1 + tam2 + tam3;
        int np = (int) Math.ceil((double) espacioTotal / tp);

        List<String> referencias = new ArrayList<>();

        for (int i = 0; i < nf1; i++) {
            for (int j = 0; j < nc2; j++) {
                for (int k = 0; k < nc1; k++) {
                    long dirMat1 = base1 + (long)(i * nc1 + k) * 4;
                    int pagMat1  = (int)(dirMat1 / tp);
                    int dispMat1 = (int)(dirMat1 % tp);
                    referencias.add(String.format("[M1-%d-%d],%d,%d", i, k, pagMat1, dispMat1));

                    long dirMat2 = base2 + (long)(k * nc2 + j) * 4;
                    int pagMat2  = (int)(dirMat2 / tp);
                    int dispMat2 = (int)(dirMat2 % tp);
                    referencias.add(String.format("[M2-%d-%d],%d,%d", k, j, pagMat2, dispMat2));
                }
                long dirMat3 = base3 + (long)(i * nc2 + j) * 4;
                int pagMat3  = (int)(dirMat3 / tp);
                int dispMat3 = (int)(dirMat3 % tp);
                referencias.add(String.format("[M3-%d-%d],%d,%d", i, j, pagMat3, dispMat3));
            }
        }

        int nr = referencias.size();

        try (PrintWriter pw = new PrintWriter(new FileWriter(archivo))) {
            pw.println("TP=" + tp);
            pw.println("NF1=" + nf1);
            pw.println("NC1=" + nc1);
            pw.println("NF2=" + nf2);
            pw.println("NC2=" + nc2);
            pw.println("NR=" + nr);
            pw.println("NP=" + np);
            for (String ref : referencias) {
                pw.println(ref);
            }
        }

        System.out.println("Archivo generado: " + archivo);
        System.out.println("  Referencias totales (NR): " + nr);
        System.out.println("  Páginas virtuales   (NP): " + np);
    }
}