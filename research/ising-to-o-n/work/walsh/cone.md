# 定向数的平方与 Walsh 比较

沿用[四副本记号](../triality/identity.md)。本页里每个子图都是带标号边集，$S\subset M$ 允许等号。写 $T=M\setminus S$，$n_i(T)$ 是散度 $q_i$ 的定向数，$n_0$ 固定表示散度零。下标 $i,j,k$ 总为 $1,2,3$ 的一个排列。$W_i=(n_j+n_k-n_i)/2$ 在每张子图上非负，$n_i=W_j+W_k$。所有结论允许外腿重合。

## 平方三角

有比定向数三角不等式更强的结论

$$
n_i(M)^2\le n_j(M)^2+n_k(M)^2.
$$

两份散度 $q_i$ 的定向在边集 $S$ 上相反，在补集上相同。取两份散度的和差除以二，故

$$
n_i(M)^2=\sum_{S\subset M} n_0(S)n_i(M\setminus S).
$$

对两个正项和一个负项使用此式后合并，得

$$
\frac{n_j(M)^2+n_k(M)^2-n_i(M)^2}{2}
=\sum_{S\subset M} n_0(S)W_i(M\setminus S)
=W_i(M)\sum_\ell W_\ell(M)-W_j(M)W_k(M).
\tag{1}
$$

因此 $W_i\ge \min(W_j,W_k)/3$。确实只有 $W_i$ 最小时需要证明，此时 $\sum W\le 3\max(W_j,W_k)$。若最大值非零，结论还可由求解二次不等式加强为 $W_i\ge(\sqrt2-1)\min(W_j,W_k)$。将 $W_j\ge W_k>0$ 且 $W_i<W_k$ 代入 (1)，$W_i^2+(W_j+W_k)W_i-W_jW_k$ 随 $W_j$ 递减，只需令 $W_j=W_k$。

若两种端点配对都有正权，则第三种也有正权。三者按大小排列，最小两种相差至多 $1+\sqrt2$ 倍。这个结论逐总图成立，不能通过对总图求和而自动交换最小值与积分。

## 正定核

对 $S$ 表示的边翻转，记 $x_i(S)=n_0(S)n_i(T)$，采用无归一化 Walsh 变换 $\widehat x(\chi)=\sum_S x(S)\chi(S)$，于是 $X_i=\widehat x_i=v_i^2\ge0$。定义

$$
l_i(S)=n_0(S)W_i(T),\qquad
p_i(S)=n_0(S)\frac{n_j(T)^2+n_k(T)^2-n_i(T)^2}{2}.
$$

$\widehat l_i$ 可取负值，但 $\widehat p_i\ge0$。由 (1)

$$
p_i(S)=\sum_{U\supset S} n_0(S)n_0(U\setminus S) W_i(M\setminus U).
$$

对固定 $U$，$1_{S\subset U}n_0(S)n_0(U\setminus S)$ 是 $U$ 上散度零定向指示函数的自相关，零延拓到全边集。其 Walsh 变换正是 $U$ 上散度零定向和的实平方。再用 $W_i\ge0$ 即证。若某个 $n_i$ 严格最大，高次幂的三角不等式会失败，故不能任意迭代平方。

设 $t(T)=\sum_\ell W_\ell(T)$。由 (1) 有

$$
l_i(S)-\frac{p_i(S)}{t(T)}
=\frac{n_0(S)W_j(T)W_k(T)}{t(T)},
\qquad
\sum_{S,i}\left(l_i(S)-\frac{p_i(S)}{t(T)}\right)^2
\le \frac{\mathbb E_\chi\mathcal D}{16}.
\tag{2}
$$

约定 $t=0$ 时商为零。末式用 $t^2\ge4W_jW_k$ 与 $\mathbb E_\chi\mathcal D=4\sum_S\sum_{j<k}l_j(S)l_k(S)$。但 $p_i/t$ 的正定性会失败。取 $M$ 的四条边为 $ab,ac,ac,cd$，$i$ 对应 $ab|cd$。$S=\varnothing$ 时 $n(T)=(1,2,2)$，$p_i/t=7/5$。取 $S$ 为两条 $ac$ 时 $n(T)=(0,1,1)$，$n_0(S)=2$，$p_i/t=2$。已大于单位元处的值。

## 抽象三角条件不够

仅凭逆变换 $x_i\ge0$、$x_i\le x_j+x_k$ 及 $X_i\ge0$，推不出任何绝对常数 $C$ 下的

$$
\mathbb E_\chi \min_{i<j} X_i X_j \le C\mathbb E_\chi\mathcal D.
$$

在 $G=\mathbb F_2^m\times\mathbb F_2^m$ 上令 $N=4^m$，$b(u,v)=(-1)^{u\cdot v}$，$\widehat b(p,q)=\sqrt N(-1)^{p\cdot q}$，最后一式由先对 $u$ 求和直接得到。取

$$
l_1=\tfrac12\sqrt N\,\delta_0,\qquad l_2=(1+b)/2,\qquad l_3=(1-b)/2,\qquad x_i=l_j+l_k.
$$

这些 $x_i$ 符合所列条件。确实 $X_1=N\delta_0$，$X_2,X_3$ 各为 $(N\delta_0+\sqrt N\mp\widehat b)/2$。Parseval 给出 $\mathbb E_\chi \mathcal D=2\sqrt N$，在零频率一项已有 $\mathbb E_\chi\min_{i<j}X_iX_j\ge N/4$。将 $v_i$ 形式取成 $\sqrt{X_i}$ 后，$\mathbb E_\chi X_1X_2X_3/(X_1+X_2+X_3)$ 同样至少为 $N/12$，任意 $h$ 的 Cauchy 型估计也失败。

甚至可把零点的 $l_2(0),l_3(0)$ 同时改成 $1$，其余不变。这使全部 $x_i^2\le x_j^2+x_k^2$，$X_i$ 仍非负，左端量级不降，右端仍为 $O(\sqrt N)$。因此平方三角自身也不够。这些函数没有被实现成实际定向数，反例只排除假设不足的抽象证明，不排除 XY 的目标不等式。
