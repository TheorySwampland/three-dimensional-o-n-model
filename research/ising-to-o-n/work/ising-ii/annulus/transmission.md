# 外端传递任意弱时的多点比较

## 结论

在[单一外端模型](field.md)中，令每个隐藏点 $x_i$ 接独立的共同记录 $m_i$，边强 $c_i$ 允许为零。取
$$
0\le J_{ij}\le0.235,\qquad \max_i\sum_j J_{ij}\le0.94,\qquad
0\le K_i\le0.47,\qquad 0\le c_i\le0.235 .
$$
$J$ 是所有隐藏点之间的半图耦合，$K$ 是它们通往同一个外端 $z$ 的耦合。定义 $d=1-z\cdot z'$，$w_i=c_iK_i$。以下任一情形均有
$$
\frac{\int A_z A_{z'}\,dm}{\int A_0^2\,dm}
\le\frac{\int B_z B_{z'}\,dm}{\int B_0^2\,dm}
\exp\left(-0.01d\sum_i w_i^2\right).\tag{1}
$$

* $c_i$ 为任意共同常数，$K_i$ 允许逐点变化，包括零。
* $K_i$ 为任意共同常数，$c_i$ 允许逐点变化，包括零。

这去掉了[指数测试](field.md)的 $K_i\ge0.44$ 下限，仍不要求点数或总耦合有界。更一般地，文末给出可直接用于两组非恒定耦合的向量判据。与真正的分离面相比，单一外端和共同记录之间没有相互作用的限制尚未解除。

## 拆点图的交叉协方差

令 $\mathcal A,\mathcal B$ 分别表示 (1) 中的两个积分比。拆点图的上、下侧自旋记为 $x_i^+,x_i^-$，由同一份 $m_i$ 以强度 $c_i$ 分别相连，内部边各为 $J$。在上侧施加场 $K_i u$、下侧施加场 $K_i v$，记对数配分为 $P(u,v)$。取 $u_t=z'+t(z-z')$，并写
$$
X_\pm=\sum_i K_i(z-z')\cdot x_i^\pm .
$$
由整体旋转和两侧对称性，
$$
-\log\mathcal B=
\frac{P(z,z)+P(z',z')-P(z,z')-P(z',z)}2
=\frac12\int_0^1\int_0^1
\operatorname{Cov}_{u_t,u_s}(X_+,X_-)\,dt\,ds.\tag{2}
$$
在任意场下应用[极大相关系数估计](correlation.md)。记 $q=0.53$，$R=qJ$，$T=q\operatorname{diag}(c_i)$，$D=(I-R)^{-1}$。全图的控制矩阵为
$$
\begin{pmatrix} R&0&T\\0&R&T\\T&T&0\end{pmatrix}.
$$
行和小于一。将它从恒等阵减去再取逆，上下两侧之间的块记为 $U$。用两侧的和、差坐标，消去 $m$ 后得到
$$
U=\tfrac12[(I-R-2T^2)^{-1}-(I-R)^{-1}].
$$
因为 $|z-z'|^2=2d$，(2) 给出
$$
-\log\mathcal B\le\frac d2 K^{\mathsf T}U K.\tag{3}
$$

## 合并图的星形下界

在[指数测试式 (5) 与 (6)](field.md)中取 $\lambda_i=0.8 c_i K_i$，令 $a_i=r(2c_i)$，$r(u)=I_1(u)/I_0(u)$，$b_i=a_i\lambda_i$。减弱后的同向场满足
$$
h_i'=\sqrt{4K_i^2-2d b_i(2K_i-b_i)}
\ge 2K_i-2 b_i\ge1.91K_i.
$$
在边强 $2J$、任一满足 $h'\le h\le2K$ 的同向场下，纵向磁化满足
$$
m_i(2J,h)\ge0.86K_i+0.43(JK)_i.\tag{4}
$$
事实上，按 Ginibre 单调性只保留从 $i$ 出发的星形，积分外圈各点。以 $u$ 为中心点向纵轴的投影，所得对数权重为
$$
h_i u +\sum_j\log I_0\left(\sqrt{4J_{ij}^2+h_j^2+4J_{ij}h_j u}\right).
$$
对 $u$ 求导，利用 $r(t)/t\ge1/(2+t^2/4)$ 和 $2J_{ij}+h_j\le1.41$，得导数至少
$$
1.91 K_i+ \frac{2\cdot1.91}{2+1.41^2/4}(JK)_i
\ge1.91 K_i+1.52(JK)_i.
$$
与该线性场下的单点密度相比，似然比递增。因此磁化至少为 $r(1.91K_i+1.52(JK)_i)$。在 $0\le K_i\le0.47,\ 0\le(JK)_i\le0.94\cdot0.47$ 的矩形上，此函数为凹函数。在四个顶点用 $r(t)\ge t/(2+t^2/4)$ 即得 (4)。例如在右上角两侧同时除以 $0.47$，左侧下界超过 $1.276$，右侧为 $1.2642$。

在 $K_i>0$ 时，$2K_i-h_i'\ge d b_i(1-b_i/(2K_i))$。在 $K_i=0$ 时直接取零。代回指数测试，沿场 $h'\to2K$ 积分，得到
$$
\begin{aligned}
-\log\mathcal A
&\ge \frac d2\sum_{i:c_i>0} c_i^2\frac{a_i}{c_i}
\left[1.6(1-0.4c_i^2)K_i\big(0.86K_i+0.43(JK)_i\big)-0.64 K_i^2\right]\\
&\ge \frac d2\sum_i c_i^2\left[0.686 K_i^2+0.654 K_i(JK)_i\right].
\tag{5}
\end{aligned}
$$
最后一步由 $a_i/c_i\ge1/(1+c_i^2/2)$ 和 $c_i\le0.235$。

## 两个向量界

若 $c_i=c$，则 $U$ 是 $J$ 的函数。对 $J$ 的谱值 $x\in[-0.94,0.94]$，有
$$
U(x)=\frac{q^2 c^2}{(1-qx)(1-qx-2q^2 c^2)}.
$$
将分母中的 $c$ 增至 $0.235$，余下的函数关于 $x$ 凸，用区间端点的弦上界。该弦除以 $c^2$ 后的截距小于 $0.659$，斜率小于 $0.565$。由于 $K^{\mathsf T}J K\ge0$，
$$
K^{\mathsf T}U K\le c^2\big(0.659\|K\|^2+0.565 K^{\mathsf T}J K\big).
$$
由 (3)、(5) 即得 (1)。

若 $K_i$ 均为常数 $k$，令 $d_i=\sum_j J_{ij}$。由
$$
U= D T(I-2TDT)^{-1} T D,\qquad
2\|TDT\|\le\frac{2q^2\cdot0.235^2}{1-0.94 q}<0.062,
$$
以及 $(DK)_i\le k(1+q d_i/(1-0.94q))\le k(1+1.057d_i)$，有
$$
K^{\mathsf T}U K\le0.30 k^2\sum_i c_i^2(1+1.057 d_i)^2.
$$
对 $0\le x\le0.94$，由两端点代入及凸性，
$$
0.30(1+1.057 x)^2\le0.686+0.654 x-0.02.
$$
由 (3)、(5) 再得 (1)。

两组强度都不是常数时，(3)、(5) 仍给出一个直接计算的条件。只要
$$
K^{\mathsf T}U K\le\sum_i c_i^2\big(0.686K_i^2+0.654 K_i(JK)_i\big),
$$
即得不带严格余项的比较。若 $c$ 与 $K$ 的支撑分开而中间有通路，右侧为零而左侧可能为正。此时尚需将合并图的磁化传递到并未直接接触 $z$ 的点。
