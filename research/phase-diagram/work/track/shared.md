# 两组普通键同步改动的方差

研究推导，待复核。固定 $3\le N<\infty$，有限有界度图，单位球面，[两块作用](cut.md)。允许各边 $\gamma_e\ge\kappa_e\ge0$ 不同，单点项为 $u_i|P_i|^2+h_i\cdot Q_i+t_i X_i$，$u_i\ge0,\ t\le t_i\le1,\ t>0$。作用系数有统一上界，对测试的边要求 $\kappa_e$ 有正底。用 $C_{ij}=s_i\cdot s_j$ 记完整点积。任意实数权有
$$
           \boxed{\qquad
       \operatorname{Var}\sum_e b_e C_e\le C t^{-2/3}\sum_e b_e^2 .
                   \qquad}                                         \tag{1}
$$
常数不读两种键的差、横向场的下界或单点易面的下界。在齐次偶周期上，$M_L=\partial_t p_L$，$p_L$ 为每点压强，$t_i=t$。任一方向或全部方向同时以同速增加 $\gamma,\kappa$ 时，导数记为 $\partial_b$，有
$$
 \boxed{\begin{aligned}
       |\partial_b M_L|&\le C t^{-1/3}\sqrt{\partial_t M_L},\\
       |\partial_b p_L(t)-\partial_b p_L(s)|
              &\le C (t^{1/3}-s^{1/3})^{1/2}
                                      \sqrt{M_L(t)-M_L(s)} ,
                   \qquad 0\le s\le t\le1 .
 \end{aligned}}                                                     \tag{2}
$$
故 $0\le t\le1$ 时体压强在此键方向有连续一阶导数，导数关于该方向局部 $1/5$ Hölder，常数统一。即使 $h_i\ne0$ 也如此。这没有确定第一行导数的符号。

## 新增点上的对角下界

证明沿用[全维高斯长度](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md)。先取测试边的一份匹配 $I$。每边 $i$ 的两端为 $j,k$，取足够小的固定 $a>0$，两组键各扣去 $a^2$，放入标准 $N$ 维高斯 $B_i$，增加
$$
            B_i\cdot H_i,\qquad
            H_i=a(s_j+s_k)+a t e_X .
$$
两端直接场各扣去 $a^2 t$。高斯积分恢复原图，余下的改动仅为常数。给定全部 $x_i=|B_i|^2/2$。在这份定长图，$X,Y,Q$ 都取带半径的值，记 $m=E_x X,\ M_{ij}=E_x(X_i X_j-Y_i Y_j)$，$D=mm^{\mathsf T}-M$。有
$$
            v^{\mathsf T}D v\ge
       c\sum_{i\in I}\mathbf1_{\{1\le x_i\le2\}}M_{ii}v_i^2            \tag{3}
$$
对整张图上的实表 $v$ 成立。

先把各点缩回单位球面，两组普通作用强度均乘以两端半径的积，保持强弱次序。对角比较可以最后作合同变换恢复。再给定全部 $Q$，以帽记条件量。[投影平方 (2)](cost.md#两次分部多留一项)取 $\alpha=0$，允许 $\delta=0$ 和各点各边系数不同，因各项是逐点分部与逐边求导所得。按[补回条件均值 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/lift.md#一补回条件均值的起伏)，$v^{\mathsf T}D v$ 就是该平方右边把 $g$ 改成 $v+g$ 后对 $\psi$ 取下确界，其他项不动。确实多出的交叉项为 $-2E[(v\cdot\widehat m)\mathcal L\psi]$，再用像稠密性。被动场与易面只在原点，故在 $1\le x_i\le2$ 的新增点仍有
$$
         |g_i|^2\le C\left(\|\partial_i w_i\|^2+
                          \sum_{j\sim i}|w_i-w_j|^2\right) .
$$
新增两边两组强度相同，有一致上下界。匹配保证邻点另接的全是原边。故引文[保留半径](../../../ising-to-o-n/work/uniform-phase-diagram/arm/lift.md#二在局部保留半径)的条件圆周对角下界和短边移荷原样适用。最后在星上保留各活动半径至少一半，余方向的配分在这里仍只改固定倍，因该星所接的强度、场和单点势有统一上界。条件圆周分子仍有正系数。得 (3)。其余新增点的长度不影响这个常数。

## 对新增长度分部

固定其余自旋，新增点的积分是普通球面上的线性场 $H_i$。故 $\lambda=N/2$ 的两次径向分部、平方公式和像稠密性均按[高维径向计算](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#一一般半径的平方公式)使用，所需定长矩阵下界正是 (3)。逐个去掉新增点后，记 $\langle\cdot\rangle_-$ 为固定其余长度的删点图，
$$
     H_+=H_{i,X}+\mathrm i H_{i,Y},\qquad
        b_*=\langle H_+\rangle_-,\qquad d_*=\langle H_+^2\rangle_- .
$$
仍有 $d_*\ge c\max(t b_*,b_*^4)$。这是给定 $Q$ 后的圆周同号正性、直接场以及单点整数荷下界再用 Jensen，原端点半径是一。单变量积分中 $|H_i|^2$ 在活动角上的 Fourier 系数非负。估计一次项只用给定其他坐标及 $|X|$ 后 $X$ 的同向铁磁符号耦合，被动场不读符号。因此[单变量估计 (8)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#三一维积分)按 $\lambda$ 版本仍给 $C t^{-2/3}$，由平方公式即得
$$
           \operatorname{Var}\sum_{i\in I} b_i x_i
                       \le C t^{-2/3}\sum_{i\in I} b_i^2 .
$$
给定原自旋，
$$
     E(x_i\mid s)=N/2+a^2(1+C_{jk})+a^2 t(X_j+X_k)+a^2t^2/2 .
$$
原图 $\operatorname{Cov}(X)\preceq E YY^{\mathsf T}$ 由同一投影平方，右边非负且各行乘场表给 $E X_i\le1$。所以线性项贡献的方差至多 $C t\sum b_i^2$。条件 Jensen 后对有界份匹配作三角不等式，证得 (1)。

两种导数作协方差 Cauchy，再沿场积分得 (2)。两份共同键的增量为 $d$ 时，在 $\max(t,|d|^{6/5})$ 处用 (1)，再用 (2) 返回，费用 $C |d|^{1/5}$。体压强存在，有限体积导数一致有界且有上述连续模，故导数也收敛。对同时变动的其余参数，可直接用两侧割线和压强的连续性。单独沿一个格方向增加的结论允许其余两个方向保持其它强弱差。
