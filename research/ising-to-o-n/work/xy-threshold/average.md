# 只在平均后平移不变的远腿

取三维零场 XY，固定 $\beta_\chi\le\beta\le\beta_m$。采用[一荷秩一](separation.md)的 $G,a_P$。这里给出一个在有限图集合上取平均后才有远点平移比的版本。用途是在镜面差分本身很小时仍识别靠近该面的链端。

## 条件

每个 $n$ 允许用任意有限正测度 $d\nu_n(\omega)$ 选图及终点 $b=b(\omega)$。图是原格的有限子图，补零后有最近邻强度 $0\le J^\omega_e\le\beta$，$\mu_\omega$ 为自由律，$G_\omega(i,j)$ 为点积。允许总测度随 $n$ 发散。写 $\mathcal I_n f=\int f_\omega\,d\nu_n$。假定 $|b|\to\infty$ 在所选图上一致成立，$m_n=\mathcal I_n G_\omega(0,b)>0$，并且每个固定 $u$ 与每条固定边 $e$ 均满足
$$
 \frac{\mathcal I_n G_\omega(u,b)}{m_n}\longrightarrow1,\qquad
 \frac{\mathcal I_n[(\beta-J^\omega_e)G_\omega(u,b)]}{m_n}
                              \longrightarrow0.                      \tag{1}
$$
**不要求**按 $G_\omega(0,b)$ 抽图时逐图的任意平移比接近一。

记 $c_\omega(P)=\mu_\omega e^{\mathrm i P\cdot\theta}$。则每个固定总荷一的有限整数表 $P$ 有
$$
       \boxed{\qquad
        \frac{\mathcal I_n c_\omega(P-b)}{m_n}\longrightarrow a_P .
       \qquad}                                                       \tag{2}
$$
若对所选图先按 $G_\omega(0,b)$ 加权再归一，随后取从零到 $b$ 的普通有源链，任意固定步数的带时间前缀都依总变差收敛到[普通单臂](arm.md)的同一前缀。这对从 $b$ 到零的链从终点反读当然也成立。

## 取极限前的准备

对任意固定的整数表 $U$，约定 $\|U\|_1$ 计入所有重数。由[逐腿抽取](separation.md#固定局部更改下的短程项)可用的一个界是
$$
        c_\omega(P-b)\le\sum_{u:P_u>0}P_u G_\omega(u,b).             \tag{3}
$$
它也适用于再减弱固定边的图。由 (1) 作对角选取，可以只在一组图上工作，使每条固定边的强度一致趋于 $\beta$，而对每个固定位移 $u$，所去掉图的 $G_\omega(u,b)$ 积分为 $o(m_n)$。由 (3) 这也足以去掉所有固定目标的误差。于是未改动时的任一局部荷矩在所留图上一致趋于全格值。事实上可将其夹在固定小盒下界与全格上界之间，先让小盒内的边趋于原值，再增大盒，使用 Ginibre。对固定边集上的改动和配分比也有该局部极限，由有界局部倾斜即得。

## 带背景的平均

取包含原点和 $P$ 支撑的固定连通边集 $L$，把该处强度减半，记为上标 $L$。置 $U=P-\delta_0$，$D=c^L(U)>0$，$F(z)=c^L(P-z)$，不带 $\omega$ 的读数取全格固定改图。对所留样本用
$$
              K_{ij}^\omega=
                 c_\omega^L(U+i-j)/c_\omega^L(U).
$$
分母一致趋于 $D$。固定 $z,w$ 时，
$$
 \begin{aligned}
   K_{0z}^\omega&\longrightarrow F(z)/D,\\
   K_{zw}^\omega&\longrightarrow K_{zw}
                              =G(z-w)+O_L(G(z)G(w)),\\
   m_n^{-1}\mathcal I_n K_{zb}^\omega&=1+O_L(G(z))+o_n(1) .
 \end{aligned}                                                       \tag{4}
$$
前两行是局部极限和[固定中性团的估计 (8)](separation.md#固定局部更改下的短程项)。末行展开 $Z_U e^{-W_L^\omega}$ 的 Fourier 级数，其中 $W_L^\omega$ 为本次扣掉的边指数。用[两条跨团腿 (6)](separation.md#固定局部更改下的短程项)，从支撑 $L$ 的中性读数到 $z-b$，一条腿到 $z$，另一条到 $b$。故误差至多
$C_L G(z)\sum_{l\in V(L)}G_\omega(l,b)$，常数也允许依赖 $P$。对 $\omega$ 积分后用 (1) 即得。主项恰为 $G_\omega(z,b)$。这里只对远离 $L$ 的固定 $z$ 要求所示误差。

在各图上取[带背景的开迹测度](../switch/background.md)，两端为 $0,b$，再以 $\nu_n/m_n$ 混合为 $\mathcal M_n$。其质量是 $m_n^{-1}\mathcal I_n K^\omega_{0b}$。一访矩为 $m_n^{-1}\mathcal I_n K^\omega_{0z}K^\omega_{zb}$，二访上界为[有序二访 (9)](separation.md#保留顺序的二访界)的积分。对两个次序的几何平均先对 $\omega$ 用 Cauchy。每个单独次序中，只有最后一条腿到 $b$，其余都一致收敛，故正好可以用 (4)。这些量对固定点一致有界，亦由 (3) 得到。

具体地，取[增长壳](separation.md#多壳下界的系数) $A_r$，$m_r'=\sum_{z\in A_r}G(z)$，$V_r=(m_r')^{-1}\sum_{z\in A_r}\mathbf1_{\{z\text{ 被访问}\}}$。写 $H_L=\lim F(z)/G(z)$，由已知全格固定改动的一荷结论存在。则
$$
 \begin{aligned}
  &\lim_r\limsup_n|\mathcal M_n V_r-H_L/D|=0,\qquad
    \limsup_r\limsup_n\mathcal M_n V_r^2<\infty,\\
  &\limsup_r\limsup_s\limsup_n\mathcal M_n(V_rV_s)\le H_L/D .
 \end{aligned}
$$
第一行对 (4) 求和，用 $F(z)\le C_L G(z)$ 和 $\sum_{w\in A_r}G(w-z)\le C m_r'$。第二行按两个次序分别求和。从内壳到外壳用 $G(w-z)/G(w)\to1$ 于固定的内壳，余项在 $r\to\infty$ 时消失。从外壳返回的项至多
$C_L |A_r|\sum_{A_s}G(w)^2/(m_r'm_s')$，先送 $s$ 时为零。用上述 Cauchy 亦可去掉交叉项。选任意多个依次足够远的壳，对 $V_r$ 的算术平均用二阶矩下界，再让壳数趋于无穷，得到
$$
              \liminf_n m_n^{-1}\mathcal I_n c^L_\omega(P-b)
                                                \ge H_L .            \tag{5}
$$

## 等号及前缀

按[预留键还原](separation.md#预留的键迫使所有下界取等)，把 $e^{W_L^\omega}$ 展开为非负系数的中性 Fourier 词。系数和归一化常数对每个词都一致趋于固定全格值。将 (5) 同时用于 $P=\delta_0+U$ 的每个中性 $U$，还原后左侧各项之和为一，右侧各项之和也为一。各极限系数严格正，故无一项能严格超过自己的下界，(5) 是等号极限。把 $P$ 换回任意固定总荷一的表，还原给出 (2)，级数尾由 (3) 及系数的一阶矩尾一致控制。

同理，对任意固定局部有界边指数倾斜，只要其 Fourier 系数的一阶绝对矩有限，就能在 (2) 中逐项取极限。给定固定前缀的步列和绝对停留时间，写 $r$ 为由它产生的剩余半径，$l$ 为末点。按[前缀公式 (7)](arm.md#条件于任何有限前缀)，混合后的密度为
$$
    \frac{1}{m_n}\mathcal I_n\left[
        \prod_{\rm 步}\frac{J_e^\omega}2
        \ \frac{Z_{\omega,r}}{Z_\omega}\,
                       r_l G_\omega^r(l,b)\right] .
$$
括号只是一项有限改动后的远腿及有限个局部常数，其极限由刚才的论证给出。在被去掉的样本上用 (3) 处理。于是每个固定步列几乎处处的密度极限恰为普通单臂密度。两边总质量都为一，故为总变差收敛。
