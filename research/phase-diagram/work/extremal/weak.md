# 每点总耦合小时全部次数有严格余量

研究推导，待复核。令 $d\ge2$，记号沿用[整批撤路](route.md)。$\ell$ 是两端之间最少的边数。

## 结论

存在只依赖 $d$ 的常数 $\epsilon_d,c_d>0$，使任意有限连通图、任意正耦合表，只要 $D=\max_v\sum_{e\ni v}J_e\le\epsilon_d$，便同时有
$$
 \boxed{\quad
    U_n=\log h_{n+1}-\frac{\lambda_{n+1}}{\lambda_n}\log h_n
        \ \ge\ c_d\ell\log(2/D)
                    \qquad(n\ge1).\quad}                            \tag{1}
$$
尤其 $h_n^{1/\lambda_n}$ 严格递增，且可作[整图匹配下的内部替换](replace.md#判据)。不要求点度、回路数、耦合比有界。允许串入任意多块这样的图以及任意有球谐对数凸性的两端核，外接图仍可按替换定理任取。

若固定任一有限图与正耦合表，$D$ 无限制，则
$$
 \boxed{\quad
     q_n=\ell n\log n+O(n),\qquad
               U_n=\ell\log n+O(1) .\quad}                          \tag{2}
$$
因此在定图上可能违背严格根比较的只有有限个次数。也仅需检验有限处的局部峰就能判定替换充分条件。

## 公共代价

取[熵比较 (1)](route.md#两个不等式)中的 $S,L,c$，写
$$
       d_n=2n+d-1,\quad \nu_n=d_n/\lambda_n .
$$
因 $L\ge n\ell$，$\log B_n=O_d(\log(1+n))$，有
$$
   nU_n\ \ge\ (n\nu_n-1)q_n-(1+c)L-\log B_n,\qquad
                n\nu_n-1=\frac{n+1}{n+d-2}.                        \tag{3}
$$
右端 $q_n$ 的系数有正底，只依赖 $d$。$D\le1$ 时 $c$ 只依赖 $d$，且 $S\ge L\log(2/D)$。代入 $q_n\ge S-L-\log B_n$，取充分小的 $\epsilon_d$ 即得 (1)，以及 $q_n\ge c_d n\ell\log(2/D)$。

## 定图的大次数

一般耦合下在起点必有 $a_x=n$，所以
$$
       S\ge n\log n+L\log(2/D).
$$
更精确地用凸性，$S\ge L\log[2L/(D|V|)]\ge L(\log n-O(1))$。反向只取固定一条最短简单路上的 $n$ 份相同流，其余有向幂为零。由半径积分在忽略横向坐标的耦合后只损失定图常数，得到
$$
      h_n\ \ge\ c B_n^{-\ell}
                    \prod_{e\in P}\frac{(J_e/2)^n}{n!}.
$$
故 $q_n\le\ell n\log n+O(n)$。配合撤路界，有 $L=\ell n+O(n/\log n)$，进而得 (2) 第一式。(3) 给 $U_n\ge\ell\log n-O(1)$。再由[次数对数凹性](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)，有 $q_{n+1}-q_n\ge q_n/n$，故 $U_n\le(\nu_n-1/n)q_n=\ell\log n+O(1)$。

## 峰的高度

令 $b_n=(q_{n+1}-q_n)/d_n$。同[长热核图](long.md#在外接图中排除有害的峰)，只须排除在 $b_{n-1}<t\le b_n$ 时有 $R_n(t)=h_n e^{\lambda_n t}\ge1/k_t(1)$。由次数对数凹性及 $q_0=0$，
$$
         t\ge q_1/(2n+d-3),\qquad
         \log R_n(t)\le-\lambda_n U_n/d_n .
$$
又 $\lambda_n/d_n\ge c_d n$，而 $k_t(1)\le C_d(1+t^{-(d-1)/2})$，由次数 $j$ 的维数为 $O_d((1+j)^{d-2})$ 即得。故定图时由 (2) 仅余有限个 $n$。在 (1) 的范围内，若有必要再减小 $\epsilon_d$，右端指数衰减压过 $k_t(1)$ 的多项式上界，对全部 $n$ 同时排除。串联时 $q_1,U_n$ 可加，球谐对数凸性块的两量均非负，故只要串联中至少有一块满足 (1)，同一估计仍可用。只有对数凸块则无需此估计。
