# 应力旋度的两种权序

**条件定理，研究推导待复核。** 取[平面混合谱](plane.md)的三维临界自由 XY、W、H、(P) 与四点共形。为便于区分平面和法向，写 $(x,t,y)$ 为三个欧氏坐标，$z=x+it,\ w=x-it$，$y$ 是垂直方向。将下式在 $y=0$ 与归一化双磁腿配对，磁点仍在第一轴 $\pm1$，
$$
      C=\partial_y(\partial_z T_{yz}-\partial_y T_{zz}),
             \qquad T_{zz}=T(e,e),\quad e=(1,-i,0)/2 .
$$
下文也用 $C$ 表所得的混合核。$F$ 仍表 $T_{zz}$ 的核，$T_{yy}$ 类同。则
$$
 \begin{aligned}
  (z-w) C&=-\partial_z T_{yy}-4\partial_w F ,\\
    C&=\partial_z^3\partial_w\left(\frac{L_C(\xi,\eta)}
                            {\sinh\xi\sinh\eta}\right),\\
    L_C(\xi,\eta)&=\sum c^C_{h,k} e^{-a\xi-b\eta},\qquad
       a=h-\tfrac12,\quad b=k-\tfrac12,\quad
       z=\cosh\xi,\qquad w=\cosh\eta .
 \end{aligned}                                                       \tag{1}
$$
为与[两条割线](../pairsector/cut.md)兼容，这里的 $a,b$ 表减去半单位后的两权。只要 $c^C_{h,k}\ne0$，就有
$$
       b\ge1,\qquad B=0\ \Longrightarrow\ b>1 .                     \tag{2}
$$
记 $\lambda_{hk}=b_{h,k}^2,\ N(h)=\sqrt\pi\,\Gamma(h+1/2)/\Gamma(h)$。对 $R(M,N)=\{M\le2h<2M,\ N\le2k<2N\}$，有
$$
     \boxed{\quad
      \sum_{R(M,N)}
        \frac{|c^C_{h,k}|^2}{\lambda_{hk}N(h)N(k)}
       \ \lesssim\,
       \begin{cases}
               (N/M)^3,&M\ge N\ge1,\\
               M/N,&N>M\ge1 .
       \end{cases}
          \quad}                                                     \tag{3}
$$
在第一种权序中，平方根的幂为 $3/2$。两向均保留[平面 Gram 总平方和界](plane.md#带迹端的费用)。

## 守恒和一侧起始频率

给定第二轴上的半径 $t>0$，记 $A=T_{xx}$、$J=T_{xt}$、$H=T_{tt}$、$D_0=T_{yy}$，均指与归一双磁腿的配对。由绕第一轴的旋转及镜像，
$$
 \begin{aligned}
       \partial_y T_{yz}&=(J-i(H-D_0))/(2t),\\
       \partial_y^2 T_{zz}&=\partial_t F/t+
                                     (iJ+H-D_0)/(2t^2),\\
       \partial_x A+\partial_t J&=-J/t,\qquad
       \partial_x J+\partial_t H=-(H-D_0)/t .
 \end{aligned}
$$
末行用[应力守恒](../separated/sensor-ward.md)。代入 $F=(A-2iJ-H)/4$，得 (1) 首行，另一侧用反射，外部复域用解析延拓。

$C$ 的维数五，平面转动权同 $T_{zz}$，故两平面权为 $(7/2,3/2)$。具体地，取 $\epsilon_{xty}=1$ 的三维交错符号，
$$
 \begin{aligned}
         R_{ij}&=\epsilon_{ikl}\partial_k T_{lj},\\
         R(e,e)&=i(\partial_z T_{yz}-\partial_y T_{zz}),\qquad
         C=-i\partial_y R(e,e).
 \end{aligned}                                                       \tag{4}
$$
$T$ 的纯迹在此收缩中消失。$C$ 在第一坐标反射合并共轭下保持。将[平面换图 (4)–(9)](plane.md#带迹端的费用)的插入 $X$ 取为它，原证明中的两端配对可对归一化的 $T$ 作位置差商。其 Gram 所需的导数由[联合分离核](../stress/trace.md#取常数项的近似)给出。原证明关于 $J_{a,h}$ 的导数计算对 $a-1/2$ 为任一非负整数成立，此处对两因子分别作三次及一次负导数，得到 (1) 的后两行和总平方和界。$T_{yy}$ 两权均为 $3/2$，同样有该表示，只是改为 $\partial_z\partial_w$。其系数及 (1) 中的系数均满足[二幂块的上盖 (2)](plane.md#一个混合核)。

现在固定 $z>1$，使用 $w>1$ 上的 (1) 首行。在无穷远附近把各项按 $w$ 的负幂展开。右侧全从 $w^{-2}$ 起算，$B=0$ 时没有 $w^{-2}$ 项，因[平面最低权的下界](plane.md#只对两条磁腿用反演)此时两权都严格大于 $1/2$。左侧每个 $b$ 在 $-w C$ 中从 $w^{-1-b}$ 起算，领先系数是
$$
         2^{-b}(1+b)\partial_z^3
                  \sum_h c^C_{h,k} e^{-a\xi}/\sinh\xi .
$$
其余项全多至少一幂。上述级数在每个固定 $z>1$、充分大的 $w$ 上绝对收敛。事实上用
$e^{-\eta}=w^{-1}/(1+\sqrt{1-w^{-2}})$ 展开，在 $|w^{-1}|$ 足够小的固定圆盘内，抽出 $w^{-b}$ 后的解析因子至多随 $b$ 指数增长，再以充分大的 $w$ 吸收即可。

于是可对 $\log w$ 作 Laplace 唯一性，逐个读出指数小于二的系数，无需对 $b$ 先设共同间隙。每个 $b<1$ 的所写领先系数为零。对全部 $z>1$ 均如此，求和函数在 $z\to\infty$ 趋零，故该函数本身为零。再对 $\xi$ 用唯一性得这些 $c^C_{h,k}$ 全为零。若 $B=0$，在消去 $b=0$ 后指数二也只有 $b=1$ 的同一领先系数，故可一并消去。这证明 (2)。

## 为什么第二次导数还保留螺旋度差

采用[固定物理动量](helicity.md#同一份物理谱)的证明，令 $Y_*$ 是所测块中任意平面初级的复线性组合。先设 $M\ge J_1 N$，$J_1$ 充分大。把开锥内一点变换到静止系，记此时的能量为 $\mu$。在每组三维初级上，$Y_*$ 都有[多项式表示 (6)](helicity.md#从接近最高的频率到多项式)。其相位基点为 $n(0)=2i e$ 所变到的零向量，归一后记为 $n(\varphi_0)$。这可由 $x,y$ 平面一轴改称 $t$ 后，$e$ 按正转角 $\theta$ 变为 $e^{i\theta}e$ 看出。平面初级的位相为 $e^{i(h-k)\theta}$，对应的高频端与 $e$ 使用同一支。

(4) 中最外面的 $\partial_y$ 在固定动量上只是一个共同乘子，允许为零。对 $R$ 使用张量协变。其在静止系上只有作用在 $T$ 上的时间导数非零，因此
$$
           R(n(\varphi),n(\varphi))
            \ \propto\ \mu\,\partial_\varphi
                                  T(n(\varphi),n(\varphi)).
$$
这是因为 $\epsilon_{ikl} n_i(\varphi)$ 在 $k=x$ 处给出 $-n'(\varphi)$ 的第 $l$ 分量。故 $C$ 在此静止系中为上式 $\varphi=\varphi_0$ 处读数乘共同标量。这个标量含 Lorentz 变换的两份零向量倍率。

在任一三维初级家族的归一正交分量上，$T(n(\varphi),n(\varphi))$ 的投影坐标为 $\gamma_s e^{is\varphi}$，$|s|\le2$，且 $\gamma_{-s}=\gamma_s$。确实静止系空间转动给出所写位相，关于 $\varphi=0$ 的空间反射交换 $s,-s$。用[静止系权重 (5)](helicity.md#在静止系计算权重)中令 $O(\theta)$ 的分量为正数乘 $e^{is\theta}$ 的基，反射的交换不带额外号。$T$ 和这些初级同为普通张量。故在 $C$ 的投影上，$\gamma_s$ 被乘以 $is$ 和共同常数。与 $Y_*$ 配对时位相相消，第 $s$ 及 $-s$ 分量只读
$$
                        \sqrt{w_s}\,(p(s)-p(-s)).
$$
按[中心微分 (2)](mesh.md#低次多项式的中心微分)，其模平方在 $s=1,2$ 时至多为本家族 $Y_*$ 范数平方的 $C_0(N/j)^3$ 倍。$j\gtrsim M$，各家族彼此正交，故在整个固定动量上有
$$
             |(C,Y_*)|^2
                     \lesssim (N/M)^3(C,C)(Y_*,Y_*) .
$$
每个 Gram 密度均用实际微分后的向量，故无需除去可能为零的共同乘子。

如[回到平面](helicity.md#回到平面)，先积分垂直动量，再用平面 Gram 的 Schur 补，给出 (3) 第一行。另一权序的高频端使用 $n(\pi)$ 的像，不保证同一相位，但仍只涉及 $|s|\le2$。直接用[中心取值 (1)](mesh.md#螺旋度的多种采样步长)的证明即得第二行。两权相近时用总平方和界。
