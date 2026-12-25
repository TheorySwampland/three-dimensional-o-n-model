# 任意固定组边的相位扰动和绝对净流

**研究推导，待复核。** 把[至多两条边](../erosion/phase.md)的结论推广到任意多条边组成的一个组，常数随组的总耦合增长。在[奇数定向矩](odd.md)中，角荷的极化后要反复增加整数荷。这里改动的是相位，取遍一个紧群就能吸收所有倍角，因而不再有小热响应的对数损失。

## 结论

沿用[相位和噪声的记号](../erosion/phase.md#有限图上的相位)。有限连通铁磁 XY 图，$0<J_e\le J_*$，$p$ 为任意总和零的整数荷。允许任意已有的相关中心高斯相位及对称 Poisson 跳。写 $n$ 为一份物理净流，$G=Z_p/Z_0$，以及
$$
     \rho_b(v)=\langle \cos(v\cdot n)\rangle_b,
       \quad R(v)=\rho_0(v)-\rho_p(v),
       \quad Q_e=J_e\partial_{J_e}\log G .
$$
取边集 $B$，$J_B=\sum_{e\in B}J_e$。$v$ 为支撑在 $B$ 上的实相位，$|v_e|$ 均取模 $2\pi$ 后的最小绝对值，$a$ 为支撑在 $B$ 上的实表。对 $0<s\le1$ 有
$$
 \boxed{\begin{aligned}
      0\le R(v)&\le C e^{8J_B}
                         \left(\sum_{e\in B}\sqrt{|v_e|Q_e}\right)^2,\\
      0\le A_s(a)&:=\langle |a\cdot n|^s\rangle_p-
                           \langle |a\cdot n|^s\rangle_0
         \le C e^{8J_B}
                   \left(\sum_{e\in B}\sqrt{|a_e|^sQ_e}\right)^2 .
 \end{aligned}}                                                     \tag{1}
$$
$C$ 只依赖 $J_*$，与组中边的间距、$p$ 及其它噪声无关。特别地，若 $|B|\le k$，两种右端分别至多为 $C_k\sum_e |v_e|Q_e$ 与 $C_k\sum_e |a_e|^s Q_e$。

## 归一化的极化

任一支撑于 $B$ 的相位满足
$$
                  e^{-2J_B}\le\rho_0(v)\le1 .
$$
事实上 $\rho_0(v)$ 是在已有噪声上再平移 $v$ 后的角配分比，按每个角和每个噪声样本比较即可。利用此分母，记
$$
                      r(v)=R(v)/\rho_0(v).
$$
对任意两张相位表 $u,w$ 有精确比较
$$
 \boxed{\qquad
    |r(u+w)-r(u-w)|
      \le\frac{\sqrt{R(2u)R(2w)}}{\rho_0(u+w)\rho_0(u-w)} .
         \qquad}                                                    \tag{2}
$$

为证，取净流 $n,m$ 独立，散度分别为 $p,0$。写 $A=n+m$、$D=n-m$。在同时反向每份表时需注意散度 $p$，这里只对真空表 $m$ 用反向对称。由[共同记录的平方展开](../erosion/phase.md#两列定向和共同记录)，
$$
     K(u,w)=2\mathbb E[\sin(u\cdot A)\sin(w\cdot D)]
$$
关于 $u,w$ 是实正半定核。具体地，给定合并重数与 Poisson 次数后，两列定向各自乘同一个实函数 $\psi_l$，分别插入 $\sin(u\cdot A)$ 和 $\sin(w\cdot D)$，再对各自定向求和，得到同一向量的两个坐标的乘积。$\psi_l$ 本身可以有负值，不需另作概率解释。于是
$$
 \begin{aligned}
 K(u,w)&=\rho_p(u-w)\rho_0(u+w)-\rho_p(u+w)\rho_0(u-w),\\
 K(u,u)&=R(2u).
 \end{aligned}
$$
前式也可直接用正弦乘积化和差。故由 Cauchy 得到 (2)。

## 在同一组内取上确界

令 $M=\sup_{\operatorname{supp} v\subseteq B}r(v)$，由配分比下界可知 $M<\infty$。把 $v$ 逐坐标从零加到目标值。某一步从 $z$ 加到 $z+v_e\mathbf e$，其中 $\mathbf e$ 是该边的坐标向量。对 (2) 取
$$
             u=z+v_e\mathbf e/2,\qquad w=v_e\mathbf e/2 .
$$
此时 $2u$ 仍支撑在 $B$ 上，故 $R(2u)\le M$。由[单边相位估计 (2)](../erosion/phase.md#有限图上的相位)，
$R(2w)\le C |v_e| Q_e$。从 $r(0)=0$ 开始相加，先得
$$
               M\le C e^{4J_B}\sqrt M\sum_{e\in B}\sqrt{Q_e}.
$$
要保留每个角度大小，可直接把 $M$ 改为
$$
         M_1=\sup_{v}\frac{r(v)}
                  {(\sum_e\sqrt{|v_e|Q_e})^2}.
$$
分母为零时分子也为零，因沿 $Q_e=0$ 的坐标移动时由 (2) 可知 $r$ 不变。可以删掉这些坐标。剩下的坐标上，$r$ 是原点附近二阶消失的解析函数，故 $M_1$ 有限。取上确界时仍只用 $B$。由于 $2u$ 的每个坐标模长至多为 $2|v_e|$，即有 $\sqrt{R(2u)}\le\sqrt{2 M_1}\sum_e\sqrt{|v_e|Q_e}$。沿同样的步骤相加并除以分母，得到 $M_1\le C e^{4J_B}\sqrt{M_1}$，证得 (1) 第一式。这一论证还允许不同坐标有不同的大小量级。

## 绝对净流

令 $0<s\le1$。取 $c_s>0$ 使
$$
        |d|^s=c_s\int_{\mathbb R}
                       (1-\cos(td))\frac{dt}{|t|^{1+s}}
$$
对实数 $d$ 成立。写 $d\nu_s=c_s |t|^{-1-s}dt$，则
$$
           A_s(a)=\int R(ta)\,d\nu_s(t).
$$
各份绝对矩有限，可分别用非负积分。不能在 $s=1$ 时直接积分第一式的上界。对单边及 $s=1$ 用[单边绝对净流 (3)](../erosion/phase.md#有限图上的相位)，得 $A_1(\mathbf e)\le C Q_e$。若 $s<1$，用整数净流的另一表示
$$
       |m|^s=d_s\int_0^\infty(1-e^{-t|m|})\,t^{-1-s}dt .
$$
其中 $d_s>0$ 由 $m=1$ 决定。$e^{-t|m|}$ 是圆周 Poisson 核
$$
             P_t(z)=\frac{1-e^{-2t}}{1-2e^{-t}\cos z+e^{-2t}}
$$
的第 $m$ 个 Fourier 系数。由 $P_t(z)\le C\min(t,1)/(1-\cos z)$ 及 $R\ge0$，有
$$
    \int_{-\pi}^\pi R(z\mathbf e)P_t(z)\frac{dz}{2\pi}
        \le C\min(t,1) A_1(\mathbf e).
$$
这里用了[整数绝对值的积分](../erosion/phase.md#在幂级数权下求和)。因 $\min(t,1)\le C(1-e^{-t})$，所以 $A_s(\mathbf e)\le C Q_e$，常数对 $0<s\le1$ 一致。

设 $H(a)=\int r(ta)\,d\nu_s(t)$，则 $A_s(a)\le H(a)\le e^{2J_B} A_s(a)$。$H$ 连续且为 $s$ 次齐次，在 $Q_e=0$ 的坐标上不变。记 $M_s$ 为 $H(a)/(\sum_e\sqrt{|a_e|^s Q_e})^2$ 的上确界。去掉 $Q_e=0$ 的坐标后，用齐次性可取紧集，故 $M_s<\infty$。仍逐坐标从零加到 $a$，写相邻两步的中点为 $u$，半差为 $w=a_e\mathbf e/2$。将 (2) 用于 $tu,tw$，对 $\nu_s$ 作 Cauchy 得
$$
 \begin{aligned}
   |H(u+w)-H(u-w)|
      &\le e^{4J_B}\sqrt{A_s(2u) A_s(2w)}\\
      &\le C e^{4J_B}\sqrt{M_s}
           \left(\sum_f\sqrt{|a_f|^s Q_f}\right)
                          \sqrt{|a_e|^s Q_e}.
 \end{aligned}
$$
相加并取上确界即得 (1) 第二式。

## 允许同时开启多个组

组的大小均至多 $k$，组之间可重叠。给原流权再乘
$$
      \exp\left\{\sum_g t_g(\cos(v_g\cdot n)-1)
                       -\sum_j u_j|a_j\cdot n|^{s_j}\right\},
 \qquad t_g,u_j\ge0,\quad 0<s_j\le1.
$$
后面的因子可由上面的实线积分逼近成相位跳，故两式 (1) 均仍成立。令
$$
       J'_e=J_e\exp\left[-C_k\left(
             \sum_g t_g |(v_g)_e|+
                    \sum_j u_j |(a_j)_e|^{s_j}\right)\right].
$$
将增加各强度与从 $J'$ 到 $J$ 的对数改边同时匀速进行，利用 (1) 得
$$
        G_{J',0}(p)\le G_{J,\mathrm{new}}(p)\le G_{J,0}(p).
$$
这里 $0$ 表示只保留此前已有的噪声。在假设中间开温带内，允许各格边上的括号充分小，组的个数和相互距离则不限。特别可以同时用任意固定大小的[成组反号](../erosion/group.md)，取 $v_g=\pi\mathbf 1_g$ 即可。若让一个组本身覆盖整张大截面，(1) 中的指数常数尚不能给出有效的面下界。
