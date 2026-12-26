# 树上计数的上下方差界

**研究推导，待复核。** 用[物理树的递推 (2)–(4)](../nullcone/prune.md#递推)，以下只讨论非负整数的部分。给出两种方差界，用于[常数一的软势比较](tree.md)。树可以有任意多级、各点可以有任意多子边。

## 传递核

取 $N\ge3,\ \alpha=N/2$，令
$$
      q=1/15,\qquad \rho=1-q,\qquad \ell=5q/4 .
$$
每条无向边的强度 $2a$ 可以不同，要求 $a^2\le q\alpha^2$。按[星形图的记号](star.md#传到根以后再配方)，
$$
 b_j=a\,d_{j+1}/d_j,\qquad
 d_j=\frac{F_\alpha^{(j)}(a^2)}{F_\alpha(a^2)},\qquad
          F_\alpha(x)=\sum_{l\ge0}\frac{x^l}{l!(\alpha)_l}.
$$
在树上任取根，从叶向根读。一个点的输入是随机数 $n$，等于本地独立的 Poisson 数加各子边送来的数之和。给定输入为 $n$，按以下概率独立抽一枚 $k$ 沿本点的父边送出，
$$
       p_{nk}=\binom nk(\alpha+k)_{n-k} a^{2k}d_{n+k},
                          \qquad 0\le k\le n .
$$
期望用 $\mathbb E_n$。零边恒送零，以下可取 $a>0$。

### 上界

对任意一处输入 $n$ 以及任意送出数 $n$，任意实函数 $f$ 均有
$$
      \boxed{\qquad
         \operatorname{Var} f(n)
             \le \rho^{-1}\mathbb E\,n(f(n)-f(n-1))^2 .
         \qquad}                                                     \tag{1}
$$
右端在零点按零计。只需证明有界函数，再对值域截断。

先在一条边上固定输入。置
$$
    \chi(k)=(k+1)\frac{p_{n,k+1}}{p_{nk}}
                 =\frac{(n-k)a b_{n+k}}{\alpha+k},
                        \qquad \chi(n)=0 .
$$
于是 $0\le\chi(k)-\chi(k+1)\le\ell$。确实 $b_j$ 不增，且
$b_j\le a/(\alpha+j),\ (b_j-b_{j+1})/b_j\le1/(\alpha+j+1)$ 由[单边递推 (6)](star.md#计数留下的二次项)得到。将三个因子分别作差，得到上界
$$
        \frac{a^2}{\alpha(\alpha+n)}
                \left(1+\frac n\alpha+\frac n{\alpha+n}\right)
                          \le 5q/4 .
$$

固定 $n$ 时 $p_{n,\cdot}$ 满足常数一的 (1)。用出生率 $\chi(k)$、死亡率 $k$ 的可逆生成元 $\mathcal L$，其负的二次型正是 (1) 右边不乘 $\rho^{-1}$。若 $\mathcal Lf=-\lambda f$，对 $d(k)=f(k+1)-f(k)$ 有
$$
 -\lambda d(k)=\chi(k+1)(d(k+1)-d(k))+k(d(k-1)-d(k))
                          -(1+\chi(k)-\chi(k+1))d(k).
$$
在绝对值最大处读出非常数特征函数必有 $\lambda\ge1$。普通 Poisson 数也有常数一的 (1)，可将独立 Bernoulli 数合计后取极限。下面反复使用独立和保留同一常数，这直接由逐个变量取条件方差后求和的上界得到。

对 $n\ge1$，两份送出数 $k\sim p_{n,\cdot}$ 和 $\tilde k\sim p_{n-1,\cdot}$ 可耦合成
$$
          \tilde k=k-I,\quad I\in\{0,1\},\qquad
               \Pr(I=1\mid k)\le k/n .                              \tag{2}
$$
第一，$p_{nk}/p_{n-1,k}$ 在共同支撑上正比于 $b_{n+k-1}/(n-k)$，按上面的相邻差上界随 $k$ 不减，故 $k$ 随机大于等于 $\tilde k$。第二，给定 $k$ 先按 $k/n$ 的概率减一，所得分布相对于 $p_{n-1,\cdot}$ 的密度在 $j$ 处为
$$
  (\alpha+n-1)\frac{d_{n+j}}{d_{n+j-1}}
             \left(1+\frac{(n-j)a^2}{\alpha+j}
                                      \frac{d_{n+j+1}}{d_{n+j}}\right).
$$
各因子都不增，故这样减后的数随机小于等于 $\tilde k$。要得到 (2)，将从 $j$ 减至 $j-1$ 的总概率取为两份原分布在 $[j,\infty)$ 上的概率差。两项随机序恰好给这个差的下界零和上界 $p_{nj}j/n$。

又由[递推 (6)](../nullcone/prune.md#二次项的非负分解)，
$$
 \mathbb E_n k=a^2(h-g_n),\qquad
        g_n=\mathbb E\frac1{\alpha+n+M},\qquad h=b_0/a ,
$$
其中 $\Pr(M=l)=a^{2l}/[l!(\alpha)_l F_\alpha(a^2)]$。因此
$\mathbb E I=a^2(g_{n-1}-g_n)\le q$。对 $\bar f(n)=\mathbb E_n f(k)$，由 (2) 及 Cauchy 得
$$
        n(\bar f(n)-\bar f(n-1))^2
                  \le q\,\mathbb E_n k(f(k)-f(k-1))^2 .
$$
假定输入满足 (1)。将全方差分成给定输入的方差和条件均值的方差，前者用固定输入的常数一，后者用 (1) 及最后一式，合计的常数是
$1+q/\rho=1/\rho$。由叶向根归纳即得 (1)。

### 下界

取 $A>0,\ \tau>0$，设 $1+A/\tau\ge 1+\ell$。在任意输入 $n$ 处，实变量 $\xi$ 可以依赖全部局部计数及更早的资料，只要求二阶矩有限。对任意实数 $c,x$，
$$
 \boxed{\quad
    A\mathbb E \frac{(\xi-c-nx)^2}{\alpha+n}
          +\frac\tau\alpha\operatorname{Var}\xi
       \ge
       \frac{A}{(1+\ell)(1+A/\tau+(1+\ell)/\alpha)}
             \,\mathbb E\frac n{\alpha+n}\,x^2 .
        \quad}                                                      \tag{3}
$$
逐值对 $\xi$ 配方，保留其均值，左边至少为
$$
          A\mathbb E\frac{(\mathbb E\xi-c-nx)^2}{\alpha+n+\alpha A/\tau}.
$$
下面给定各子边的输入，只留下它们本次送出的数和本点的 Poisson 数，按条件律暂写 $\mathbb E$，将上式分子中的常数固定不动。

令 $\mu=\mathbb E n,\ V=\operatorname{Var} n$，将各项出生率 $\chi$ 相加，包括 Poisson 的常数出生率，记为 $\chi_*$。有
$$
  \mathbb E[n f(n)]=\mathbb E[\chi_* f(n+1)],\qquad
  -\ell V\le\operatorname{Cov}(\chi_*,n)\le0,\qquad
                     \chi_*\le(1+\ell)\mu.
$$
第二式对各独立项用两份拷贝作差即可。末式对每项用 $\chi(0)\le\chi(k)+\ell k$ 取期望。故
$$
 V=\mu+\operatorname{Cov}(\chi_*,n)\ge\mu/(1+\ell),\qquad
 \mathbb E n(n-\mu)^2
       \le(1+\ell)\mu V+\mu .
$$
第二式从 $\mathbb E[\chi_*(n+1-\mu)^2]$ 展开。若 $\mu=0$，(3) 不需证明。否则对任意常数 $d$，
$$
 \begin{aligned}
 \mathbb E\frac{(d-nx)^2}{\alpha+n+\alpha A/\tau}
   &\ge \frac{x^2 V^2}
           {\mathbb E[(\alpha+n+\alpha A/\tau)(n-\mu)^2]}\\
   &\ge \frac{x^2\mu}{(1+\ell)
                 [\alpha(1+A/\tau)+(1+\ell)(\mu+1)]} .
 \end{aligned}
$$
由 $\mathbb E[n/(\alpha+n)]\le\mu/(\alpha+\mu)$ 及所给参数条件，去掉条件即得 (3)。
