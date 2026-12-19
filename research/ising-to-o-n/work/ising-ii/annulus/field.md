# 单一外端下的指数测试

## 定理

在[平面接缝](../seam.md)的半图中，令全部隐藏平面点 $x_i$ 构成任意有限铁磁图，设
$$
\Psi_z(m,x)=
\exp\left(\sum_{i<j}J_{ij} x_i\cdot x_j+
\sum_i K_i x_i\cdot z+\sum_{i\in S} c_i x_i\cdot m_i\right).
$$
所有自旋为单位圆向量。外端 $z$ 只有一个。集合 $S$ 中各点另接一个不同的共同记录 $m_i$，这些记录没有其他边。允许 $S$ 外的隐藏点不直接接到外端。假设
$$
\max_i\sum_j J_{ij}\le0.94,\qquad
0\le K_i\le0.47,\qquad
0.44\le K_i\le0.47,\quad 0\le c_i\le0.235\quad(i\in S).
\tag{1}
$$
$J$ 为对称矩阵，无自环。记 $c_i=0$ 于 $S$ 外。用 $M_i$ 表示在内部边强为 $J$、各点外场均沿同一个方向且强度为 $K_i+c_i$ 时 $x_i$ 的纵向均值。对任意单位向量 $z,z'$，有
$$
\frac{\int A_z A_{z'}\,dm}{\int A_0^2\,dm}
\le
\frac{\int B_z B_{z'}\,dm}{\int B_0^2\,dm}\,
\exp\left(-0.003(1-z\cdot z')\sum_{i\in S} c_i^2 M_i^2\right).
\tag{2}
$$

此处 $A_z^2=\int\Psi_z^2\,dx$，$B_z=\int\Psi_z\,dx$，$0$ 指固定零角。由于整体旋转，(2) 的两个分母也分别等于 $\int A_z^2$ 和 $\int B_z^2$。条件 (1) 允许任意大小的方格区域、隐藏点之间每边 $0.23$、共同记录边 $0.23$ 和外端边 $0.46$。与[方差方法](temperature.md)相比，这里靠单一外端和记录无互边的结构处理较强的内部耦合。目前不能直接用于多个不同角的外端、记录之间还有相互作用的三维格点。

## 两个单点估计

写 $r(u)=I_1(u)/I_0(u)$。沿用[圆自旋协方差](temperature.md)中的公式，$r$ 在 $[0,1.88]$ 上递增且凹，$r'(u)\ge0.18$。以下数值可由 Bessel 级数核对。具体地，$I_l(u)$ 取 $\sum_{n=0}^{10}(u/2)^{2n+l}/(n!(n+l)!)$，尾项至多首个略去项的 $1/(1-1/144)$ 倍，再代入 $r'=1-r/u-r^2$ 可得
$$
r(1.645)<0.631,\qquad
0.542<r(1.3)<0.543,\qquad
0.288<r'(1.3)<0.289,\qquad r'(1.88)>0.181 .
$$

首先，
$$
M_i\le0.55\qquad(i\in S).\tag{3}
$$
给定其余点，单点场模长至多 $0.705+0.94=1.645$，故所有点的均值至多 $0.631$。对 $i\in S$，令 $u$ 为条件场的纵向分量，则 $u\ge0.44-0.94=-0.5$。若 $u\ge0$，条件纵向均值至多 $r(u)$，因为 $r(v)/v$ 递减。若 $u<0$，条件纵向均值非正。因此两种情形均可用 $r$ 在 $1.3$ 的切线上界，该切线在 $-0.5$ 处仍为正。由于 $\mathbb E u\le0.705+0.94\cdot0.631$，代入切线得 (3)。

其次用 $m_i(J,h)$ 记同向非负场 $h$ 及边强 $J$ 下的纵向均值。若 $h\ge K+c$ 且各 $h_i\le0.94$，则
$$
m_i(2J,h)\ge m_i(J,h)\ge
M_i+0.18(h_i-K_i-c_i).\tag{4}
$$
第一步和仅增大第 $i$ 个场以外的部分均用 Ginibre 单调性。对边强仍为 $J$ 的模型增大第 $i$ 个场，导数是纵向方差。给定其余点后，条件场模长至多 $1.88$，协方差矩阵的最小特征值至少 $r'(1.88)$。全方差公式给出 (4)。

## 合并图的上界

记 $d=1-z\cdot z'$，$\mathcal A$ 为 (2) 左侧。以 $A_z^2$ 归一化后的 $m$ 分布记为 $P_z$。在此联合图中先积分 $m$，则 $x$ 服从边强 $2J$、场 $2K_i z$ 的模型。给定 $x$，各 $m_i$ 独立且场为 $2c_i x_i$。令 $v_i=\lambda_i(z-z')$，$\lambda_i\ge0$ 待选。用 Cauchy–Schwarz，
$$
\mathcal A\le
\left[
\mathbb E_{P_z} e^{-\sum_i v_i\cdot m_i}
\mathbb E_{P_{z'}} e^{\sum_i v_i\cdot m_i}
\right]^{1/2}.\tag{5}
$$
右侧两项因反射对称而相等。略去 $c_i=0$ 的点，令 $a_i=r(2c_i)$，$b_i=a_i\lambda_i$。由 $\log I_0(\sqrt y)$ 关于 $y$ 的凹性，
$$
\log\frac{I_0(|2c_i x_i-v_i|)}{I_0(2c_i)}
\le\frac{a_i\lambda_i^2 d}{2c_i}-b_i(z-z')\cdot x_i .
$$
积分 $m$ 后，$x_i$ 的新场向量是 $2K_i z-b_i(z-z')$。以全对齐同模场上界配分函数，这只需将角 Fourier 展开的所有相位取绝对值。设
$$
h_i'=\sqrt{4K_i^2-2d b_i(2K_i-b_i)},\quad
\Delta_i=2K_i-h_i' .
$$
没有测试的点取 $h_i'=2K_i$。用 $Z$ 表示同向场配分函数，则
$$
\log\mathcal A\le d\sum_{i\in S}\frac{a_i\lambda_i^2}{2c_i}
 +\log\frac{Z(2J,h')}{Z(2J,2K)}.\tag{6}
$$

取
$$
L_i=1.055 M_i,\qquad
\lambda_i=\frac{c_i L_i}{1+a_i c_i L_i/K_i}\qquad(i\in S).
$$
于是 $b_i\le c_i^2 L_i<0.0321$，所以 $h_i'\ge2K_i-2b_i\ge K_i+c_i$。由 (4)，
$$
\int_0^1 m_i(2J,h'+u\Delta)\,du
\ge M_i+0.18(K_i-c_i-b_i)\ge L_i\qquad(i\in S).
$$
最后一步用 $0.18(0.44-0.235-0.0321)>0.055\cdot0.55$。又 $\Delta_i\ge d b_i(1-b_i/(2K_i))$，在 (6) 对场积分即得
$$
-\log\mathcal A\ge
\frac d2\sum_{i\in S}\frac{a_i c_i L_i^2}{1+a_i c_i L_i/K_i}
\ge1.008\,\frac d2\sum_{i\in S}c_i^2 M_i^2 .\tag{7}
$$
末式用 $1/(1+c_i^2/2)\le a_i/c_i\le1$ 和
$$
\frac{1.055^2}{(1+0.235^2/2)(1+0.235^2\cdot1.055\cdot0.55/0.44)}>1.008.
$$

## 拆点图的下界

记 $\mathcal B=(\int B_z B_{z'})/(\int B_0^2)$。积分 $m$ 后，两个 $x$ 副本之间出现因子
$$
f_i(\theta_i-\theta_i')=I_0\left(2c_i\cos((\theta_i-\theta_i')/2)\right),
$$
其中 $\theta_i,\theta_i'$ 为两个副本的角。对第二个副本整体旋转，使两侧外场同向，所有相对角偏移都落在 $f_i$ 上。设 $z,z'$ 夹角为 $\alpha$，$Y_i=\theta_i-\theta_i'$。用零偏移拆点图期望和 Jensen，
$$
-\log\mathcal B
\le\sum_{i\in S}\mathbb E\left[\log f_i(Y_i)-\log f_i(Y_i+\alpha)\right].\tag{8}
$$

在该图中，给定 $m$ 后两侧独立同分布，故对整数 $n\ge1$，
$$
0\le \mathbb E\cos(nY_i)
=\mathbb E\left|\mathbb E(e^{in\theta_i}\mid m)\right|^2
\le M_i^{2n},\qquad \mathbb E\sin(nY_i)=0.
$$
最后一步先用[双角比较](twist.md)将 $m$ 钉成同向，再用[二端角核的对数凹性](network.md)将第 $n$ 个谐波控制为首谐波的 $n$ 次幂。此时首谐波恰为 $M_i$。

由 [Bessel 乘积](https://dlmf.nist.gov/10.21.E15)，略去角无关因子，$f_i(y)$ 是
$$
\prod_l (1+\rho_l e^{iy})(1+\rho_l e^{-iy}),
\qquad
\frac{\rho_l}{1+\rho_l^2}=\frac{c_i^2}{b_l^{*2}+2c_i^2}
$$
的常数倍。这里 $b_l^*$ 表示 $J_0$ 的正零点，取较小根。由 $0\le\rho_l\le c_i^2/b_l^{*2}$ 和 $b_l^*>2$ 得 $\rho_l<0.014$，后一个零点界可直接从交错级数看出。并有 $\sum_l\rho_l\le c_i^2/4$。于是
$$
\log f_i(y)=\mathrm{const}
+2\sum_{n\ge1}\frac{(-1)^{n-1}}{n}\sum_l\rho_l^n\cos(ny).
$$
在 (8) 舍去偶数阶非正项，用 $1-\cos(n\alpha)\le n^2d$，得
$$
-\log\mathcal B\le
2d\sum_i M_i^2\sum_l
\frac{\rho_l(1+\rho_l^2)}{(1-\rho_l^2)^2}
\le1.001\,\frac d2\sum_i c_i^2 M_i^2.
$$
结合 (7) 即得 (2)。
