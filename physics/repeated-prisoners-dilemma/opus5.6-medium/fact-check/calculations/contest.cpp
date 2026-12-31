// Independent rerun of Axelrod's second contest with the original Fortran programs (public archive Axelrod-Python/TourExec).
// build: g++ -O2 -o contest contest.cpp -ldl      run: ./contest LIBRARY.so CONTESTS SEED FRESH OUT.bin
// LIBRARY.so: the 63 programs compiled together. FRESH 1: every program starts every game with clean memory. FRESH 0: memory is left as the last game left it.
// Every program gets two private copies of the library, so no two players ever share memory. Output: score of each program in each contest, by game length, with and without the game against its own twin.
#include <dlfcn.h>
#include <link.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
#include <algorithm>
#include <filesystem>
#include <unistd.h>
typedef int (*Fn)(int*, int*, int*, int*, float*, int*);
struct Seg { char* p; size_t n; std::vector<char> clean; };
struct Prog { Fn f; std::vector<Seg> mem; void wash() { for (auto& s : mem) memcpy(s.p, s.clean.data(), s.n); } };
static std::string look; static Prog* now;
static int seg(dl_phdr_info* i, size_t, void*) {
  if (look != i->dlpi_name) return 0;
  for (int k = 0; k < i->dlpi_phnum; k++) { auto& h = i->dlpi_phdr[k]; if (h.p_type != PT_LOAD || !(h.p_flags & PF_W)) continue;
    char *a = (char*)i->dlpi_addr + h.p_vaddr, *b = a + h.p_memsz;
    for (int q = 0; q < i->dlpi_phnum; q++) { auto& r = i->dlpi_phdr[q]; if (r.p_type == PT_GNU_RELRO) { char* e = (char*)(((size_t)(i->dlpi_addr + r.p_vaddr + r.p_memsz)) & ~4095UL); if (e > a) a = e; } }
    now->mem.push_back({a, (size_t)(b - a), std::vector<char>(a, b)}); }
  return 1; }
int main(int c, char** v) {
  const int L[5] = {63, 77, 151, 156, 308}, pay[2][2] = {{3, 0}, {5, 1}}; int N = atoi(v[2]), fresh = atoi(v[4]);
  std::vector<Prog> pr[2]; std::string dir = (std::filesystem::temp_directory_path() / ("libs" + std::to_string(getpid()))).string(); std::filesystem::create_directory(dir);
  for (int s = 0; s < 2; s++) { pr[s].resize(63); for (int i = 0; i < 63; i++) { std::string f = dir + "/" + std::to_string(s * 100 + i) + ".so"; std::filesystem::copy_file(v[1], f); void* h = dlopen(f.c_str(), RTLD_NOW | RTLD_LOCAL); if (!h) { puts(dlerror()); return 1; }
      pr[s][i].f = (Fn)dlsym(h, ("k" + std::to_string(i + 31) + "r_").c_str()); look = f; now = &pr[s][i]; dl_iterate_phdr(seg, 0); } }
  std::filesystem::remove_all(dir); std::mt19937_64 g(atoi(v[3])); std::uniform_real_distribution<float> u(0, 1); FILE* o = fopen(v[5], "wb"); long lead = -1000, wins = 0; static double all[63][63]; std::vector<int> hall;
  for (int r = 0; r < N; r++) { static int S[5][63][63]; for (int q = 0; q < 5; q++) for (int i = 0; i < 63; i++) for (int j = i; j < 63; j++) {
        Prog &A = pr[0][i], &B = pr[1][j]; if (fresh) A.wash(), B.wash(); int a = 0, b = 0, x = 0, y = 0;
        for (int m = 1; m <= L[q]; m++) { int t1 = m, t2 = m, ja = a, jb = b, oa = a, ob = b, xa = x, ya = y, xb = x, yb = y; float ra = u(g), rb = u(g);
          int na = A.f(&ob, &t1, &xa, &ya, &ra, &ja) != 0, nb = B.f(&oa, &t2, &yb, &xb, &rb, &jb) != 0; a = na; b = nb; x += pay[a][b]; y += pay[b][a]; }
        S[q][i][j] = x; if (i != j) S[q][j][i] = y; if (i == 61 || j == 61) if (i != j) { long d = i == 61 ? x - y : y - x; lead = std::max(lead, d); wins += d > 0; } }
    int b71 = 0; for (int i = 0; i < 63; i++) for (int j = 0; j < 63; j++) { int t = 0, w = 0; for (int q = 0; q < 5; q++) t += S[q][i][j], w += S[q][j][i]; all[i][j] += t; if (i == 40 && j != 40) b71 += t > w; } hall.push_back(b71);
    static int out[2][5][63]; for (int q = 0; q < 5; q++) for (int i = 0; i < 63; i++) { int t = 0; for (int j = 0; j < 63; j++) t += S[q][i][j]; out[0][q][i] = t; out[1][q][i] = t - S[q][i][i]; } fwrite(out, sizeof out, 1, o); }
  fclose(o); printf("%d contests, fresh memory %d: Tit for Tat outscored its opponent in %ld games; best lead at the end of a game %ld\n", N, fresh, wins, lead);
  std::vector<std::pair<int,int>> z; for (int i = 0; i < 63; i++) { int w = 0; for (int j = 0; j < 63; j++) w += all[i][j] > all[j][i] + 1e-9; z.push_back({w, i + 31}); } std::sort(z.rbegin(), z.rend());
  printf("opponents outscored on average over all contests: k%d %d, k%d %d, k%d %d, Tit for Tat %d\n", z[0].second, z[0].first, z[1].second, z[1].first, z[2].second, z[2].first, [&] { for (auto& p : z) if (p.second == 92) return p.first; return -1; }());
  std::sort(hall.begin(), hall.end()); printf("opponents k71 outscored in one contest: lowest %d, middle %d, highest %d\n", hall[0], hall[hall.size() / 2], hall.back()); }
