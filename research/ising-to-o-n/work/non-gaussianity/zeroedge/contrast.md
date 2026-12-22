# 两色删圈率之差与一次大损失

**研究推导，待复核。** 下文把[二次跳变 (3)](variation.md#二次跳变是单色测试)写成一个**同色**协方差加可控误差。这个误差只看损失加权的无根圈的时间二矩，可与[删去磁链后的纯二荷损失](../interior/loop.md#交换披露的次序)直接对接。另给一个不使用二色条件方差集中的充分条件。

## 记号和结论

在固定平方半径 $P$ 的有限铁磁 XY 图上，用[两色耦合](color.md)的记号。把[无根圈](../interior/loop.md#不指定根的正测度)按各点总时间 $L$ 推前。使用绝对时间，未乘余图配分比的测度记为 $\rho$，于是
$$
   d\mathcal L_P(L)=\frac{Z(P-L)}{Z(P)}\,d\rho(L),
       \qquad R_x(dL)=L_x\,\rho(dL).
$$
超出剩余平方半径时配分按零计算。令 $A\sim\nu_P$，$B=P-A$。对只读 $L$ 的实函数 $w$ 定义单色读数
$$
     K_w(B)=\frac{\int w(L)\,\psi(B-L)\,d\rho(L)}{2\psi(B)}.
$$
在 $w\in L^1(\mathcal L_P)\cap L^2(\mathcal L_P)$ 时有
$$
       \boxed{\quad
       \mathbb E_{\nu_P}(K_w(A)-K_w(B))^2
                      \le\int w^2\,d\mathcal L_P .
       \quad}                                                        \tag{1}
$$

对给定 $v\ge0$ 记 $\chi(L)=v\cdot L$，$\delta(L)=V(P)-V(P-L)$，并写
$$
   b=\int\chi\delta\,d\mathcal L_P,\qquad
   q=\int\chi\delta^2\,d\mathcal L_P,\qquad
   e=\int\chi^2\delta\,d\mathcal L_P.
$$
那么
$$
  \boxed{\quad
  |q+2\operatorname{Cov}_{\nu_P}(T(A),K_{\chi\delta}(A))|
           \le 2\sqrt{\operatorname{Var}_{\nu_P} T\ V(P)\ e}.
  \quad}                                                             \tag{2}
$$
事实上[单色测试 (3)](variation.md#二次跳变是单色测试)的 $W_P=K_{\chi\delta}$，交换 $B$ 为 $A$ 的误差用 (1)、Cauchy–Schwarz 和 $\delta\le V(P)$。因此在 $V(P)=O(1)$ 且 $e=o(1)$ 时，要有 $q$ 不趋零，同色测试和条件 Ising 方差必须有严格的**负**协方差。这里 $\operatorname{Var}T\le\mathbb E U^4\le 3V^2$，$U$ 是实际纵向磁窗，第一步是条件 Jensen，第二步用零点乘积。

在原图 $P=1$ 时，若 $v$ 是[二访余项 (3)](../interior/loop.md#传递到内区)中的时间探针，$e$ 正是其损失测度二矩对两端按 $f_a f_b/2$ 求和。也可用[保留纯二荷](../branch/erasure.md)及该二访余项页的去对角估计检验。这里是一个给定初图的判据，对沿随机削弱过程的后续图仍需分别检验。

## 证明两色差

先取所有 $P_i>0$。用充分大的正对角矩阵 $S$，对每一色分别取独立 Poisson 随机测度，强度为
$$
                     \tfrac12 e^{-\operatorname{tr}(S\operatorname{diag}L)}
                             \rho(dL).
$$
每色各点总时间的密度正比于 $e^{-\sum S_{ii}A_i}\psi(A)$。确实单点零步圈的强度是 $\tfrac12 e^{-S_{ii}s}\,ds/s$，其总和为形状 $1/2$ 的 Gamma 变量。非零步圈总强度为
$$
 \frac12\sum_{k\ge1}\frac1k\operatorname{tr}((S^{-1}K)^k)
               =-\tfrac12\log\det(I-S^{-1}K)
$$
其中 $K_{ij}=J_{ij}/2$，对角为零。以 $S+D$ 和 $S$ 的该式作差，再乘零步圈的 Laplace 变换，就得到
$\det(S-K)^{1/2}/\det(S+D-K)^{1/2}$，与[实高斯变换](color.md#卷积证明)一致。

给定两色总和为 $P$，两色分别的总和为 $A,B$，条件律是 $\nu_P$。给定 $A,B$ 后，第一色所有圈的 $w$ 之和的条件期望是 $K_w(A)$。这是在 Poisson 积分中指定一个圈，其余的总时间密度为原密度在 $A-L$ 处的值，指数因子约去。第二色同理。另一方面，给定合并圈集时，两色是逐圈独立的公正符号，总和 $P$ 对颜色不加限制。所以两色的 $w$ 之和作差，给定 $P$ 的二阶矩等于所有圈的 $w^2$ 之和的期望。再指定一次圈，此期望是 $\int w^2d\mathcal L_P$。条件 Jensen 即得 (1)。

这一步可以先用连续且紧支、在零附近为零的 $w$。Poisson 条件化先给几乎处处的 $P$。右侧在严格正的 $P$ 上连续，因 $\rho$ 在支撑内有限且不在 $L_i=P_i>0$ 上带质量。左侧也连续。事实上对支撑内的 $L$ 有 $|w(L)|\le C\sum_i L_i$，故[单色卷积公式 (3)](color.md#卷积证明)给 $|K_w(A)|\le C\sum_i A_i$。在正正交象限内部，$K_w$ 连续。可按步列积分，每点的各次停留缩放到以 $A_i$ 为单位的单纯形，留下可积权 $(1-\sum t)^{-1/2}$ 和连续的被积函数，步列尾在紧集上由各点单纯形积分的阶乘分母统一控制。再对 $A_i/P_i$ 作反正弦积分即得连续。所以 (1) 在所有正 $P$ 成立。一般 $w$ 按两个范数逼近，$\nu_P |K_w(A)|\le\int |w|d\mathcal L_P/2$ 保证识别极限。

## 无根圈上的增幅

定义
$$
    m(L)=\mathbb E_{A'\sim\nu_{P-L}}
                          [T(A'+L)-T(A')]\ge0 .
$$
即全条已选圈的时间都加给第一色时，在其余图上的平均增量。由卷积代入，
$$
  2\mathbb E_{\nu_P}\big[T(A)(K_w(A)-K_w(B))\big]
             =\int w m\,d\mathcal L_P .
$$
(1) 和对偶给
$$
           \int m^2\,d\mathcal L_P\le4\operatorname{Var}_{\nu_P}T .
                                                                    \tag{3}
$$
这给出另一种充分条件。若 $V(P)$ 有界，$e\to0$，并且对每个 $\epsilon>0$ 都有
$$
           \mathcal L_P\{\delta>\epsilon\}=O_\epsilon(1),
                                                                    \tag{4}
$$
则只要 $b=O(1)$ 就有 $q=o(1)$。因为小损失的部分至多 $\epsilon b$，大损失的部分由 Cauchy–Schwarz 至多 $\sqrt{e V(P)^3\mathcal L_P\{\delta>\epsilon\}}$。特别是 (3) 已保证把 (4) 中的 $\delta$ 换成 $m$ 后成立。

反过来，若 $b,V(P)$ 有界、$e\to0$ 而 $q$ 有正下界，则存在固定 $\epsilon>0$，对每个固定 $\eta>0$，
$$
   \int_{\{\delta>\epsilon,\ m<\eta\}}\chi\delta^2\,d\mathcal L_P
      \ \text{有正下界},\qquad
   \mathcal L_P\{\delta>\epsilon,\ m<\eta\}\gtrsim 1/e .               \tag{5}
$$
确实 $m\ge\eta$ 的部分由 (3) 和前一段的 Cauchy–Schwarz 消失。这要求同一组圈经常满足两项条件，在 XY 上删去它会显著降低方差，但把它的全部时间添回一个条件 Ising 系统时，平均增量可以任意小。[长链例子](chain.md)能在指定时间上实现这种分离，它没有给出 (5) 所需的发生频率。

## 同时挑多个圈

(3) 还可在所有阶同时求和。取 $k$ 枚不同圈，写 $S=\sum_{j=1}^k L^j\le P$，
$$
 d\mathcal L_P^{(k)}
     =\frac{Z(P-S)}{Z(P)}\prod_j d\rho(L^j),\qquad
 m_k=\mathbb E_{A'\sim\nu_{P-S}}
   \sum_{D\subseteq\{1,\ldots,k\}}(-1)^{k-|D|}
                       T\Big(A'+\sum_{j\in D}L^j\Big).
$$
则 $m_1=m$ 且
$$
   \sum_{k\ge1}\frac1{4^k k!}\int m_k^2\,d\mathcal L_P^{(k)}
                        \le \operatorname{Var}_{\nu_P}T .             \tag{6}
$$
证明在合并圈集上以 $\pm1$ 记每枚圈的公平颜色。取有限多阶，在第 $k$ 阶对每个无序 $k$ 元子集，把其颜色之积乘对称测试 $w_k(L^1,\ldots,L^k)$ 后求和，记各阶总和为 $Y$。先使测试连续、紧支，每枚圈的总时间均有正下界。不同子集的颜色积正交，所以
$$
  \mathbb E Y=0,\quad
  \mathbb E Y^2=\sum_k\frac1{k!}\int w_k^2\,d\mathcal L_P^{(k)},\quad
  \mathbb E[T(A)Y]=\sum_k\frac{1}{2^k k!}
                           \int w_k m_k\,d\mathcal L_P^{(k)}.
$$
最后一步是指定这些圈后先取它们的颜色平均，余下两色平方幅度在总和 $P-S$ 下按原核分配。先对几乎处处的 $P$ 用 Cauchy–Schwarz，再以显式积分的连续性传到所有正 $P$。对固定 $P$ 作平方可积逼近和对偶，最后放开阶数，即得 (6)。
