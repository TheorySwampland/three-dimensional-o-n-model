# 任意体积相位在整个复平面上只须二次补偿

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，只假设[标准柱曲率](../../os/vector/twist.md)一致有界。以 $R\ge1$ 为格半径，取任意有限定向实键表 $a$，支撑两端在 $Q_R$，
$$
                        \|a\|_\infty\le 1/R .
$$
不要求差分或旋度小。记 $X=a\cdot I$，$I$ 为无源净整数流。令 $V(a)=E X^2$，$V(a,b)$ 是相应双线性型，以双线性延拓到复参数。设
$$
  W(a)=\exp\sum_e J_e [\cos(D_e\theta+a_e)-\cos D_e\theta],
       \qquad Z(a)=E W(a)=E e^{\mathrm i X}.
$$
横向边可拆为两条平行半权，各自独立赋角，以下一切结论仍成立。

## 一致估计

任意 $T<\infty$，有
$$
  \boxed{\quad
      \sup_{|z|\le T}
       \left|e^{z^2 V(a)/2}\,Z(za)\right|\le C_T ,
       \qquad z\in\mathbb C .
       \quad}                                                       \tag{1}
$$
在实轴与虚轴上，被取模的量均为实数且至少一。允许把 $za$ 换成任意同支撑复表 $b$，$\|b\|_\infty\le T/R$，补偿指数为 $V(b)/2$。$V(a)$ 本身一般允许到 $O(R)$。这些界尤其适用于跨一张或多张层时有跳跃的表。

先在 $Q_{16R}$ 的自由图及全钉外壁零角的图各取本图的 $Z,V$，记下标 $-,+$。以下证明 (1) 时只须对这两种图作归纳上界。全格、任意含该盒且盒内部未改的外延铁磁图及远处共同非负纵场，由单调性得到同一结果。外部只须距测试任意固定正比例，文末给出缩短的方法。

## 两种局部图的方差差与四阶

对这两种图，有
$$
       0\le V_+(a)-V_-(a)\le C,\qquad
                     |\kappa_{4,\pm}(X)|\le C .                     \tag{2}
$$
所有有限阶 $\kappa_{k,\pm}$，$k\ge4$，其实各自有界。用[体积相位的树估计 (6)](ordered.md#树上每一个非单标签组都带严格增益)，取 $s=4R$。该处只有每个系数的模界和支持用于估计，故全格的 $[z^k]\log Z(za)$ 在 $k\ge4$ 时有界，且
$$
           m_s\big([z^k]( W(za)/Z(za))\big)\le C_k .
$$
这给 $Z_-(za)/Z(za)$ 每阶有界，因为 $m_s$ 正是在 $Q_{4s}$ 的自由图积分。对全钉壁，给定 $\partial Q_s$ 后内核相同，该壳的全钉边缘至多为自由边缘的常数倍。具体按[全对齐上盖 (2)](../channel/actual.md#先将真实外表换成一张对齐外表)，在 $Q_{16R}$ 自由图比较给定外壁全零角前后，内壁密度比最大值在内壁全零角，二者相对角曲率由固定比例分片和标准柱曲率上盖。故 $Z_+(za)/Z(za)$ 也有同一逐阶上界。两商常数项一，取形式对数仍逐阶有界。读二阶及四阶，结合[相位曲率的单调性](../../lee/phase/rayleigh.md#任意偏移的比较)即 (2)。

## 先减二次项再分色

对同一图 $G$，把 $V_G$ 也用于任意实表 $b$。定义
$$
 \begin{aligned}
       H_G(b)&=\log Z_G(b)+V_G(b)/2 ,\\
       L_G(b)&=\log Z_G(\mathrm i b)-V_G(b)/2 .
 \end{aligned}
$$
两式在整个实向量空间上均为非负的偶凸函数，且对 $F=H_G,L_G$ 都有
$$
                       F(2b)\ge4 F(b).                              \tag{3}
$$
确实凸性是[整数流的 Hessian 比较 (3)](../../continuity/cumulant.md#四阶张量)，二倍式是同文共同无向图中对 $U_b$ 或 $U_{\mathrm i b}$ 用二次矩不小于均值平方。两方向分别给 $Z_G(2b)\ge Z_G(b)^4$ 与 $Z_G(2\mathrm i b)\ge Z_G(\mathrm i b)^4$，二次项精确相消。另由[共同向量 (2)](../channel/affinity.md#共同向量)，任意实表 $b,c$ 满足
$$
    |Z_G(b+\mathrm i c)|\le Z_G(b) Z_G(\mathrm i c).
                                                                    \tag{4}
$$
故补偿后的模仍至多为 $e^{H_G(b)+L_G(c)}$。

固定 $T\ge1$ 及任意有限上限 $N$，令
$$
 M=1+\sup\{H_G(b),L_G(b):1\le r\le N,\ G=\pm\text{ 于 }Q_{16r},
                     \ \operatorname{supp} b\subset Q_r,
                                      \|b\|_\infty\le T/r\} .
$$
平移盒亦允许。$M$ 有限，直接用
$V_G(b)\le\sum_e J_e b_e^2$、$Z_G(b)\le1$ 及
$\log Z_G(\mathrm i b)\le\sum_e J_e(\cosh b_e-1)$
可得单尺度 $C_T r$ 上界。

按 (3) 和凸性，$|x|\le1$ 时，$F(x b)\le4M x^2$。由 (4)，整函数
$$
               D_b(z)=e^{z^2 V_G(b)/2} Z_G(z b)
$$
在 $|z|\le1/\sqrt M$ 上模至多 $e^4$。它是偶函数，二次项为零，四次项由 (2) 至多 $C_T$。因此在 $|z|\le1/(2\sqrt M)$，按 Cauchy 求余项，有
$$
   |D_b(z)-1|\le C_T |z|^4+C M^3 |z|^6 .
$$
特别在 $|x|\le1/(2\sqrt M)$ 时，
$$
          H_G(xb)+L_G(xb)\le C_T x^4+C' M^3 x^6 .                  \tag{5}
$$

现取 $K=\lceil C_0 M^{3/4}\rceil$。对 $R\le N$ 的任何一份测试 $b$，若 $R<100K$，直接用上面的裸界得 $F(b)\le C_T K$。否则取 $r=\lfloor R/K\rfloor$，依格边起点分成边长 $\lfloor r/2\rfloor$ 的小格立方，每份的端点在以该小格中心为心的 $Q_r$ 内，记分表 $b_i$。共有至多 $C K^3$ 份。取固定 $q$ 种颜色，例如每轴用下标模 $128$。同色各自的 $Q_{16r}$ 两两不邻接，均在母盒的未改区域内。每色置
$$
                    b^{(c)}=\sum_{i\text{ 属于 }c} q b_i .
$$
由补偿余量的凸性
$$
                         F(b)\le q^{-1}\sum_c F(b^{(c)}).
                                                                    \tag{6}
$$
此处没有在原配分上直接作 Hölder，那将放大尚未减掉的方差。

固定一色，记 $d_i=q b_i$，$d=\sum_i d_i$。删去各盒的穿界键得实角配分的上界，钉住各盒外壁得纯虚角配分的上界。由[实角单调性](../../lee/phase/rayleigh.md#任意偏移的比较)及[纯虚角单调性](../../lee/potential.md#纯虚偏移的单调性)，
$$
 \begin{aligned}
   \log Z_G(d)&\le\sum_i\log Z_{-,i}(d_i),\\
   \log Z_G(\mathrm i d)&\le\sum_i\log Z_{+,i}(\mathrm i d_i),\\
   \sum_i V_{-,i}(d_i)&\le V_G(d)\le\sum_i V_{+,i}(d_i).
 \end{aligned}
$$
因为切开后或全钉后，所有未受相位的外部因子都在配分比中抵消。这里 $G$ 可以是两种母图之一。令 $x=q/K$，$d_i=x\widetilde b_i$，则 $\|\widetilde b_i\|_\infty\le T/r$。因此按 (2)
$$
 F_G(d)\le
    \sum_i\max\{H_{-,i}(d_i),L_{+,i}(d_i)\}+C_T K^3 x^2 .
$$
取 $C_0\ge2q$，则 $x\le1/(2\sqrt M)$，用 (5) 得
$$
       F_G(d)\le C_T K^3(x^2+x^4+M^3 x^6)
                       \le C_T'(K+M^3/K^3).
$$
回到 (6) 取上确界，
$$
                   M\le 1+C_T'' M^{3/4}.
$$
这给出不依赖 $N$ 的上界。全程只需要一次固定四阶估计，未对高阶累积量的常数作假设。

## 任意余量

若仅要求 $Q_R$ 到边界或改动处有 $\eta R$ 的空隙，取 $K$ 为仅依赖 $\eta$ 的充分大常数，再进行一次 (6)。每个 $Q_{16r}$ 落在未改动区域内，已经证明的两个子盒上界可取任意固定的参数常数。有限小 $R$ 用裸界。由 (4) 可同时取任意复表。自由耗尽极限可直接用原自旋的局部连续读数。至此得到 (1)。
