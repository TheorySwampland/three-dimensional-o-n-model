# 等温点的局部作用与开链长

研究推导，待复核。只用各向同性零场。$N=3,4$，三维偶环面，体积 $V$，耦合在固定正紧区间内。记
$$
 \begin{gathered}
 S=\sum_x s_x,\quad \chi=E|S|^2/V,\quad
 k_a(F)=\chi^{-1}E[S^a F],\\
 T_{ab}(F)=\chi^{-1}\operatorname{Cov}(S^a S^b,F),\qquad
 T=\operatorname{tr} T_{ab} ,\\
 B_{ij}=\chi^{-1}E[S^1 S^2 s_i^1 s_j^2],\qquad B=B_{00}.
 \end{gathered}
$$
这里 $T$ 指对内部下标求迹。直接依赖为[两块格条件](../../../ising-to-o-n/work/phase-diagram/tilt.md#二倾斜场轴)、[开链切边 (5)](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#三端点自由的标记链)及下面的符号连接估计。令 $\ell$ 为两端自由的磁化率开链长，$E_e=s_0\cdot s_{e_1}$。

## 结论

任一固定有限支撑 $D$，对任意可测 $|F|\le1$，
$$
 \boxed{\quad
     |k_a(F)|\le C_D,\qquad |T_{ab}(F)|\le C_D B,
   \qquad B\asymp E_{\mathbb D}\ell\gtrsim 1 .
       \quad}                                                       \tag{1}
$$
在 $D$ 上相对于球面乘积先验，$k_a$ 和 $T_{ab}/B$ 的有号密度在每个固定阶有统一光滑界。特别地，$\chi\to\infty$ 的任意列上可同时取局部子列得真实极限 $P$ 与平移不变的实线性作用 $k_a^\circ,\Theta_{ab}$，杀常数。在极限逆温下，记 $P_U$ 为任一有限区域的 Gibbs 条件平均，对所有局部测试有
$$
     k_a^\circ(F)=k_a^\circ(P_U F),\qquad
     \Theta_{ab}(F)=\Theta_{ab}(P_U F).                               \tag{2}
$$
归一和等温响应恰为
$$
 \begin{aligned}
 k_a^\circ(s_0^b)&=\delta_{ab}/N,\qquad
             \Theta_{12}(s_0^1s_0^2)=1,\\
 \operatorname{tr}\Theta(E_e)
       &=\lim \frac{\partial_\beta\log\chi}{3B}
         =\lim 2N\frac{B_{0e_1}}B(1-d),
 \end{aligned}                                                       \tag{3}
$$
$d$ 为[删链后其余副本的相对亏损 (6)](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#三端点自由的标记链)。不假定 $\operatorname{tr}\Theta$ 非零。若在有限图上把沿逆温方向的变化保留，以下还给出未经 $B$ 归一的局部接触项。

## 不同内部下标

给定全图绝对值 $r_i^a=|s_i^a|$，各轴的号独立，边强为 $\beta r_i^a r_j^a$。以 $C_{ij}^a$ 为该号图二点，
$$
                W_i^a=\sum_x r_x^a C_{xi}^a .
$$
给定绝对值，按各轴独立取随机簇。含 $x$ 的 $a$ 号簇若不碰 $D$，则包含该号一次的插入对 $F$ 没有贡献。因此 $a\ne b$ 时
$$
 \chi |k_a(F)|\le \sum_{i\in D} E W_i^a,\qquad
 \chi |T_{ab}(F)|\le\sum_{i,j\in D}E[W_i^a W_j^b].
                                                                    \tag{4}
$$
同时 $E[r_i^a W_i^a]=\chi/N$，$E[r_i^a r_j^b W_i^a W_j^b]=\chi B_{ij}$。任取固定连通 $U$ 包住 $D$ 及原点，以 $W_y^{a,-}$ 为删掉 $U$ 后的和，定义
$$
                 L_a=1+\sum_{y\in\partial^+U}r_y^a W_y^{a,-}.
$$
对所有 $i\in U$ 有 $W_i^a\le C_U L_a$。确实 $x\notin U$ 时按穿出 $U$ 的第一条边作 Simon–Lieb 切割，内段至多一，切边付 $\beta r_y^a$，外段取删区二点。等价地可从 $x$ 端先走到 $U$，先段在补图中，余段上界一。反之若 $U$ 上所有分量绝对值都大于小常数，则 $W_i^a\ge c_U L_a$。对每个 $y$ 取 $U$ 内从 $i$ 到相邻点的路，接到 $y$ 再接删区二点，用 Griffiths 及最后一边 $\tanh(\beta r_z^a r_y^a)\gtrsim r_y^a$，常数项用 $x=i$。该好事件给定外绝对值后概率有统一正下界，因 $U$ 局部条件密度与先验可比。故
$$
 E W_i^a\lesssim_U\chi,\qquad
 E[W_i^a W_j^b]\asymp_U\chi B_{ij}\asymp_U\chi B .
$$
这证明 (4) 所需界，对所有迹为零的对称矩阵收缩也成立，只需旋转内部两轴。

[开链切边](../../../ising-to-o-n/work/phase-diagram/reciprocal.md#三端点自由的标记链)给 $E_{\mathbb D}\ell=6N\beta B_{0e_1}$。上式和 $W_i^a\ge r_i^a$ 至少给 $B\gtrsim1/\chi$。另一方面开链端距至多 $R$ 的概率至多 $|Q_R|/\chi$。故 $B\gtrsim1$，且 $\chi\to\infty$ 时 $B\to\infty$。

## 二块分解控制迹

把轴分成 $P,Q$ 两块，维数 $2,N-2$。本节 $P$ 用作内部投影。写
$$
 A(F)=\frac1{2\chi}\operatorname{Cov}(|P S|^2,F),\qquad
 D'(F)=\frac1{(N-2)\chi}\operatorname{Cov}(|Q S|^2,F).
$$
上节给 $|(A-D')(F)|\lesssim_D B$，包含任意可测且有界的半径和角函数。令 $a_i=|Ps_i|^2$，活动角 $\theta$，被动角 $\varphi$（维数一时用号）。令
$$
 H=\prod_{i\in D}\mathbf1_{\{a_i\ge t_i\}},\qquad
 U=H\cos(p\cdot\theta),\qquad W=\cos(q\cdot\varphi),
$$
其中 $p,q$ 为支在 $D$ 的整数列，被动号情形用任一号乘积作 $W$。则统一于荷和阈值有
$$
        |A(UW)|\le A(U)-A(W)\lesssim_D B.                           \tag{5}
$$
给定表 $a$ 后两块独立，表满足格条件。$Y=|PS|^2/(2\chi)$ 及 $U$ 的条件均值 $f,u$ 递增，$W$ 的条件均值 $w$ 递减，$0\le u,w\le1$。用 Ginibre 或 Griffiths 得 $\operatorname{Cov}(Y,U\mid a)\ge0$，故 $A(U)\ge0,\ A(W)\le0$。被动插入相反，$D'(U)\le0,\ D'(W)\ge0$。于是 (5) 右端由两个无迹收缩控制。另一方面
$$
   A(UW)=E[w\operatorname{Cov}(Y,U\mid a)]+\operatorname{Cov}(f,uw).
$$
$u-w\pm uw$ 均递增，所以末项绝对值至多 $\operatorname{Cov}(f,u-w)$，给出 (5)。同理可得 $D'$ 的界，也可直接用 $A-D'$。

若 $F$ 在各球面坐标光滑，则由 (5)
$$
             |T_{ab}(F)|\lesssim_D B \|F\|_{C^{m_D}}               \tag{6}
$$
对某固定有限 $m_D$ 成立。先在两块各自整体取反角平均，二维块的 Fourier 展开只余余弦，一维块用 Walsh 展开。用 $a_i=\cos^2 v_i,\ 0\le v_i\le\pi/2$，参数化每处分量为两块单位向量乘 $\cos v_i,\sin v_i$。所有角导数与 $v$ 导数均有通常光滑界。每个角系数只须对各 $v_i$ 用一次从 $\pi/2$ 出发的微积分公式，所得为若干 $H$ 的有号积分，其总变差由各混合一阶导数控制。再取足够的角导数使 Fourier 系数绝对可和。此处无须在振幅很小时除以振幅。

## 条件接触项与光滑密度

对给定有限 $U$，令 $\Delta=F-P_U F$，$S_U=\sum_{i\in U}s_i$。则精确有
$$
 \begin{aligned}
 k_a(\Delta)&=\chi^{-1} E[S_U^a\Delta],\\
 T_{ab}(\Delta)
   &=k_a(S_U^b\Delta)+k_b(S_U^a\Delta)
                       -\chi^{-1}E[S_U^a S_U^b\Delta].
 \end{aligned}                                                       \tag{7}
$$
只需把全在区外的乘积消掉。若 $|F|\le1$ 只读 $D$，取 $U=D$。由 (4) 第一项，(7) 右边为 $O_D(1)$。$P_DF$ 在外邻居上的一切固定阶导数一致有界，因局部 Gibbs 核如此，按 (6) 得到 (1)。

最后将 $F$ 视为 $D$ 内自旋 $\xi$ 的任意测试，局部条件密度记为 $g(\xi\mid s_{\partial^+D})$。把 $S=S_D+S_{D^c}$ 代进 $k,T_{ab}$，在含区外一次或两次的项中先积掉 $\xi$。系数只含 $S_D(\xi),g(\xi\mid\cdot)$ 及固定次乘积。区外两次项和中心化合并成
$$
 \chi^{-1} E[(S_{D^c}^a S_{D^c}^b-E S^a S^b)g(\xi\mid\cdot)] .
$$
再把区外和写回全和减 $S_D$，即可用 (1) 及 $k$ 的界，任意固定阶 $\xi$ 导数同样处理。由此得到密度光滑界。取子列，由 (7)、$\chi,B\to\infty$ 得 (2)。最后按平移和立方对称，$3T(E_e)=\partial_\beta\log\chi$，结合开链恒等式得 (3)。

这里的归一把各向同性标量响应和无迹响应放在同一尺度。仅有 (1)–(2) 并不决定 (3) 迹项的符号，即使证明其极限为零，仍允许未经归一的负响应累积。

## 有限枚远点的统一费用

(1) 还有不读直径的精细版。写 $G_{ij}=E C_{ij}$，$C_{ij}=s_i\cdot s_j$。在同样的全部有限图上，
$$
 \begin{aligned}
     B_{ij}&\lesssim\min(\chi,B/G_{ij}),\\
     \sup_{\|F\|_\infty\le1,\ \mathrm{supp}F\subset D}
                 |T_{ab}(F)|
       &\le C_m\sum_{i,j\in D}(1+B_{ij}),\qquad |D|\le m .            \tag{8}
 \end{aligned}
$$
每个固定阶的局部密度界也可按第二行的右侧读取。$k_a$ 只须 $C_m$。所有常数一致于各点的间距。

第一行的第二项可把活动复坐标记作 $z_i=s_i^1+\mathrm i s_i^2$，$Z=\sum z_i$。内部正交不变性给
$$
   E\Re(z_i z_j\bar Z^2)=8\chi B_{ij},\qquad
   E\Re(z_i\bar z_j)=2G_{ij}/N.
$$
将两实词相乘，用[两份独立真副本 (1)](duet.md#有限图结论)取同步因子一，期望不小于均值乘积。乘积展开为
$\tfrac12\Re[(z_i^2|z_j|^2+z_j^2|z_i|^2)\bar Z^2]$，两处半径平方都可删去作上界，因为条件角期望非负。得 $B_{ij}G_{ij}\le NB/2$。另一项 $B_{ij}\lesssim\chi$ 由[同号矩 (3)](../../../ising-to-o-n/work/phase-diagram/slot.md)对常场取二阶系数，平移后两端磁化相同。亦可直接用该处的普通四点配对。

证明第二行，先加强 (4) 为对任意两点
$$
             E W_i^a\lesssim\chi,\qquad
             E[W_i^a W_j^b]\lesssim\chi B_{ij}\qquad(a\ne b).
$$
把 $i,j$ 的所有绝对值同时调到大于固定小常数的区域。每根号图的任意二点及任意 $W$ 都不会比原来的小超过固定倍数。事实上按 $\tanh$ 变量展开有限图符号二点，每条相接边在每个正单项式中至多一次。调整后各 $\tanh$ 值至少是原值的一定比例，故分子有下界。分母的偶图多项式是号配分除以各 $\cosh$ 的积，只改这至多十二条边时比值一致有界。各 $W$ 的显式振幅也有反向比例界。最后用这两点上的条件密度与先验可比。如需将 $i,j$ 分别移到任一近邻 $u,v$，可同时在至多四处实现上述好事件，利用号二点的 Griffiths 沿一步键拼接，得 $B_{uv}\asymp B_{ij}$。这给 (4) 在 $D$ 及其外邻居上的精细版。

无迹收缩现在只付 (8) 右侧。(5) 中两个正负号的估计都无额外常数，(6) 只读坐标数目，(7) 及局部核的导数只再读固定阶和局部键数。给出 (8) 及光滑界。

特别地，若沿发散列取到的 $G$ 满足 $G_{ij}\gtrsim (1+|i-j|)^{-2}$，则任一极限 (2) 在至多 $m$ 点上的总变差及任意固定阶密度界至多 $C_m(1+\operatorname{diam} D)^2$（导数常数另读阶数）。在无限体积 $G$ 有严格正统一下界的情形甚至不再读直径。此处先固定格点、送体积，再让格点远离。
