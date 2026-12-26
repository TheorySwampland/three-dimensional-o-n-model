# 根的两种垂直响应与条件角夹逼

**研究推导，待复核。** 任意有限零场球面铁磁图，$N\ge2$，另加非负场 $h_jX_j$。写 $G(i,j)=\langle s_i\cdot s_j\rangle_0$，$K(i,j)=\langle Y_iY_j\rangle_h$，$Y\perp X$，$m_i=\langle X_i\rangle_h$。固定一根 $i$。这里把[夹角零点](../interface/spare.md#一条坐标线)和[两端对称的响应](../doubling/phase.md#有正系数的响应分解)用于任意两组场，不要求交换两组的对称性。

## 根的条件期望

用 $n$ 表示场方向，给定 $s_i=U$，记 $x=n\cdot U$。对 $j\ne i$ 写
$$
           \langle s_j\mid s_i=U\rangle_h=a_j(x)n+b_j(x)U,\qquad
     P(x)=e^{h_i x} Z_{\setminus i}(h n+J_i U),
$$
其中 $J_i=(J_{i\ell})_{\ell\ne i}$，删根后场表 $h$ 只读其余点。$P$ 是根自旋相对于均匀先验的未归一密度。以下写 $\mathbb E$ 指此密度归一后的 $x$ 平均。两端点的系数按连续延拓，另约定 $b_i=1$。则
$$
 \boxed{\quad
       0\le N K(i,j)\le\mathbb E b_j(x)
                   \le \frac{K(i,j)}{K(i,i)}
                   \le b_j(0).
       \quad}                                                       \tag{1}
$$
而且 $K(i,j)/K(i,i)$ 在增加**根本身的场**时不增，其余任意场保持不动。正交时有比较
$$
 \boxed{\begin{aligned}
        \sum_j h_j b_j(0)&\le\sum_j h_j G(i,j),\\
          m_i &\le K(i,i)\sum_jh_j G(i,j)
                =\frac{1-\langle X_i^2-Y_i^2\rangle_h}{N}
                                    \sum_jh_j G(i,j).
          \end{aligned}}                                            \tag{2}
$$
对 $N=2,3,4$ 还有逐项 $b_j(0)\le G(i,j)$。对较多分量，(2) 使用的权是实际给定场，不能改作任意另一张表。

## 两组的分式

把根和 $n$ 放在同一复平面，$U=\zeta=e^{\mathrm i\theta}$，$n=1$，$x=(\zeta+\zeta^{-1})/2$。对删根配分用[两荷源稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，源为
$$
            p_\ell=(h_\ell+J_{i\ell}/\zeta)/2,\qquad
            q_\ell=(h_\ell+J_{i\ell}\zeta)/2 .
$$
在任一非零多项式逼近上，配分是 $x$ 的实多项式，根均 $\le-1$，见[夹角因式分解](../interface/spare.md#一条坐标线)。取 $p_j$ 的对数导数 $f_j(\zeta)$。它在上半平面虚部非负，正实轴上值非负。确实 $p$ 在下半平面而 $q$ 在上半平面时，分别转到右半平面，因两荷平衡配分不变，故对 $p_j$ 而言所有零点在闭上半平面。对数导数为根的倒距离之和。零虚部的特化用正微扰取极限。于是
$$
 f_j(\zeta)=A+B\zeta+\sum_s d_s\frac{\zeta}{\zeta+s},
             \qquad A,B,d_s\ge0,\quad s>0 .
$$
这是实有理 Pick 函数的分解，实极点都是简单极点且留数非正，正轴非负排除原点极点。故按 $f_j=a_j+b_j\zeta$ 在单位圆上拆分，
$$
       a_j(x)=A+\sum_s\frac{d_s}{1+s^2+2sx},\qquad
       b_j(x)=B+\sum_s\frac{d_s s}{1+s^2+2sx} .                      \tag{3}
$$
每个分母都是原配分的因子。充分高阶逼近的配分在 $[-1,1]$ 上严格正，所以无 $s=1$ 的贡献。原配分和一个源导数均在穿孔平面的紧集上一致收敛。用
$b_j=(f_j(\zeta)-f_j(\zeta^{-1}))/(\zeta-\zeta^{-1})$
并在 $\pm1$ 约去可去零点，知拆分也在实角上收敛。下面可对近似式逐个使用 (3) 后再取极限。

把 $b_j$ 在 $x=\pm u$ 上按 $P$ 权平均成 $\bar b_j(u)$，$0\le u\le1$。则 $\bar b_j$ 非负，随 $u$ 不增。确实对每一非常数项，扣去常数倍后就是 $1/(1+v x)$，$0<v<1$。写 $P=(1+v x)Q$，则此项的平均为
$$
          \left(1+v u
                  \frac{Q(u)-Q(-u)}{Q(u)+Q(-u)}\right)^{-1}.
$$
$Q$ 是正数乘 $e^{h_i x}$ 及若干 $1+v' x$ 的乘积，$0<v'<1$，所以括号随 $u$ 不减，随 $h_i$ 亦不减。

给定 $x$，$Y_i^2$ 的均值为 $(1-x^2)/(N-1)$。于是
$$
       K(i,j)=\frac{\mathbb E(1-x^2)b_j(x)}{N-1}.
$$
按 $|x|$ 作同向单调比较，得到 (1) 后两个不等式。增加根场时，$|x|$ 在额外乘 $1-x^2$ 的测度中也随机增加，因为 $P(u)+P(-u)$ 对根场的对数导数是 $u[P(u)-P(-u)]/[P(u)+P(-u)]$，随 $u$ 不减。结合 $\bar b_j$ 随根场不增即得归一比的不增性。另一方面 $P b_j$ 的偶部有非负系数，由 (3) 约掉一个线性因子即见。按这份密度重权，$x^2$ 均值至少为均匀先验的 $1/N$。这给出 (1) 中 $N K(i,j)$ 的上界。

## 正交场的比较

任意有限图，取 $A,D\ge0$，场 $A U+D n$，$U\perp n$。以下向量乘积表示按顶点求和，写 $Y$ 为 $U$ 方向、$X$ 为 $n$ 方向。则
$$
 \boxed{\quad
       D\cdot\langle Y\rangle_{A U+D n}
       = A\cdot\langle X\rangle_{A U+D n}
       \le\min\{D\cdot\langle Y\rangle_{A U},
                    A\cdot\langle X\rangle_{D n}\}.
        \quad}                                                       \tag{4}
$$
等式由同时旋转 $U,n$ 平面的 Ward 式。为证第一个上界，改取 $Y+\mathrm i X$ 为复坐标，
$$
             p=(A+tD)/2,\qquad q=(A-tD)/2,\qquad
             F(t)=A\cdot\partial_p\log Z(p,q).
$$
在两荷源逼近中，对 $\operatorname{Im}t>0$ 仍由平衡性有 $\operatorname{Im}F(t)\le0$，这次 $p$ 在上半平面、$q$ 在下半平面。因而
$$
                       -\operatorname{Im}F(\mathrm i)\le -F'(0).
$$
事实上每个实简单极点 $c/(t-s)$ 的两边为 $c/(1+s^2)$ 和 $c/s^2$，其中 $c\ge0$，线性项取等，零点处正则。传到原配分，左边是 $A\cdot\langle X\rangle_{A U+D n}$，因为 $\mathrm i$ 处的真实场为 $A U-D n$。右边是 $A^{\mathsf T} K_X(A U) D$，其中 $K_X$ 是 $X$ 横向二点。由 Ward 式 $K_X(A U) A=\langle Y\rangle_{A U}$ 即证。交换两组得第二个上界。此处亦可沿用[有理函数的实极点估计](../../../ising-to-o-n/work/continuity/torque.md#分别取角的力矩)，无须预设两场之间的混合偏导有符号。

在删根图上取 $A=J_i,D=h$，$D\cdot\langle Y\rangle_{A U+D n}$ 正是 $\sum_{j\ne i} h_j b_j(0)$，$D\cdot\langle Y\rangle_{A U}=\sum_{j\ne i}h_jG(i,j)$。加回 $h_i$ 后，用 (1) 和 $K h=m$ 得 (2)。

$N\le4$ 时把 $U,n$ 分别放入两块维数均不超过二的正交分块。删根图的第一块均值随其长度表不减，而第二块加场的配分比随第一块长度表不增。用[两块半径的格条件](../resample/spray.md#半径的最大外界和最小外界)即得逐项的比较。

## 对接触余项的限制

回到[垂直圆周的记号](thermal.md#一个固定平面的余项)，$N\ge3$。给定 $s_i$ 后，对两根横轴分别用根的条件期望，得到
$$
       \langle B_i(r)\rangle_h=\tfrac12\sum_j J_{ij}\mathbb E b_j(x).
$$
确实 $2B_i$ 是 $\sum_j J_{ij}(\Pi_D s_i\cdot\Pi_D s_j)/r_i$ 的条件角均值，分母的倒平方根可积。零场 $b_j=G(i,j)$。因此
$$
   \tfrac12\sum_j J_{ij}\left(G(i,j)-\frac{K(i,j)}{K(i,i)}\right)
     \le \langle B_i\rangle_0-\langle B_i\rangle_h
     \le\tfrac12\sum_j J_{ij}\big(G(i,j)-N K(i,j)\big).                \tag{5}
$$
这只夹逼减项，未和[所需的不同开路数](thermal.md#两个温度条件)比较。对 $N=3,4$ 两端均非负。对一般 $N$，按实际 $h_j$ 加权的 (2) 未必能替代这里的 $J_{ij}$。
