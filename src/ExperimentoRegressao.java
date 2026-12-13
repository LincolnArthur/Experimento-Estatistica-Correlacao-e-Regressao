import java.io.File;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Arrays;
import java.util.Locale;
import java.util.Random;

// Experimento do Trabalho 2 (Correlação e Regressão).
//
// Mede o tempo de busca de duas estruturas em vários tamanhos (n) pra ver se o
// tempo cresce do jeito que a complexidade teórica diz:
//   ArrayLinear  -> busca sequencial, O(n): o tempo deve ser uma reta em n
//   ArrayBinario -> busca binária, O(log n): o tempo deve ser uma reta em log2(n)
//
// Arquivo único e independente: não depende das classes do Trabalho 1 (as duas
// estruturas foram copiadas pra cá como classes internas).
//
// Pra rodar (Java 11+), da raiz do repositório ou de dentro de src/:
//   java src/ExperimentoRegressao.java
//
// Os resultados vão pra dados/dados_regressao.csv, uma linha por repetição.
// Diferente do Trabalho 1, o CSV é sobrescrito a cada execução, pra análise
// nunca misturar dados de rodadas diferentes.
public class ExperimentoRegressao {

    // 12 tamanhos, de 10 mil a 1 milhão. Bem mais que os 4 do Trabalho 1, porque
    // a regressão precisa de vários valores diferentes de x pra reta fazer sentido.
    static final int[] TAMANHOS = {
        10_000, 25_000, 50_000, 75_000, 100_000, 150_000,
        200_000, 300_000, 400_000, 500_000, 750_000, 1_000_000
    };

    // Repetições por tamanho (cada uma recria e repopula a estrutura do zero).
    static final int REPETICOES = 10;

    // Buscas medidas por repetição. A binária é tão rápida que, com só 1000 buscas,
    // o tempo total ficaria perto da resolução do relógio, então ela ganha mais.
    // No CSV o tempo é dividido pelo número de buscas, então as duas ficam na
    // mesma unidade (ns por busca).
    static final int BUSCAS_LINEAR = 1_000;
    static final int BUSCAS_BINARIA = 100_000;

    // Buscas de aquecimento descartadas antes de cada medição.
    static final int WARMUP = 2_000;

    // Semente fixa: qualquer pessoa gera exatamente os mesmos valores de entrada.
    static final long SEMENTE = 20262L;

    static final String NOME_CSV = "dados_regressao.csv";

    // Interface mínima das estruturas (versão reduzida da EstruturaBusca do Trabalho 1).
    interface Estrutura {
        void inserir(int valor);

        // Chamado uma vez só, depois de todas as inserções. Por padrão não faz nada.
        default void finalizar() {}

        boolean buscar(int chave);

        String nome();
    }

    // Cópia da ArrayLinear do Trabalho 1: busca sequencial, O(n).
    static class ArrayLinear implements Estrutura {
        private final int[] dados;
        private int tamanho = 0;

        ArrayLinear(int capacidade) { dados = new int[capacidade]; }

        public void inserir(int valor) { dados[tamanho++] = valor; }

        public boolean buscar(int chave) {
            for (int i = 0; i < tamanho; i++) {
                if (dados[i] == chave) return true;
            }
            return false;
        }

        public String nome() { return "ArrayLinear"; }
    }

    // Cópia da ArrayBinario do Trabalho 1: busca binária, O(log n).
    static class ArrayBinario implements Estrutura {
        private final int[] dados;
        private int tamanho = 0;

        ArrayBinario(int capacidade) { dados = new int[capacidade]; }

        public void inserir(int valor) {
            // inserção O(1): só joga no final, a ordenação fica pro finalizar()
            dados[tamanho++] = valor;
        }

        public void finalizar() {
            // ordena uma vez só, depois de tudo inserido: O(n log n) no total
            Arrays.sort(dados, 0, tamanho);
        }

        public boolean buscar(int chave) {
            int lo = 0, hi = tamanho - 1;
            while (lo <= hi) {
                int mid = (lo + hi) >>> 1; // >>> evita overflow de (lo + hi) em array muito grande
                if (dados[mid] == chave) return true;
                else if (dados[mid] < chave) lo = mid + 1;
                else hi = mid - 1;
            }
            return false;
        }

        public String nome() { return "ArrayBinario"; }
    }

    // Recebe o resultado das buscas. Só serve pro JIT não achar que as buscas
    // "não fazem nada" e tirar elas da medição.
    static long sumidouro = 0;

    public static void main(String[] args) throws IOException {
        Random rand = new Random(SEMENTE);
        File arquivoCsv = localizarCsv();

        System.out.println("=== Trabalho 2: tempo de busca x tamanho da estrutura ===");
        System.out.println("Tamanhos:   " + Arrays.toString(TAMANHOS));
        System.out.println("Repeticoes: " + REPETICOES + "\n");

        // aquecimento geral da JVM: roda o próprio método de medição várias vezes
        // antes de começar, pro JIT compilar todo o caminho medido. Sem isso os
        // primeiros tamanhos saíam com tempo inflado. Nada daqui é gravado (csv = null).
        System.out.println("Aquecendo a JVM...");
        Random randAquecimento = new Random(1L);
        for (int rodada = 0; rodada < 15; rodada++) {
            int[] valoresAquecimento = new int[50_000];
            for (int i = 0; i < valoresAquecimento.length; i++) {
                valoresAquecimento[i] = randAquecimento.nextInt(500_000);
            }
            medir(new ArrayLinear(valoresAquecimento.length), valoresAquecimento, BUSCAS_LINEAR, -1, randAquecimento, null);
            medir(new ArrayBinario(valoresAquecimento.length), valoresAquecimento, BUSCAS_BINARIA, -1, randAquecimento, null);
        }

        // false = sobrescreve o arquivo (ver o comentário no topo)
        try (FileWriter csv = new FileWriter(arquivoCsv, false)) {
            csv.write("estrutura,n,log2n,repeticao,buscas,tempoTotalNs,tempoPorBuscaNs\n");

            for (int n : TAMANHOS) {
                for (int rep = 0; rep < REPETICOES; rep++) {
                    // valores a inserir, de 0 a n*10 (mesmo critério do Trabalho 1).
                    // As duas estruturas recebem os MESMOS valores em cada repetição.
                    int[] valores = new int[n];
                    for (int i = 0; i < n; i++) {
                        valores[i] = rand.nextInt(n * 10);
                    }

                    medir(new ArrayLinear(n), valores, BUSCAS_LINEAR, rep, rand, csv);
                    medir(new ArrayBinario(n), valores, BUSCAS_BINARIA, rep, rand, csv);
                }
                System.out.printf("Concluido: n = %d%n", n);
            }
        }

        System.out.println("\nResultados salvos em " + arquivoCsv.getPath() + " (sumidouro = " + sumidouro + ")");
    }

    // Acha a pasta dados/ tanto rodando da raiz do repositório quanto de dentro
    // de src/ (o Code Runner do VS Code roda de dentro da pasta do arquivo).
    static File localizarCsv() {
        File pasta = new File("dados");
        if (!pasta.isDirectory() && new File("../dados").isDirectory()) {
            pasta = new File("../dados");
        }
        pasta.mkdirs();
        return new File(pasta, NOME_CSV);
    }

    // Popula a estrutura, aquece, mede o tempo das buscas e grava uma linha no CSV.
    // Se csv for null, é só aquecimento e nada é gravado.
    static void medir(Estrutura estrutura, int[] valores, int buscas, int rep,
                      Random rand, FileWriter csv) throws IOException {
        int n = valores.length;
        for (int v : valores) {
            estrutura.inserir(v);
        }
        estrutura.finalizar(); // só faz algo no ArrayBinario

        // sorteia as chaves ANTES de ligar o cronômetro, pra não medir o tempo do Random.
        // Todas as chaves existem na estrutura (busca sempre com sucesso).
        int[] chaves = new int[buscas];
        for (int i = 0; i < buscas; i++) {
            chaves[i] = valores[rand.nextInt(n)];
        }

        // aquecimento: descarta as primeiras buscas
        for (int i = 0; i < WARMUP; i++) {
            if (estrutura.buscar(valores[rand.nextInt(n)])) sumidouro++;
        }

        // tempo de busca de verdade
        long inicio = System.nanoTime();
        for (int chave : chaves) {
            if (estrutura.buscar(chave)) sumidouro++;
        }
        long tempoTotalNs = System.nanoTime() - inicio;

        if (csv == null) return; // chamada de aquecimento: não grava nada

        double tempoPorBuscaNs = (double) tempoTotalNs / buscas;
        double log2n = Math.log(n) / Math.log(2);

        // Locale.ROOT garante ponto como separador decimal no CSV
        csv.write(String.format(Locale.ROOT, "%s,%d,%.6f,%d,%d,%d,%.3f%n",
                estrutura.nome(), n, log2n, rep, buscas, tempoTotalNs, tempoPorBuscaNs));
    }
}
