# 真实割边次数上的局部差分平方和

**研究推导，待复核。** 使用[逐实色割边次数](../plateau/port.md#局域表示)。在真实零场次数律下，沿同色的一条边加两份副本，或沿一个小方格各加一份，均保留顶点奇偶性。下文对一般读数给期望差分的 Bessel 界，对有界次数多项式则把差分移到期望以内。两种估计均不付割面大小。

## 允许的改动

先取有限铁磁单位球面图，固定有限整数 $N\ge2$，顶点度数、边强及所用边强的倒数有统一上界。以 $\lambda=(e,a)$ 编号一条边及一种实色，$n_\lambda$ 是幂级数次数，$J_\lambda=J_e$。$\mathscr C$ 是任意一批要读的边色对，$M=n|_{\mathscr C}$。可取一整圈割边的全部实色。给定图上全部次数，各点平方振幅的条件律是独立的 Dirichlet，参数为 $1/2+d_{ia}$，$2d_{ia}$ 为 $i$ 点第 $a$ 色总度。

取非负整数改动 $h$，满足每点每色总度均为偶数，且 $1\le |h|_1\le L$，支撑连通。$L$ 固定。允许的改动组成集合 $\mathcal H$，可取上述定义下全部改动。记
$$
    D_h F(n)=F(n+h)-F(n),\qquad D_E=\prod_{h\in E}D_h
$$
其中 $E$ 可为多重集。用于 $F(M)$ 时只改动 $h$ 在割边上的限制。特别 $h=2\mathbf1_\lambda$ 只动一条边。若同一面上两条相邻割边同色，单位方格改动在割面上给这两条边各加一。

## 对任意平方可积读数

取固定正整数 $m$。有
$$
   \boxed{\quad \sum_{E:\ |E|=m}|\mathbb E D_E F|^2
                                      \le C_m\mathbb E |F|^2 .\quad} \tag{1}
$$
若只取每个 $E$ 内各改动的顶点集两两不交，常数可取 $C^m$，$C$ 与 $m$ 无关。这里求和按无序多重集，各 $F$ 可取固定实 Hilbert 空间值。

记次数概率为 $p(n)$。下文省略 $F$ 与次数表的内积符号。对任意允许的总改动 $h$，写
$$
     R_h(n)=\mathbf1_{\{n\ge h\}}p(n-h)/p(n).
$$
只在 $p(n)>0$ 上使用。支撑加 $h$ 后仍在支撑内，因而
$$
    \mathbb E D_E F=\mathbb E F L_E,\qquad
    L_E=\sum_{A\subseteq E}(-1)^{m-|A|} R_{\sum_{h\in A}h}.
$$
子集按编号。由[点权](../plateau/port.md#局域表示)，$R_h$ 只读接触 $h$ 顶点集的边数，且以这些次数的固定多项式为上界，系数及次数只依赖 $|h|_1$ 和固定图参数。确实边权比给下降阶乘和 $J_\lambda^{-h_\lambda}$，点权比的分子中每去掉一对腿至多付 $N/2+d_i$，分母中每份至少 $1/2$。

在给出所有坐标绝对值 $u$ 和各 $n_\lambda$ 的奇偶 $p_\lambda$ 后，所有 $n_\lambda$ 独立，分别是均值参数
$$
              a_\lambda=J_{xy}u_x^b u_y^b,\qquad\lambda=(xy,b)
$$
的 Poisson 数条件于奇偶 $p_\lambda$。这直接从边指数展开、先对符号求和得到。条件指数矩在 $0<a_\lambda\le \sup J$ 上一致有界。故 $\|L_E\|_2\le C_m$，前面的换元也适用于平方可积读数。若各改动顶点不交，则 $R_{\sum h}=\prod R_h$，$L_E=\prod_{h\in E}(R_h-1)$。将每项用邻边次数的多项式放大，每个 $n_\lambda$ 最多在两个改动的界中出现。按上述条件独立性得到 $\|L_E\|_2\le C^m$。

Gram 矩阵有
$$
         \mathbb E L_E L_{E'}=\mathbb E D_E L_{E'} .
$$
若 $E$ 中有一个改动的顶点集不碰 $E'$ 的任一顶点，则为零。反向同理。每个顶点可在有界多个允许改动中出现，所以固定 $E$ 后，可能非零的 $E'$ 只能从 $C m$ 个改动中取 $m$ 个，多重集数至多 $C_1^m$。用行和界和对偶即得 (1)。

## 多项式的二阶能量

若 $F(M)$ 是总次数至多 $k$ 的多项式，$\partial_\lambda$ 表把次数表当作实变量的通常偏导，则
$$
 \boxed{\quad
  \sum_{\lambda_1,\ldots,\lambda_j\in\mathscr C}
    \mathbb E|\partial_{\lambda_1}\cdots\partial_{\lambda_j}F|^2
                 \le C_{k,j}\mathbb E|F|^2,\qquad 1\le j\le k .
  \quad}                                                           \tag{2}
$$
这里允许任意重复。多项式总次数和实际副本数是不同的量。证明先估 $D_\lambda=D_{2\mathbf1_\lambda}$。

固定 $u,p_\lambda$ 后的独立乘积概率记为 $\nu$。在一维边缘 $\mu$ 上，对次数至多 $k$ 的多项式 $P$，
$$
 \begin{aligned}
       a_\lambda^2\mu|P(n+2)-P(n)|^2&\le C_k\operatorname{Var}_\mu P,\\
          \mu(1+n)^2|P(n)|^2&\le C_k\mu|P(n)|^2 .
 \end{aligned}                                                       \tag{3}
$$
第二式在任何固定次幂替代平方时也成立。写 $n=p_\lambda+2l$。$0\le l\le k$ 的概率与 $a_\lambda^{2l}$ 可比，其余位置由这 $k+1$ 个值插值，系数以 $C_k(1+l)^k$ 上控。对 $l>k$ 的固定幂加权尾质量至多 $C_k a_\lambda^{2k+2}$。这给第二式。第一式也可先减去 $\mu P$，再对平移后的位置按 $l'=l+1$ 取权，$a_\lambda^2\mu(l'-1)/\mu(l')$ 至多 $C(1+l')^2$，用第二式即得。

由于 $\nu$ 是乘积律，按各变量分解为常数和均值零的正交分量，$F$ 的每个非零分量最多含 $k$ 个变量。故按第一式
$$
    \sum_{\lambda\in\mathscr C}\nu\big(a_\lambda^2 |D_\lambda F|^2\big)
     \le C_k\sum_\lambda\nu\operatorname{Var}_{\mu_\lambda}F
     \le C_k k\,\nu |F|^2 .                                          \tag{4}
$$
只在求相应的一维方差时固定其它变量。

最后去掉 $a_\lambda^2$。对任意次数至多 $k$ 的多项式 $G(n)$，由给出 $n$ 后的点权，
$$
   \mathbb E[a_\lambda^2\mid n]
      =J_{xy}^2\frac{1/2+d_{xb}}{N/2+d_x}
                 \frac{1/2+d_{yb}}{N/2+d_y}
      \ge \frac{c}{(1+d_x+d_y)^2}.
$$
另一方面对接触 $x,y$ 的有界多条边用 (3) 第二式后再平均，
$\mathbb E(1+d_x+d_y)^2 |G|^2\le C_k\mathbb E |G|^2$。故 Cauchy 给
$$
                   \mathbb E |G|^2\le C_k\mathbb E a_\lambda^2 |G|^2 .
$$
将它用于 $G=D_\lambda F$，在 (4) 对 $u$ 及奇偶平均，即得 $\sum_\lambda\mathbb E |D_\lambda F|^2\le C_k\mathbb E|F|^2$。固定次数以下严格有
$$
          \partial_\lambda=\tfrac12\sum_{r=1}^k
                       (-1)^{r+1}D_\lambda^r/r .
$$
反复使用刚得的差分界即证 (2)。也可在每次微分后把放出的下标放入值空间。

以上估计对任意有限周期大小一致。在原温度取偶周期热力学极限，只用固定有限边表时，所需的次数矩均收敛，见[实色端口](../plateau/port.md#磁端和不交盒的外权)。另见[端口多项式](portpoly.md)。
