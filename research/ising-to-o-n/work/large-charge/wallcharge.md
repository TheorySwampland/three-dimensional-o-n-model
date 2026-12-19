# 任意相邻荷从整层传到侧边

取三维最近邻临界 XY，$B_r=[-4r,4r]^2\cap\mathbb Z^2$，自由侧壁，零场。采用[一荷侧边和](wallsum.md)的转移核及单位首向量规范。对任意整数 $q\ge1$ 写
$$
 a_x=a_q(x)=\langle\psi_q,e^{\mathrm i\omega_x}\psi_{q-1}\rangle,
 \qquad P_2=\sum_{x\in B_r}a_x^2,\qquad W=\sum_{w\in\partial B_r} a_w .
$$
$\partial B_r$ 是最外一圈，$F$ 为任一完整侧边，$S_q=\sum_{w\in F}a_w^2$。有
$$
 \boxed{\qquad
 P_2\le C r^3 W^2,\qquad S_q\ge c r^{-4}P_2\ge c r^{-4}.
 \qquad}                                                              \tag{1}
$$
结合[相邻荷交换 (1)](exchange.md)，$L=\log(2r)$，得到
$$
 \boxed{\begin{aligned}
 E_q(r)+E_{q-1}(r)-E_{2q-1}(3r)&\ge c r^{-16/3} L^{-5/4},\\
 2E_q(r)-E_{2q}(3r)+\tfrac12\gamma_q(r)&\ge c r^{-16/3} L^{-5/4}.
 \end{aligned}}                                                       \tag{2}
$$
常数独立于 $q,r$，$\gamma_q=E_{q+1}+E_{q-1}-2E_q$ 取同一截面。这里改进了原有的 $r^{-5}$ 侧边估计和 $r^{-19/3}L^{-5/4}$ 交换增益。一荷另有[更强结论](wallsum.md)。证明只需要两份有向流，允许同时存在任意多重的整荷。

## 有限图的带荷比较

取有限连通铁磁 XY 图，正耦合、自由边界。写 $C(D)$ 为电荷 $D$ 的归一化积分，$G(x,y)=C(x-y)$，点名也表示单位电荷。取任意中性整数向量 $P$ 和一个点 $v$，置
$$
 B=P-v,\qquad A_x=C(B+x),\qquad K_{yw}=C(P+y-w)/C(P).
$$
正耦合与连通性使每个中性积分为正。使用[双定向正泛函 (1)](../switch/identity.md)的实内积 $\langle X,Y\rangle=[XY]$，其向量 $N_D$ 为给定边重数时具有散度 $D$ 的定向数。固定 $w$，有
$$
 \begin{aligned}
 \|N_{B+w}\|^2 &= A_w,\\
 \langle N_{B+w},N_{B+2x-w}\rangle&= A_x G(x,w),\\
 \langle N_{B+2x-w},N_{B+2y-w}\rangle
 &= C(B+x+y-w)G(x,y).
 \end{aligned}                                                         \tag{3}
$$
只用精确内积，无须把两个定向数的比解释为概率。

接着利用四外腿的三角式，
$$
 C(B+x+y-w)\le A_x K_{yw}+ A_y K_{xw}.                                \tag{4}
$$
确实，将两边同乘 $C(P)$，三项都是两个电荷积分之积，其和荷都为 $2P+x+y-v-w$。各自的差荷分别为
$x+y-v-w,x+w-y-v,y+w-x-v$。在双定向式中，第一个因子为共同的非负定向数，第二个因子满足[逐重数三角不等式 (2)](../switch/identity.md)，重复的点也分别加标号。因此有 (4)，且另两个方向的三角式同样成立。

例如在对称长柱中取 $P=(j-1)(u-v)$，$u,v$ 是相反时间的两个远端，令
$K^j_{xy}=\langle\psi_j,e^{\mathrm i(\omega_x-\omega_y)}\psi_j\rangle$ 为同层读数。在同一三角式中把四腿换成 $u,x,v,y$，将
$$
 C(P+u-v+x-y)C(P),\quad
 C(P+u-v)C(P+x-y),\quad
 C(P+u-y)C(P+x-v)
$$
同除以 $C(P+u-v)C(P)$ 并取首投影，可得
$$
 |K^j_{xy}-K^{j-1}_{xy}|\le a_j(x)a_j(y),\qquad
 K^j_{xy}\le G_{\rm cyl}(x,y)+\sum_{l=1}^j a_l(x)a_l(y) .
$$
下文不需要假设 $K^j$ 对 $j$ 单调。

## 混合二阶矩

在有限图取点集 $T,T'$、非负权 $f_x$，记
$$
 V_x=\sum_{w\in T'}G(x,w),\quad W_A=\sum_{w\in T'}A_w .
$$
对每个 $w\in T'$ 都取 (3) 所在内积空间的一份，直和中对向量族
$N_{B+w}$ 和 $\sum_{x\in T} f_x N_{B+2x-w}$ 作 Cauchy–Schwarz。由 (3)、(4)，
$$
 \left(\sum_{x\in T}f_x A_x V_x\right)^2
 \le 2W_A \sum_{x,y\in T} f_x f_y A_x G(x,y)\sum_{w\in T'}K_{yw}.       \tag{5}
$$
若在所用 $y,w$ 上 $K_{yw}=K_{wy}$，则
$$
 K_{yw}=K_{wy}\le A_w/A_y.
$$
这是[任意背景的一访式](../switch/background.md)的有向三角不等式，取从 $w$ 经 $y$ 到 $v$。因而
$$
 \boxed{\qquad
 \left(\sum_{x\in T}f_x A_x V_x\right)^2
 \le 2 W_A^2\sum_{x,y\in T} f_x A_x G(x,y) f_y/A_y .
 \qquad}                                                              \tag{6}
$$

## 取首投影

在时间关于零层对称的有限自由柱取 $u=(-N,o),v=(N,o)$，$P=(q-1)(u-v)$，$T=\{0\}\times B_r$，$T'=\{0\}\times\partial B_r$。时间反射后作整体反号，$P$ 不变，故同层 $K$ 恰好对称。先定 $r,q,N$ 作时间自由穷竭，再令 $N\to\infty$。在 (6) 中可将 $A$ 统一除以
$\sqrt{C(P)C(P+u-v)}$，此时 $A_x$ 趋向 $a_q(x)$。这是因为分子的左右两段分别投影到 $q-1,q$ 首向量，分母正是两段的范数积。有限个正读数同时收敛。

取 $f_x=a_x$，由[临界出盒与时间压缩 (2)](wallsum.md)得 $\min_x V_x\ge c/r$。同层的 $G$ 是真空点积，增边至全格、用[临界红外界](../infrared/scale.md)得 $\max_x\sum_y G(x,y)\le C r$。所以 (6) 给出
$$
 (c P_2/r)^2\le C W^2 r P_2 .
$$
结合[相邻荷差线](../lee/line.md)的 $P_2\ge1$ 及 $S_q\ge W^2/[16(8r+1)]$ 即得 (1)。最后[一荷能隙](scale.md)给 $m_r\ge c r^{-5/3}L^{-1/2}$，故交换公式的下界至少为
$c L^{-1} S_q\sqrt{m_r/r}\ge c' r^{-16/3}L^{-5/4}$，推出 (2)。

(6) 是有限图不等式。临界性用于原柱的出盒和红外估计，及引用的一荷能隙下界。两种交换比较仍牵涉更大截面的能量，未给同一截面上的超线性大荷谱。
