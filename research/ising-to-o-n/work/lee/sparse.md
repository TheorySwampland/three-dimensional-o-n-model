# 稀疏接缝与一荷能隙的尺度差

取三维最近邻自由 $XY$，$\beta=\beta_\chi$，$B_r=[-4r,4r]^2$，$m_r=E_1(r)$。以 $K$ 表示一根无限自由柱的传递算子，$\psi_j$ 表示第 $j$ 荷扇区 Fourier 系数为正的单位首向量，首值为 $\lambda_j$。横向边在相邻传递步各计一半。取 $z_w=e^{i\omega_w}$，令
$$
 a_w=\langle\psi_1,z_w\psi_0\rangle,\qquad
 S_F=\sum_{w\in F}a_w^2,\qquad L_r=\log(2r),
$$
$F$ 为截面的一条完整侧边。四条侧边由对称性有相同的 $S_F$。本页给出比[每步接弱缝](../large-charge/repulsion.md)更大的降幅，
$$
 \boxed{\qquad
 m_r-m_{3r}\ge c m_r S_F/L_r^2
             \ge \frac{c'}{r^{19/3} L_r^3}.
 \qquad}                                                             \tag{1}
$$
第一步在一条接缝上将两根柱交换电荷的矩阵元直接与中性矩阵元作比。第二步将这种接缝按固定间距重复，由夹在两缝之间的自由柱控制中性压强相对于独立接缝的增量。这里的单步接缝强度始终是 $\beta$，没有用对接缝耦合的微扰展开。

## 单缝比值

将两根柱按 $F$ 镜像排列，使 $F$ 上每一点 $w$ 与对侧的 $w'$ 是最近邻。用本层乘子
$$
 V=\exp\Big(\beta\sum_{w\in F}\cos(\omega_w-\omega_{w'})\Big)
$$
连接，写 $\Psi_{ij}=\psi_i\otimes\psi_j$，$P_0=\langle\Psi_{00}, V\Psi_{00}\rangle$。有
$$
 \langle\Psi_{10},V\Psi_{10}\rangle\ge P_0,\qquad
 \boxed{\quad
 \langle\Psi_{10},V\Psi_{01}\rangle\ge c P_0 S_F/L_r .
 \quad}                                                             \tag{2}
$$

第一式可在时间 $[-N,N]$、两端自由的两份柱上插入 $z_{(-N,o)}\bar z_{(N,o)}$，两个端点都在第一份。在中央层接缝后，归一化二点随增边不减。将它除以未接缝时的二点，送 $N\to\infty$，按两侧首投影，比值即为 $\langle\Psi_{10},V\Psi_{10}\rangle/P_0$。$o$ 任取，非负 Fourier 表示保证所需端点投影非零。

为证第二式，写
$$
 C(q)=\langle\psi_0,z^q\psi_0\rangle,\qquad
 M(q)=\langle\psi_1,z^q\psi_0\rangle,\qquad
 b_q=\prod_{w\in F}I_{|q_w|}(\beta)
 \quad(q\in\mathbb Z^F).
$$
这里 $z^q=\prod_{w\in F}z_w^{q_w}$，顶点字母也表示其单位向量。由入射荷数 $C(q)$ 只在总和为零时非零，$M(q)$ 只在总和为一时非零，所有数为实非负，且 $C(-q)=C(q)$。展开接缝，
$$
 P_0=\sum_q b_q C(q)^2,\qquad
 \langle\Psi_{10},V\Psi_{01}\rangle=\sum_q b_q M(q)^2.
$$
各和绝对收敛。另有
$$
 \sum_q b_q M(q) C(q-w)
 = \langle\Psi_{10}, V z_{w'}\Psi_{00}\rangle
 \ge c P_0 a_w .                                                      \tag{3}
$$
在有限柱上读取第一份左端 $(-N,o)$ 到对侧中央点 $w'$ 的点积。接通 $V$ 后的读数由 Ginibre、[零荷乘积](../infrared/charged.md)和一条 $\beta$ 边的点积下界，至少为未接通时从 $(-N,o)$ 到本侧 $w$ 的读数乘 $I_1(\beta)/I_0(\beta)$。除去左端至中央层的共同首投影系数，送 $N\to\infty$ 得 (3)。只有一个远端带荷，所以只除一次相应衰减因子。

令 $G_V$ 表示两根无限柱之间仅在中央层接 $V$ 时的点积。再展开一次得
$$
 \sum_q b_q C(q-w) C(q-y)= P_0 G_V(w,y').
$$
这张图可嵌入三维临界全格，故 $G_V(w,y')\le C/(1+|w-y|)$，在一条边上的行和至多为 $C L_r$。将 (3) 乘 $a_w$ 求和并用 Cauchy–Schwarz，
$$
 c^2 P_0^2 S_F^2
 \le \langle\Psi_{10},V\Psi_{01}\rangle\,
       P_0\sum_{w,y\in F}a_w G_V(w,y')a_y
 \le C \langle\Psi_{10},V\Psi_{01}\rangle P_0 L_r S_F .
$$
于是 (2) 成立。相同的 Gram 行和估计在单柱上给 $S_F\le C L_r$，因为单层点积矩阵在正半定序下支配 $a a^{\mathsf T}$。

## 多缝的中性压强

令 $P=(K\otimes K)/\lambda_0^2$，在相隔偶数 $l\ge32$ 个原时间步的各层接通 $V$。实对称、非负定的周期传递算子为
$$
 T=P^{l/2} V P^{l/2}.
$$
记 $\Lambda_j$ 为总荷 $j$ 扇区的首值。将 $\Phi=(\Psi_{10}+\Psi_{01})/\sqrt2$ 作试探向量，因 $P\Phi=e^{-m_r}\Phi$，由 (2) 得
$$
 \Lambda_1\ge e^{-l m_r} P_0(1+c S_F/L_r).                              \tag{4}
$$
中性首值满足
$$
 \boxed{\quad \log\Lambda_0\le\log P_0+
                  C r^7 e^{-c l m_r}.\quad}                             \tag{5}
$$

为证 (5)，只在有限多个间隔 $l$ 的层接缝，两端先取自由再送时间端点趋于无穷。将最右一条接缝从零加到 $\beta$，对强度求导，等于该层各连接边 $e$ 的点积和。比较在已有左侧接缝时的导数和只接这一条缝时的导数。后者不小于把最右缝和前一缝中间的所有时间边切断后的导数，因为切断后左侧接缝的存在不再有影响，补回中间边只会增大点积。

插值切断中间的两排时间边，至多共 $C r^2$ 条。对任一中间边 $f$，由[能量协方差](../embedding/energy.md)及[复 Wick 界](../loop/overlap.md)，
$$
 0\le \operatorname{Cov}(E_e,E_f)
 \le C \max_{u\in e,v\in f} G(u,v)^2 .
$$
对中间点 $v$ 在半长 $\lfloor l/4\rfloor$ 的时间带用[首次越界公式](../infrared/scale.md#首次越界与临界下界)。带内没有连接两根柱的边，故只需用 $v$ 这一根。横向到达柱壁不会走出图。至多 $C r^2$ 条出界边的第一个因子可由 Ginibre 增到未接缝的单根无限柱，点积至多 $e^{-m_r\lfloor l/4\rfloor}$，由一荷扇区范数即得。第二个因子至多为一。因此该协方差至多为 $C r^4 e^{-c l m_r}$。计入全部 $f$ 和至多 $C r$ 条 $e$，积分两次得到每条新缝相对于孤立接缝的额外对数压强至多 $C r^7e^{-c l m_r}$。此界与更早的接缝数完全无关。

因此在两端远离并取零荷首投影后，对每个 $n\ge1$ 有
$$
 \langle\Psi_{00},T^n\Psi_{00}\rangle
       \le P_0^n\exp(C n r^7 e^{-c l m_r}).
$$
总荷零扇区的首向量与 $\Psi_{00}$ 内积非零。例如 $P$ 在每个单柱荷扇区内的 Fourier 矩阵元严格为正，$V$ 可传任意整数荷，两侧各有至少一步 $P$，所以 $T$ 在任一固定总荷扇区的 Fourier 矩阵元严格为正。取 $n$ 次根得 (5)。同一正性说明从固定位置插入的一荷二点沿周期方向的衰减率正是 $l^{-1}\log(\Lambda_0/\Lambda_1)$。这里在两缝正中插入，传递步即为 $T$。

## 选择间距

由[最近一面振幅 (5)](../large-charge/repulsion.md)和[距离权下界](../large-charge/profile.md)，
$$
 S_F\ge c a_*^2 r^{-3},\qquad
 a_*^2\ge c r^{-7/4} L_r^{-1/2}.                                       \tag{6}
$$
选最小的偶数 $l\ge32+C_1 L_r/m_r$。由 (6) 和 $S_F\le C L_r$，取 $C_1$ 充分大，(5) 中的误差至多为 $\frac12\log(1+c S_F/L_r)$。又 $m_r$ 由保留单条时间链有绝对上界，故 $l\le C L_r/m_r$。把接缝柱嵌入半径 $3r$ 的自由柱并增边，(4)、(5) 给
$$
 m_{3r}\le l^{-1}\log(\Lambda_0/\Lambda_1)
         \le m_r-c m_r S_F/L_r^2.
$$

为得 (1) 第二式，若 $m_r>1/(10r)$，用 (6) 即够。否则置 $k=\lfloor1/m_r\rfloor$，$H=kG_\infty(k e_1)$。由[自选尺度证明 (4)–(5)](../large-charge/scale.md)的两项中间估计，
$$
 a_*^2\ge c r^{-5/3}L_r^{-1/2}H^{1/3},
 \qquad m_r\ge c r^{-5/3}L_r^{-1/2}H^{-2/3}.
$$
因 $H\le C$，两式相乘再用 (6) 即得所写 $r^{-19/3} L_r^{-3}$。这一差仍比临界尺寸尺度 $r^{-1}$ 小。证明只在固定有限截面上使用首投影，未引入任何中性扇区内部的谱隙。

## 相邻扇区的共同估计

前两步对任意 $q\ge1$ 给出一个双柱比较。记
$$
 a_q(x)=\langle\psi_q,z_x\psi_{q-1}\rangle,\qquad
 S_F(q)=\sum_{w\in F}a_q(w)^2 .
$$
有以下同层比较及其推论，
$$
 \boxed{\begin{aligned}
 a_q(w)&\ge a_q(x) G((0,w),(0,x)),\\
 S_F(q)&\ge c r^{-5},\\
 E_{2q-1}(3r)&\le E_q(r)+E_{q-1}(r)
       -\frac{c m_r}{L_r}\log[1+c S_F(q)/L_r].
 \end{aligned}}                                                     \tag{7}
$$
这里 $G$ 为未接缝的单柱真空点积。常数与 $q$ 一致。最后一式在两根柱之间传递一个单位的差荷，不是同一个截面的电荷二阶差分。

先在对称有限柱中，记 $u=(-N,o)$、$v=(N,o)$，并把 $x,w$ 放在中层。写 $C(P)$ 为任意中性整数荷的归一化积分。取 $P=(q-1)(u-v)$，由[任意背景的有向三角不等式](../switch/background.md)，
$$
 C(P+w-v) C(P)\ge C(P+w-x) C(P+x-v).
$$
时间反射加整体反号给 $C(P+w-x)=C(P-w+x)$，Ginibre 给这两个数的平均至少 $G(w,x) C(P)$，有限柱点积仍记 $G$。约去 $C(P)$ 后同除以左右两段首投影系数，送 $N\to\infty$ 得第一式。实际上可将 $G$ 换为
$\langle\psi_{q-1},z_w\bar z_x\psi_{q-1}\rangle$；交换两端和符号用另一个背景也可换为荷 $q$ 的同层读数。

由[单条差线](line.md)有 $\sum_x a_q(x)^2\ge1$。取 $a_q(x)$ 最大处及离它最近的侧壁 $F$，则 $a_q(x)\ge(8r+1)^{-1}$。在该点放下半径为最近壁距离 $d$ 的临界自由盒，所选面的点积和至少为正常数。将每个端点的时间坐标压到零只增大点积，这在无限柱上由时间反射比较成立。按[最近面的总振幅](../large-charge/repulsion.md)同样求和，得到
$$
 \sum_{w\in F}G((0,w),(0,x))\ge c/(d+1),\qquad
 S_F(q)\ge c a_q(x)^2/r^3.
$$
$d=0$ 时取 $w=x$。四面可旋转互换，故 (7) 第二式对任何一面成立。

最后，用 $\Psi_{q,q-1},\Psi_{q-1,q}$ 替代 (2) 的两向量。对角项仍至少为 $P_0$，因为同时在两根柱的端部插入对应中性整数荷，归一化积分随增边不减。非对角项的平方表示改成
$$
 \langle\Psi_{q,q-1},V\Psi_{q-1,q}\rangle
       =\sum_\nu b_\nu M_q(\nu)^2,
 \qquad M_q(\nu)=\langle\psi_q,z^\nu\psi_{q-1}\rangle .
$$
在 (3) 的左边也用 $M_q$，此时矩阵元为
$\langle\Psi_{q,0},V z_{w'}\Psi_{q-1,0}\rangle$。先在第一根有限柱两端插入荷 $-q,q-1$，在第二根的 $w'$ 插入一单位正荷。由 Ginibre，保留接缝上仅仅 $ww'$ 这条边使归一化积分不增。仅有这一条连接边时，把第二根柱全部积分掉，由其旋转不变性，余下恰等于在第一根柱的 $w$ 插入正荷，乘 $I_1(\beta)/I_0(\beta)$。取首投影得到 (3) 右侧的 $c P_0 a_q(w)$，无需任何依赖 $q$ 的局部换位常数。与 (2) 完全相同的 Gram 估计给
$$
 \langle\Psi_{q,q-1},V\Psi_{q-1,q}\rangle\ge cP_0 S_F(q)/L_r .
$$
将两向量的归一化和代入周期传递算子的 Rayleigh 商，(4) 右边的衰减因子改成 $\exp(-l[E_q(r)+E_{q-1}(r)])$，中性误差 (5) 保持不变。由 $S_F(q)\ge c r^{-5}$ 可以在选择 $l$ 时统一吸收这项误差，得到 (7)。这里用到增边将总荷 $2q-1$ 的两端整数荷矩由周期接缝图比较到完整的宽柱，每个 $q$ 先固定后取时间指数。
