# 对向扭转的二次上界与补偿场代价

本页给出任意实边相位的有限图界，包括两端相反的固定角。将它用于分隔面上的负补偿场，可在不预设带符号背景协方差支配的情形下得到加权响应估计。

## 任意相位

取有限图 XY 系综，$D_e\theta$ 为边两端角差，允许一端或两端为固定零角标签。各边 $J_e\ge0$，实向量 $A$ 为相位，令
$$
Z(A)=\int\exp\left(\sum_e J_e\cos(D_e\theta+A_e)\right)d\theta,
\quad
F(A)=\log\frac{Z(0)}{Z(A)},
\quad
\mathcal E(A)=\left.\frac{d^2}{dt^2}F(tA)\right|_{t=0}.
$$
角积分均取积 Haar 概率。则
$$
\boxed{\quad 0\le F(A)\le\frac12\mathcal E(A).\quad}
\tag{1}
$$
右侧是完整零相位 Hessian，保留了对流方差的扣除，不能只用每条边的裸耦合代替而期待同样的尺度收益。

**证明。** 记
$$
I_m(B)=\int\prod_e\cos(D_e\theta+B_e)^{m_e}d\theta,\quad
w_m=\prod_e\frac{(2J_e)^{m_e}}{m_e!}.
$$
两份积分角写作 $\theta=\alpha+\gamma$、$\theta'=\alpha-\gamma$，积 Haar 测度在满群同态下推前仍为积 Haar。对指数按边展开得
$$
Z(B+C)Z(B-C)=\sum_m w_m I_m(B)I_m(C).
\tag{2}
$$
有限图上以 $\sum_m w_m$ 作绝对上界即可逐项积分。将 $C=0$，再用 Cauchy–Schwarz 和 (2) 的两种对角情形，
$$
Z(B)^4\le\left(\sum_m w_m I_m(B)^2\right)
\left(\sum_m w_m I_m(0)^2\right)
= Z(2B)Z(0)^3 .
$$
因此 $F(A)\le 4^n F(2^{-n}A)$。因 $F$ 光滑偶对称，令 $n\to\infty$ 给出 (1) 右侧。左侧直接由边权的非负 Fourier 系数及三角不等式得到。证毕。

式 (2) 的非对角应用还给
$$
F(B+C)+F(B-C)\ge [F(2B)+F(2C)]/2.
\tag{3}
$$
这是 Cauchy–Schwarz 的方向，不能把右侧换成 $2F(B)+2F(C)$。式 (1) 也不自动给出偏移后任意方向的 Hessian 上界。

## 两端全角范围

令 $P(h)=\log(Z_h/Z_0)$，$Z_h$ 是沿第一轴施加实纵场 $h$ 后的配分函数。$m_i(h)=\langle\cos\theta_i\rangle_h$，$K_h(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_h$。给 $u,v\ge0$ 各接一组固定标签边，标签夹角为 $\alpha$，配分函数记为 $Z_{u,v}(\alpha)$，$T(u,v)=u^{\mathsf T}K_{u+v}v$。两组源可在同一顶点重叠。则
$$
\boxed{\quad (1-\cos\alpha)T(u,v)
\le \log\frac{Z_{u,v}(0)}{Z_{u,v}(\alpha)}
\le \frac{\alpha^2}2 T(u,v),\qquad |\alpha|\le\pi.\quad}
\tag{4}
$$
左侧由[相对角零点分解](../../lee/phase/angle.md)中 $-\log(1-p(1-\cos\alpha))\ge p(1-\cos\alpha)$ 得到，右侧用 (1)。即使 $\alpha=\pi$，也没有对零点与 $-1$ 之间距离的要求。两端分别固定一片格点时，可删去这些格点，把通向它们的边改成标签边。直接横越两片的边给出额外的 $J_e(1-\cos\alpha)$ 与曲率 $J_e$，因此同样成立。

## 补偿场的加权控制

设 $H,b\ge0$，$P(H-b)\le P(H)$。由同向 Ginibre 超加性和 (4)，
$$
P(b)\le P(H+b)-P(H-b)\le\tfrac{\pi^2}2 T(H,b)
\le\tfrac{\pi^2}2\min\{ b^{\mathsf T}m(H),H^{\mathsf T}m(b)\}.
\tag{5}
$$
最后一步由正场横向核随场逐项不增与 $K_hh=m(h)$。又 $m(tb)/t$ 在 $t>0$ 上逐项不增，对 $t\in[0,1]$ 积分即有 $2P(b)\ge b^{\mathsf T}m(b)$。从而
$$
\boxed{\quad b^{\mathsf T}m(b)\le\pi^2 b^{\mathsf T}m(H).\quad}
\tag{6}
$$
例如取 $F$ 为任意格点集，在 $b\ge0$、$\operatorname{supp}b\subset F$ 的锥上极小化 $P(H-b)$。有限图上此连续函数强制趋于无穷，因为删去全部内部边至多改变对数配分函数一个固定常数，余下为单点 $\log I_0$ 之和。故存在极小点，严格凸性由非零线性组合的正方差给出。此点满足 $m_i(H-b)\le0$ 对所有 $i\in F$，且 $b_i>0$ 时取等。由零补偿可行，它满足 (5) 的假设。其压强代价至多为 $b^{\mathsf T}m(H)$，由 $P$ 的凸性直接得到。

与 [Ising I 的补偿定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Barrier/Compensation.lean) 相比，(6) 控制活跃格点的加权和。它没有断言每个活跃点逐点比较。若 $H=u+v$ 且 $F$ 分隔两源，这个估计也没有单独证明 $P(H-b)\le P(u)+P(v)$。两者在使用分隔面时必须区分。

## 共同平面的球面自旋

式 (1) 对每个整数 $N\ge2$ 的单位球面自旋仍成立，允许各条边和标签边分别施加绕同一坐标平面的任意转角。具体取
$$
s_i=(r_i\cos\theta_i,r_i\sin\theta_i,v_i),\qquad r_i=\sqrt{1-|v_i|^2}.
$$
固定平面外全部向量 $v_i$，剩余角先验为独立 Haar。若固定端点也在该平面内且初始方向相同，余下是边权 $J_{ij}r_i r_j$ 的 XY 系统，因子 $\exp(\sum J_{ij}v_i\cdot v_j)$ 不随转角变化。记零扭转条件下的 $v$ 边缘为 $\nu$，条件扭转代价和零角曲率为 $F_v,\mathcal E_v$。有
$$
e^{-F(A)}=\int e^{-F_v(A)}d\nu(v),\qquad
\mathcal E(A)=\int\mathcal E_v(A)d\nu(v).
$$
第二式因各 $F_v(tA)$ 在零角一阶导数为零，有限图上可一致微分。应用 (1) 与 Jensen 得 $0\le F(A)\le\mathcal E(A)/2$。因此 (4) 的上界也传到 $O(N)$。这里没有以混合直接推出 (4) 的下界或 (5)，后两式另外用到 XY 的相关不等式。

## 分隔面的总价

以下仍在 XY 模型中。假定 $b$ 支撑于 $F$，$P(H-b)\le P(H)$，$M=\sup_{i\in F} m_i(H)$。设 $F$ 能由 $k$ 个贴片覆盖，同片内所有 $i,j$ 在原自由图上的单分量二点函数均至少为 $q>0$。写 $C=\pi^2/2$，$d=\log(3/2)$。则
$$
 M\le \frac d{2C}\sqrt q
 \quad\Longrightarrow\quad
 \sum_i b_i\le\frac{4C}{d}\frac{kM}{q},\qquad
 P(H)-P(H-b)\le\frac{4C}{d}\frac{kM^2}{q}.                          \tag{7}
$$

将贴片依次去重，在第 $j$ 片的场及其总量记为 $b_j,B_j$。单片自由方差 $V_j$ 至少为 $qB_j^2$。展开指数，保留零次与二次项，对 $V_j\le1$ 用 $\log(1+V_j/2)\ge d V_j$。对 $V_j>1$ 先缩至单位方差，再用压强凸性放大。于是由同向超加性及 (5)，
$$
d\sum_j \min(q B_j^2,\sqrt q B_j)\le \sum_jP(b_j)\le P(b)
\le C M\sum_j B_j.
$$
令 $B_>$ 为 $\sqrt q B_j>1$ 的贴片总量，$B_\le$ 为其余总量。假设下得 $B_>\le B_\le$，再用 $dq B_\le^2/k\le 2CM B_\le$ 即得第一式。第二式来自凸性。也可直接将同片二点下界换成每个非负贴片场的方差下界。

特别地，若 $H=u+v$ 且 $F$ 分隔两源，定义
$$
\mathcal C_F(H)=P(H)-\min_{b\ge0,\ \operatorname{supp} b\subset F}P(H-b).
$$
一旦在所需几何上证明
$$
P(u+v)-P(u)-P(v)\le C_0\mathcal C_F(u+v)                         \tag{8}
$$
并有一致的 $C_0$，就可由 (7) 控制混合压强。不必要求 (6) 逐点成立，也不必在 (8) 中取最优常数一。当前对一般三维分隔面尚缺 (8)。
