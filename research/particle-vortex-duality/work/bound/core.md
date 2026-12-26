# 同荷两种间隔消去点核与物理恒源平台

**研究推导，待复核。** 接[大点荷的定层极限](macroscopic.md#结论)和[物理自由能的共同主项](../insertion/burden.md#结论)。用原 GG 共同处方，固定 $e,\kappa,d$，格距 $\epsilon=d5^{-N}$，实质量增量 $t_N$ 在固定紧段，$C=e^2/(4\pi^2)$。以 $A_N,G_N=A_N^*$ 为该层物理单位的三向磁密度自由能和恒源压强增量，略去质量变量。取二者局部一致趋于 $A,G$ 的任一共同子列。设
$$
    K_N=\{G_N=0\},\quad K=\{G=0\},\qquad
    \sigma_J(w)=\sup_{h\in J}h\cdot w .
$$
各零集有统一半径界，且均闭、凸、含零并有立方反号置换对称。以下 $w$ 是任一 Euclidean 单位向量。用大尺度 $L$，在**固定层**放置整数荷 $\pm b_L$，$b_L/L^2\to1$，位置为 $0$ 和最接近 $LTw/\epsilon$ 的格点。$z_{N,L}(T,w)$ 是此点对的裸配分比，每张表先取任一无偏热力学聚点。

## 结论

固定 $T_0>20$，对 $T\ge T_0$，设
$$
    U_N(T,w)=\lim_{L\to\infty}
         -L^{-3}\log\frac{z_{N,L}(T,w)}{z_{N,L}(T_0,w)} .
$$
两处使用相同的 $b_L$。内极限存在。则
$$
 \boxed{\quad
   \lim_{T\to\infty}\limsup_N\frac{U_N(T,w)}{T}
      =\lim_{T\to\infty}\liminf_N\frac{U_N(T,w)}{T}
      =\sigma_K(w),\qquad
   \lim_{T\to\infty}\frac{U_N(T,w)}{T}
      =\sigma_{K_N}(w)\ \ (N\text{ 固定}).
       \quad}                                                      \tag{1}
$$
第一组结论关于 $w$ 一致。设 $T_N\to\infty$，若
$$
                     T_N^2\sup_{h\in K}G_N(h)\to0 ,
$$
则还可联合读取 $U_N(T_N,w)/T_N\to\sigma_K(w)$。由局部一致收敛，这类缓慢增加的间距总能选到。

所以物理恒源零集是否在去格距时扩大，可由一份指定的大点荷比值的两次极限交换来判定。若 $K_N$ 沿所取子列有 Hausdorff 极限 $J$，则 $J\subset K$，在全部方向交换两序的充要条件正是 $J=K$。该页的 $L$ 极限始终先于格距极限，不涉及先在连续理论固定一个整数荷再放大荷量。

## 物理单位的变分问题

写 $R_N(a)=A_N(a)-|a|^2/(2C)$。按[物理自由能 (2)、(3)](../insertion/burden.md#结论)，有共同常数 $D$，对每个 $\theta>0$ 又有共同 $D_\theta$，使
$$
   0\le R_N(a)\le\theta |a|^2+D_\theta,\qquad
             A_N(a)\le D(|a|+|a|^2),\quad
             0\le G_N(h)\le C|h|^2/2 .                            \tag{2}
$$
固定 $N$ 时 $R_N$ 还有依赖层的全域界和 Lipschitz 常数。置
$$
 \begin{aligned}
   g_0(x)&=x/(4\pi|x|^3),\qquad
   g_T(x)=g_0(x)-g_0(x-Tw),\\
   E_N(T,w)&=\min_{\substack{v\in L^2\\\operatorname{div}v=0}}
       \int\left(\frac{|v|^2}{2C}+R_N(g_T+v)\right) .
 \end{aligned}
$$
在[定层公式](macroscopic.md#两个直接结论)中把长度变量换成 $L/\epsilon$，点荷除以该长度的平方后极限为 $\pm\epsilon^2$。密度相应乘 $\epsilon^2$，格步 $c=C\epsilon$，自由能除以 $\epsilon^3$。逐点自能在比值中精确抵消，故
$$
       U_N(T,w)=E_N(T,w)-E_N(T_0,w)
                    -\frac1{4\pi C}\left(\frac1T-\frac1{T_0}\right).
                                                                    \tag{3}
$$
(2) 没有给 $R_N(g_0)$ 在原点附近的一致可积性。以下局部最小值不需要随 $N$ 有界。

## 单位球上的带权估计

在单位球 $B$ 内对有界场 $a$ 记
$$
   F_N(a)=\min_{\substack{v\in L^2(B)\\
                          \operatorname{div}v=0\ {\rm in}\ B}}
             \int_B \left(\frac{|v-a|^2}{2C}+R_N(g_0+v)\right),
                    \qquad e_N=F_N(0).
$$
这里只在开球内检验散度，未指定法向边界值。被积函数对 $v$ 凸，因平方项恰与 $R_N$ 的二次减除相消。每个 $N$ 的有界余项和强制平方项给出极小值。对 $\|a\|_\infty\le 1$，任一极小元 $v$ 都满足
$$
       \boxed{\qquad
         \||x|v\|_{L^2(B)}+\|v\|_{L^1(B)}
                  +|F_N(a)-e_N|\le C_0 ,
           \qquad}                                                \tag{4}
$$
常数与 $N$ 无关。反号点把 $g_0$ 换成 $-g_0$ 的结论相同。

先由 (2) 给出余项的局部斜率界。对每个 $\eta>0$，
$$
 |R_N(z+h)-R_N(z)|
      \le \left(C_\eta+\eta(|z|+|h|)\right)|h| .                    \tag{5}
$$
事实上对 $\xi\in\partial A_N(z)$ 和单位向量 $l$，
$$
   (\xi-z/C)\cdot l
         \le s/(2C)+\big(\theta(|z|+s)^2+D_\theta\big)/s .
$$
取 $s=\delta(1+|z|)$，先定小 $\delta$，再定小 $\theta$，得任意小的线性系数。沿线段积分即得 (5)。

令 $r=|x|$，解球内零边值方程
$$
           \Delta\psi=2x\cdot v,\qquad W=r^2 v-\nabla\psi .
$$
则 $\operatorname{div}W=0$ 于 $B$，而且
$$
          (v,W)=\|rv\|_2^2,\qquad
                  \|W/r\|_2\le C_1\|rv\|_2 .                     \tag{6}
$$
第一式因 $\psi\in H^1_0$。第二式只需 $\|\nabla\psi/r\|_2\le C\|\Delta\psi\|_2$。给出细节。对光滑零边值解，在球内分部积分有
$\int[(\Delta\psi)^2-|\nabla^2\psi|^2]=2\int_{\partial B}|\partial_n\psi|^2$，
因为球面上 $\Delta\psi=\partial_{nn}\psi+2\partial_n\psi$。另由 Poincaré 得 $\|\nabla\psi\|_2\le C\|\Delta\psi\|_2$。在半径 $1/2$ 内对 $\nabla\psi$ 乘紧支截断后用三维 Hardy 不等式，后者对 $u\in C_c^\infty$ 由 $\operatorname{div}(x/r^2)=1/r^2$ 分部积分即得 $\|u/r\|_2\le2\|\nabla u\|_2$。外带直接用 $1/r\le2$。以光滑右端逼近 $L^2$ 右端得所需界。

在极小值中试 $v-s W$，用 (5) 和 (6)，除以 $s>0$ 后令 $s\downarrow0$，得
$$
       \|rv\|_2^2/C\le C'_\eta\|rv\|_2
                         +\eta C_1(\|rg_0\|_2+\|rv\|_2)\|rv\|_2 .
$$
这里 $rg_0\in L^2$，$\|a\|_\infty\le1$ 的项已并入第一项。取小 $\eta$ 吸收得均匀界。因 $r^{-1}\in L^2(B)$，亦得 $L^1$ 界。将 $a,0$ 两种极小元交叉试入另一式，差只涉及与 $a$ 的配对及其平方，故得 (4)。

还可让 $F_N(0)$ 的试验场在球壁附近恒为零，至多多付共同常数。取光滑截断在 $r\le1/2$ 为一、$r\ge3/4$ 为零。乘上它后散度支在环带、总和零、$L^2$ 由 (4) 控制。用[有限个相交盒的散度原函数](../insertion/induction.md#有限代价场的逼近)在 $1/3<r<5/6$ 消去此散度，修正的 $L^2$ 有界。该构造由有限次积分和均值消去组成，适用于 $L^2$，只需先光滑逼近或直接用分布读取。该带内 $g_0$ 有界，由 (2) 只多付常数。

## 远端的两面估计

对 $J=K$ 或 $K_N$，$\rho>0$ 固定，下面证明
$$
 \boxed{\quad
     T\sigma_J(w)-D_1-D_1 T^3\sup_{h\in J}G_N(h)
        \ \le\ E_N(T,w)-2e_N\
        \le\ T A_N(\rho w)/\rho+D_\rho .
       \quad}                                                       \tag{7}
$$
常数可独立于层、方向和 $T\ge T_0$。两个单位球分别以 $0,Tw$ 为中心，球外记作 $D_T$。写 $u=g_T+v$。在每个球内，另一端的场 $a$ 光滑、散度零且模至多一，改变量为 $v+a$ 正好落入 (4) 中的 $F_N(a)$。因此球内两项合计至少 $2e_N-C_2$。

**下界。** 取 $h\in J$ 使 $h\cdot w=\sigma_J(w)$。需要 $\varphi$ 光滑紧支，梯度属于 $J$，在各点半径二内为常数，
$$
       \varphi(Tw)-\varphi(0)\ge T\sigma_J(w)-C_3,\qquad
                   |\operatorname{supp}\varphi|\le C_3 T^3 .
$$
若 $J=\{0\}$ 取零。否则选两点半径三内的常数为零和
$(T\sigma_J(w)-6\sup_{a\in J}|a|)_+$，在半径 $C_4 T$ 球外指定零。因立方对称，$\sigma_J$ 最大和最小单位方向值之比有绝对上界。事实上将最大长度向量反号平均并置换，得到长度至少最大值除以 $\sqrt3$ 的三轴线段，它们的凸包包含半径最大值除以三的球。故 $C_4$ 可统一选取使指定值满足 $\sigma_J$ 差界。按[稀释下界的延拓](dilute.md#稀释下界)后用半径小于一的非负核卷积，得到所需函数。

球外有精确恒等式
$$
           |v|^2/(2C)+R_N(u)=A_N(u)-g_T\cdot u/C+|g_T|^2/(2C).
$$
取 $a_T$ 为 $g_T$ 的标量势，即 $g_T=\nabla a_T$，把该势在两点半径一内截为零，在半径二外不变，记为 $\widetilde a_T$。在 $D_T$ 用
$$
             H=\nabla\varphi+(g_T-\nabla\widetilde a_T)/C
$$
作 $A_N$ 的对偶测试。第二项只在两固定环带非零且有界，故 $\int_{D_T}G_N(H)\le C_5+C_5T^3\sup_J G_N$。剩下与 $u$ 的配对为
$$
       \int_{D_T}(\nabla\varphi-\nabla\widetilde a_T/C)\cdot u
                 =\varphi(Tw)-\varphi(0).
$$
这里使用全空间的 $\operatorname{div}u=\delta_0-\delta_{Tw}$，两梯度在两球内为零。势的无穷远截断由 $u\in L^2(D_T)$ 和 $|\widetilde a_T(x)|=O(1/|x|)$ 的尾直接消去。得 (7) 下界。

**上界。** 设坐标 $x=s w+y$，$y\perp w$，取半径 $(\pi\rho)^{-1/2}$ 的横向圆盘。在柱中放 $u=\rho w$，沿轴乘一光滑帽，在 $[5,T-5]$ 恒一，$[4,T-4]$ 以外为零。两端的散度分别积分为 $1,-1$，盘侧径向跳跃没有散度。另在两点分别放自己的带号 Coulomb 场，乘径向截断，半径二内为一，半径三外为零。每端截断产生的额外散度与本端柱帽散度相加后积分为零。其支撑在本端单位球外的有界连通区域，用上节的有限盒积分在该区补一份散度修正。可选左右两区互离，例如左侧取 $s<7$，右侧取 $T-s<7$，直径只依赖 $\rho$。修正的 $L^2$ 只依赖 $\rho$。于是整份 $u$ 有所需散度，近两点恰为各自的带号 Coulomb 场。

再在两单位球内分别加上 (4) 末段的紧支闭场，第二份反号。令 $v=u-g_T$，已是全域 $L^2$ 闭场。在两球内，另一端的场只改了平方项，按 (4) 的 $L^1$ 界只多付常数。外部的 $\int A_N(u)$ 至多为 $T A_N(\rho w)/\rho+C_\rho$，因各端部只用 (2)，且所有修改均在轴向固定宽度内。$\int_{D_T}|g_T|^2$ 有一致上界，交叉项在两端由 $L^2$ 支付，柱内用
$\sup_y |g_T(s w+y)|\le C(s^{-2}+(T-s)^{-2})$
和每层横截面 $\int|u|=1$。得 (7) 的另一边。

## 消去未知的点核

在 (7) 取 $T=T_0$、$J=K_N$、$\rho=1$，知 $E_N(T_0,w)-2e_N$ 一致有界。回到 (3)，两份 $e_N$ 全部消去。对 $J=K$，先在任一固定 $T$ 送 $N$，$\sup_K G_N\to0$。其后除以 $T$ 送 $T\to\infty$，上界至多 $A(\rho w)/\rho$，令 $\rho\downarrow0$ 得 $\sigma_K(w)$。这里凸函数方向商连续，并在单位球上单调趋向连续函数，故收敛一致。同理得到所写联合版本。对每个固定 $N$ 直接取 $J=K_N$ 得 (1) 末式。

沿任一 Hausdorff 收敛的子列，零集支撑函数一致收敛，反向亦然，由闭凸集的分离超平面即可。因此 (1) 给出开头所述判据。特别在轴向，由[定层大荷公式](../current/chemical.md#两个热端点和全部中间态)，(1) 的第二个次序即先在各层取大荷每单位的最小物理能量后送格距。第一序则测量极限恒源压强的真正平台宽度。尚未证明这两者相等，也未将其认作连续单位单极的谱底。
