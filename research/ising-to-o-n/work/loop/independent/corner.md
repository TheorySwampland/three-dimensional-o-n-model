# 四副本定向的同色条件与谱比较

## XY 的同色条件

沿用[四副本记号](../../triality/identity.md)。固定一张有标号的多重图 $M$ 与一种源 $q_i$。以翻转集标记定向，将散度 $q_i$ 的集合写成 $A\subset\mathbb F_2^{E(M)}$。定义

$$
K(T)=|A\cap (A+T)|=n_0(T)n_i(M\setminus T),\qquad
g(T)=\frac{W_j(M\setminus T)}{n_i(M\setminus T)},\qquad j\ne i.
$$

零分母处令 $g=0$。记另外一种配对为 $k$，则 $K(1-g)=n_0(T)W_k(M\setminus T)$。

在 $A$ 中四个异或和为零的有序元素上均匀取样，记其前两个、第一和第三个元素的差分别为 $T,U$。当 $A$ 非空时，边缘律为 $K(T)^2/\sum_R K(R)^2$。按 [Walsh 变换](../../triality/identity.md) 中的矩阵，还可把同一样本视作四色边分割。第一色 $R$ 为源 $q_i$，其余三色无源，均带各自的定向。集合 $M\setminus T$ 为第一色和某一种无源色的并，$M\setminus U$ 同理。

在第一色 $R$ 的定向上均匀抽入出配对，记端头配对为 $J$。给定 $T$，写 $D=M\setminus T$。由[平方三角](../../walsh/cone.md)，

$$
\Pr(J=j\mid T)
=\frac{\sum_{R\subset D}W_j(R)n_0(D\setminus R)}{n_i(D)^2}
=\frac{W_j(D)\sum_h W_h(D)-W_i(D)W_k(D)}{n_i(D)^2}.
$$

若 $W_j\le W_k$，则该概率至多 $g(T)$。若 $W_j\ge W_k$，则交换 $j,k$ 后的结论适用。因此 $\mathbf1_{g(T)\ge1/2}$ 和 $\mathbf1_{J=j}$ 的分歧概率至多 $2\mathbb E[g(T)(1-g(T))]$。对 $U$ 同理。于是

$$
\Pr\{\mathbf1_{g(T)\ge1/2}\ne\mathbf1_{g(U)\ge1/2}\}
\le 4\,\frac{\sum_T n_0(T)^2 W_j(M\setminus T)W_k(M\setminus T)}{\sum_T K(T)^2}.
$$

这是一个由四阶亏损控制的配对一致性条件。在 $g$ 处截断带来的 $\ell^2$ 误差平方同样不超过分子中的求和。若能据此将 $K g$ 在相同误差量级内近似为 Fourier 变换非负的函数，就能处理四副本公式里的负值。

## 单凭这个条件不够

以下构造针对一般集合 $A$，没有实现为 XY 的散度切片。它表明即使把定向集合的自相关结构和上面的同色条件结合起来，仍须另用净流守恒或局部配对的性质。

令 $q=2^k$，$n=q^3+1$，取群 $B\oplus\mathbb F_2^n$，其中 $|B|=q$。令 $A_0$ 为 $B$ 与第二分量的 $n$ 个标准基向量的并。记 $K_0=1_{A_0}*1_{A_0}$，卷积使用计数测度。称 $T\in B\setminus\{0\}$ 为特殊差。在这些点上 $K_0(T)=q$。若四个异或和为零的元素中前两个的差特殊，则四个元素均须属于 $B$，此时第一、第三个的差以 $1-1/q$ 的概率特殊。

取 $A=A_0^m$，$K=K_0^{\otimes m}$。各坐标预先赋予独立的等概率符号 $\xi_r$，将 $T$ 按首个出现特殊差的坐标的符号染成 $s(T)=\pm1$，全无特殊差时补一个固定符号。于是对于任意固定的符号赋值，

$$
\Pr\{s(T)\ne s(U)\}\le 2/q.
$$

事实上在首个有任一特殊差的坐标上，只有一方特殊的条件概率为 $2/(q+1)$。

尽管如此，可选定 $m$ 和符号使得 $K(1+s)/2$ 的 Fourier 负部平方均值至少为绝对常数乘 $\sum_T K(T)^2$。证明如下。以 $\mathbb E$ 表示对单坐标均匀特征取平均，令

$$
X=\widehat K_0=(q\mathbf1_{\chi|_B=1}+S_n)^2,\qquad
Y=\widehat{K_0 1_{B\setminus\{0\}}}=q^2\mathbf1_{\chi|_B=1}-q,
$$

其中 $S_n$ 为 $n$ 个独立均匀符号之和，与 $\chi|_B$ 独立。由奇偶性 $X>0$。置 $d\nu=X^2d\Pr/\mathbb E X^2$，$L=Y/X$。Parseval 给出

$$
\mathbb E_\nu L=\mathbb E_\nu L^2=p
=\frac{q^2(q-1)}{\mathbb E X^2}\sim\frac1{3q^3}.
$$

最后一步用 $\mathbb E S_n^4=3n^2-2n$。取 $m=\lfloor1/p\rfloor$。对每个固定的 $\epsilon>0$，

$$
m\mathbb E_\nu[L^2;|L|>\epsilon]\longrightarrow0.
$$

因为条件于 $\chi|_B$，该事件要求 $|S_n+q\mathbf1_{\chi|_B=1}|<q/\sqrt\epsilon$，单个点概率至多 $O(n^{-1/2})$。乘以条件确定的 $Y^2$ 后求均值即得。

在 $\nu^m$ 下，$\max_r |L_r|\to0$、$\sum_r L_r^2\to1$ 均依概率成立。后式可将各项截到 $|L_r|\le\epsilon$，截断和的方差至多 $\epsilon^2mp$，再令 $\epsilon\downarrow0$。由 Kolmogorov 最大不等式，概率有正的统一下界时 $\max_t|\sum_{r\le t}L_r|\le4$ 且 $1/2\le\sum L_r^2\le2$，并可同时要求 $\max|L_r|\le\epsilon_q$，其中 $\epsilon_q\downarrow0$ 充分慢。此事件上所有 $P_t=\prod_{r\le t}(1-L_r)$ 都落在固定区间 $[e^{-8},e^8]$。

直接按第一个特殊差分解可得

$$
\frac{\widehat{K s}}{\widehat K}=\sum_{r=1}^m \xi_r P_{r-1}L_r+ P_m
$$

（无特殊差时取正号）。在上述事件上，条件于特征，随机符号和的方差有正的统一下界和有限上界，最大系数趋零。由独立有界三角阵列中心极限定理，该和小于 $-2-e^8$ 的概率有正的统一下界。这也可由任取反例子列再抽方差收敛子列得到。故在符号与特征的乘积律下，右端小于 $-2$ 的概率有正的统一下界。对符号取平均后选定一种赋值，以 $\nu^m$ 的定义还原即得所称的 Fourier 负部估计。

该构造排除了把上述二色一致性单独升级为正定近似的步骤。它不排除利用 XY 的三种源之间的关系，也不排除仅对四臂插入允许的谱权重作较弱的比较。
