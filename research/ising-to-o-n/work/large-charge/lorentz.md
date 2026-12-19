# 两个落点的谱矩阵与单荷插入

在有限连通横截面 $B$ 的无限长柱上取[落点估计](landing.md)的传递核、非负 Fourier 系数的单位首向量与记号。设 $q\ge1$。写
$$
 A_x=\langle\psi_q,z_x\psi_{q-1}\rangle,\qquad
 B_x=\langle\psi_{q+1},z_x\psi_q\rangle,\qquad
 O_{xy}=\langle\psi_{q+1},z_xz_y\psi_{q-1}\rangle .
$$
为免与截面混淆，列向量用 $A,B_\bullet$ 表示。对称矩阵有如下半正定上界
$$
 \boxed{\quad H=A B_\bullet^{\mathsf T}+B_\bullet A^{\mathsf T}-O\succeq0 .\quad}     \tag{1}
$$
逐项有
$$
 \begin{aligned}
 (\sqrt{A_x B_y}-\sqrt{A_y B_x})^2
 &\le O_{xy}\le(\sqrt{A_x B_y}+\sqrt{A_y B_x})^2,\\
 \sqrt{O_{xy}A_z}
 &\le \sqrt{O_{xz}A_y}+\sqrt{O_{yz}A_x}.
 \end{aligned}                                                                    \tag{2}
$$
最后一式也可将 $A$ 换成 $B_\bullet$。特别地，若 $O_{xy}\ge b$，则任意给定点 $z$ 满足
$$
 \max(O_{xz},O_{yz})\ge b\max(A_z,B_z)/4.                                         \tag{3}
$$
它把一个落点改到预定位置，代价只涉及一次单荷插入。此处尚不能同时指定两个落点。

## 保留两端的有限图矩阵

在任意有限零场 XY 图，记 $C(l)$ 为插入整数荷 $l$ 的归一化积分，总荷非零时为零。把点名也写作单位荷。任意 $\sum_i l_i=2$ 时，
$$
 \mathcal M_{xy}=C(l-x-y)
$$
在全顶点集上至多有一个严格正特征值，两个指标可相同。以下给出多项式证明。

以 $s_i$ 为复变量。把每条边 $ij$ 的因子 $\exp[(J_{ij}/2)(s_i/s_j+s_j/s_i)]$ 近似为
$$
 \left(1+\frac{J_{ij}s_i}{2N s_j}\right)^N
 \left(1+\frac{J_{ij}s_j}{2N s_i}\right)^N.
$$
在各 $s_i$ 模长为一时一致收敛。全边乘起记为 $F_N$，其 Laurent 系数除以常数项收敛到对应的 $C$，并在所有变量同时取倒数下不变。令 $d_i$ 足够大使 $P_N=s^d F_N$ 为普通多项式。它是实稳定齐次多项式，因为乘掉分母后只余非负线性因子和单项式。令 $n_i=d_i-l_i\ge0$，可取所有 $n_i$ 随 $N$ 趋于无穷。求混合导数
$$
 \frac{\prod_i \partial_{s_i}^{n_i} P_N}{[s^0]F_N\prod_i n_i!}
$$
得到二次齐次多项式，仍实稳定或恒零。这里的偏导保稳定性可直接由固定其余变量于上半平面后的 Gauss–Lucas 定理及 Hurwitz 闭性得到，最高次系数由把相应变量送往正虚无穷取极限，故若不恒零就不在其余变量的上半平面内消失。

再将 $s_i$ 换成 $s_i/(n_i+1)$。当 $x\ne y$，所得 $s_xs_y$ 的系数为 $[s^{-l+x+y}]F_N/[s^0]F_N$，而 $s_x^2$ 的系数为 $[s^{-l+2x}]F_N/[s^0]F_N$ 乘 $(n_x+2)/(2n_x+2)$。故极限为 $\frac12s^{\mathsf T}\mathcal M s$。对任意实向量 $v$ 及严格正向量 $w$，以 $s=v+tw$ 限制原二次式，所得实系数一元多项式只有实根。取判别式极限可见只要 $w^{\mathsf T}\mathcal M w>0$，$\mathcal M$ 在 $w$ 的 $\mathcal M$-正交补上非正。零矩阵情形显然。

## 首投影极限

取长度 $2t$ 的柱，横向边的端层作用各计一半。设 $u,v$ 为左右端同一横向位置 $o$ 的点，取 $l=(q+1)u-(q-1)v$。矩阵指标仅保留 $u,v$ 及中层点。记 $e_j=z_o^j$、$L_j=\|K^t e_j\|$。先将矩阵乘回零荷配分函数。则端部子矩阵为
$$
 \begin{pmatrix} L_{q-1}^2 & L_q^2 \\ L_q^2 & L_{q+1}^2 \end{pmatrix}.
$$
对中层点 $x$，两端与之的矩阵元依次是
$\langle K^t e_q,z_x K^t e_{q-1}\rangle$、$\langle K^t e_{q+1},z_x K^t e_q\rangle$。中层子矩阵为 $\langle K^t e_{q+1},z_xz_y K^t e_{q-1}\rangle$。

对每个指标的行列同乘相同正数。记 $D=(L_{q-1}L_{q+1})^{1/2}$，中层乘 $1/D$，端部依次乘 $D/(L_q L_{q-1})$ 与 $D/(L_q L_{q+1})$。则端部非对角项为一，对角项同为 $L_{q-1}L_{q+1}/L_q^2$，其极限为零，由[有限截面的严格电荷凸性](../embedding/charge.md)及各荷首投影非零。先固定 $q,B$ 再令 $t\to\infty$，得到至多一个正特征值的矩阵
$$
 \begin{pmatrix}
 0&1&A^{\mathsf T}\\
 1&0&B_\bullet^{\mathsf T}\\
 A&B_\bullet&O
 \end{pmatrix}.
$$
取左上两阶块的 Schur 补便得 (1)。由 $0\le H_{xx}\le 2A_x B_x$，对 $H$ 的矩阵元用 Cauchy–Schwarz 即得 (2) 首行。

## 改换一个落点

把 $H$ 写成向量 $h_x$ 的 Gram 矩阵。因正耦合连通，各 $A_x,B_x$ 严格正。于是
$$
 \frac{O_{xy}}{A_xA_y}=
 \frac12\left\|\frac{h_x}{A_x}-\frac{h_y}{A_y}\right\|^2
 +\frac{O_{xx}}{2A_x^2}+\frac{O_{yy}}{2A_y^2}.
$$
右侧开平方满足三角不等式。具体地，第一项开平方是两向量间的距离，后两项开平方分别为只依赖各端的非负数。经过 $z$ 时两端的数分别放在不同的正交分量上，中间点的两个项可丢弃，得所需三角式。乘回 $\sqrt{A_xA_y A_z}$ 得 (2) 第二行，交换两列单荷数据的作用亦同。由于各插入绝对值至多一，(3) 随即成立。

这些估计不需临界温度。由[两个落点的平方和](landing.md)，存在 $O_{xy}\ge1/|B|$，结合 (3) 说明一个较大的单荷插入足以指定一个落点。即使所有内区点的 $O_{zz}$ 很小，表示式仍允许两组不同点的向量分开。目前尚未由 (1) 得到第二个落点也在内区的概率下界。
