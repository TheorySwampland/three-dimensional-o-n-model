# 两份有序质量下带荷一阶差的奇部分

**研究推导，待复核。** 对原 GG 令质量平方增量 $t_1\ge t_0$，先取[共同原格及有序选数](../current/unique.md#真实磁通倾斜的质量序)，点表里每枚单位腿乘同一个正数，任取共同位置、磁通测试的伸缩。记真实未归一点配分为 $B_j(q)$，其包含点间 Maxwell 权，真空值为一。记
$$
 I_j(q;f)=B_j(q)\, E_{j,q}Y(f),\qquad
             V_j(f)=E_{j,0}Y(f)^2 .
$$
令 $q_x=\sum b_i\delta_{x_i}$，零和，$b_i=\pm1$。$x_i$ 在闭包互离的有界小盒内变化，记积盒为 $K$。

## 换表式

对任意实有界 $a(x)$ 及实磁通窗 $f$，
$$
 \begin{aligned}
 &\left|\int_K a(x)\,[ B_0(q_x)I_1(q_x;f)-B_1(q_x)I_0(q_x;f)]dx\right|^2\\
 &\qquad\le [V_1(f)-V_0(f)]\int_{K^2} a(x)a(y)\,\mathcal G(x,y)\,dx\,dy,\\
 &\mathcal G(x,y)=\tfrac12\left\{
       B_1(q_x+q_y)B_0(q_x-q_y)-B_0(q_x+q_y) B_1(q_x-q_y)
                                  \right\}.                         \tag{1}
 \end{aligned}
$$
积核 $\mathcal G$ 半正定。各因子的点数按标记计算，去格距后忽略重合的零测集。右端与[带荷相位交换](../current/swap.md#奇函数的零范数)相比保留了**纯点损失**。

用[异质量双副本 (1)](../gauge/pair.md#两个核)的第一核 $K$，面场和差为 $S,D$。磁通读数为面场的实线性型 $\ell$。沿[整数面串的平移](../convex/chargepair.md#有限格恒等式)，取
$$
     F_q(X)=\exp[-(v_q,X)-\|v_q\|^2],\qquad
     F_q^-=(F_q-F_{-q})/2,
$$
两串取相反方向。先按完整扣除 Maxwell 的 $H_j$ 记，则
$$
 \begin{aligned}
    K(F_q,F_r)&=H_1(q+r)H_0(q-r),\\
    K(F_q^-,\ell)&=H_1(q)H_0(q)
                                  [E_{1,q}Y(f)-E_{0,q}Y(f)],\\
    K(\ell,\ell)&=V_1(f)-V_0(f).
 \end{aligned}
$$
第二式因为同号串平移两份面场，差不变，反号荷则反转磁通。令 $F_q^-$ 乘从 $H_1(q)H_0(q)$ 到 $B_1(q)B_0(q)$ 的确定换算因子。两端同时乘时，二次 Coulomb 项按平行四边形等式相加，腿数和定标也恰相同。于是两奇部相配给 $\mathcal G$。取积分后作 Cauchy 即得 (1)。

在固定观察长度上去格距时，两个乘积均由[单位荷空间平均 (3)](../convex/chargepair.md#单位荷的空间平均)的可积幂支配。换回点间 Maxwell 的乘积只付 $x$、$y$ 各自内部的指数，其腿间有正距，允许常数依赖这一长度。故可先对连续权 $a$ 通过极限，再按有界逼近取任意有界可测权。两种物理质量可在固定实紧段内，由[实紧段合并连续性](../current/unique.md#结论)采用同一碰撞界。

## 取红外极限

用[同列设置](heatbridge.md#同列设置)的临界 GG 为 $1$，温变 GG 为 $0$，即 $t_1=t_L^*$ 和 $t_0=t_L^*-\lambda_L\tau$。设基线满足[两份角的输入](twin.md#输入)，或更直接地，对每个 $K$，
$$
        B_1(q_x+q_y)B_1(q_x-q_y)
                  \quad\text{在 }K^2\text{ 随 }L\text{ 一致可积}.    \tag{2}
$$
这里只用 $q_x$ 为一对正负荷。对 (2) 可只要求靠近对应的交叉对角的积分一致趋零，在其它部分用分离收敛。确实[两份角的平方积分及小对角界](twin.md#结论)由 Cauchy 给 (2)，两质量乘积分别受 (2) 的同一被积函数控制。若两边基线及升温的**二点和四点纯核**各自匹配，则任一互离联合聚点满足 (1)，右端的 $\mathcal G$ 恰由 **XY 两个温度的四点**计算。

## 升温一对端点的代价

在上节条件下，取已经联合聚点的两份律，用 $0<r\le1$ 的局部单位
$$
   Y_r(f)=Y(r^{-1}f(\cdot/r)),\qquad
   Z_r(x)=r^\Delta Z(rx),
$$
$Z$ 为相应模型的单位荷腿。所有读数加下标 $r$ 表这一变换。临界混合读数已经由[临界匹配](fourpoint.md#一个数)等于 XY。令
$$
          U(r;f)=V_{1,r}(f)-V_{0,r}(f)\ge0 .
$$
对固定光滑 $f$ 以及有界域内有符号的积窗权或任意有界权 $b(x_+,x_-)$，只要求 $|x_+-x_-|\ge c\delta$，$0<\delta<1$。有
$$
 \boxed{\quad
   \left|\int b(x)\,[I_{0,r}(q_x;f)-I_{1,r}(q_x;f)]\,dx\right|
        \le C_f\|b\|_\infty\delta^{-K}
                           \big(r^p+r^{p/2}\sqrt{U(r;f)}\big).
       \quad}                                                       \tag{3}
$$
$p>1$ 取[固定腿误差 (2)](fixedleg.md#结论)，用 $\sigma<3/4$；$K$ 是固定有限数。

先将支撑分到 $O(\delta^{-6})$ 只两端互离的积盒，每盒两腿相距至少 $c'\delta$。取 $a=b/B_{1,r}(q_x)$。临界单位二点为 $|x_+-x_-|^{-2\Delta}$，故 $a$ 有共同上界。由纯点的温差和临界单流三点的[显式公式 (3)](../current/harmonic.md#结论)，把 (1) 左端积分改为 (3) 只需另付 $C_f\|b\|_\infty\delta^{-K}r^p$。公式中两个一阶奇性均在三维可积，只要对另一腿固定间隔取有界上盖。

对 (1) 右边，先在两项间加减
$B_{1,r}(q_x+q_y)B_{1,r}(q_x-q_y)$。任一四点差由[固定腿误差](fixedleg.md#结论)付 $r^p$ 乘最近距离幂，另一因子只需临界时的同一距离幂。后者由[逐腿一臂上盖](../thermal/warmwire.md#逐点联合读数与消端上界)。遂有
$$
      |\mathcal G_r(x,y)|\le
         C\delta^{-K'}r^p
               \prod_{i=+,-}(1\wedge |x_i-y_i|)^{-4\sigma}.
$$
因 $4\sigma<3$ 可积。开根并累加各盒，得 (3)。特别当 $\delta=r^\epsilon$ 时只损失 $r^{-K\epsilon}$，可保留 $p>1$ 的严格余量。
