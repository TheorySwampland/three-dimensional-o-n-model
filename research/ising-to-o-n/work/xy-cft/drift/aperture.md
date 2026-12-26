# 随机方向的留锥与整条短窗列的损失

**研究推导，待复核。** 在三维最近邻零场临界自由 XY，取 $\beta_\chi$。沿用[标记桥下尾](../arm/arbitrary.md)、[根路中的暂停](../arm/pause.md)及[本格折扣](../arm/block.md)。本页只处理每步长管的本级费用。把同一格块内跳删的根排除在一枚窄锥外，即使二荷只合格于某个 $\rho<3$，也可以使一列长管测试的损失任意小，同时在原标记质量上保留整步的折扣。

## 尺度

记 $G(x)$ 为全格普通复二点，$a_s=s^{-3}\sum_{Q_s} G$，$b_s$ 为二荷轴值的平方根，
$$
        B_s=\max_{1\le l\le s}(l/s)^\rho b_l,\qquad
        \Gamma_s=s^3 b_s .
$$
用最大范数。取[联合纪录](../virial/slope.md)的参数 $\alpha,\rho$ 和指标集 $\mathcal E$。从其中取[过去有正比例纪录](../axis/marked.md#普通桥在一个内部时间标记后走远再回来的占据)的 $\mathcal D$，下密度仍正。设 $s=2^j,\ j\in\mathcal D$，则
$$
       B_s\lesssim b_s,\qquad
       (s/r)^{1+\tau}\lesssim a_r/a_s\lesssim(s/r)^{2-\alpha}
                          \quad(1\le r\le s)                       \tag{1}
$$
有固定 $\tau>0$，见[单步谱降的累计 (2)](../axis/marked.md#纪录上普通二点的双边比较)。

给任意充分小的 $\delta_0>0$，在 $s$ 充分大时可选
$$
      \delta_0^{C}\le\delta\le\delta_0,\qquad
                 \delta s\in 2^{\mathcal E},\qquad
                     h=\lfloor\delta s/100\rfloor .
$$
确实由 $\mathcal D$ 的定义，取以 $j$ 结尾、长为 $C\log_2(1/\delta_0)$ 的一段，删去末端 $\lceil\log_2(1/\delta_0)\rceil$ 格后仍有纪录。$h$ 是联合纪录的固定倍率，故 $B_h\lesssim b_h$，且以 $a_h$ 为单位的全格普通二点在任何固定正倍数的 $h$ 处可比。

## 随机保留

取边长 $s$ 的格块 $B$ 及其中两个位置 $c,o$。在 $B$ 内只启用以下点钟，
$$
     \Gamma_s^{-1}\mathbf1_{B\setminus V(u)},\qquad
     V(u)=\{z:\ \exists t\ge0,\ |z-o-tu|\le\theta t\} .
$$
$0<\theta<1/100$，$u=e_1+(0,v,w)$，$(v,w)$ 均匀取在 $[-1/10,1/10]^2$ 的格距 $\theta$ 的有限网上。$B,c,o$ 固定以后才选角。对 $z\ne o$，有
$$
                        \Pr_u\{z\in V(u)\}\lesssim\theta^2.         \tag{2}
$$
因为 $z_1-o_1$ 必为正且与 $t$ 之比距一至多 $\theta$，另两坐标相对该距离的斜率给出 $v,w$ 各自长至多 $C\theta$ 的区间。

对任意 $0\le T_i\le1$ 的确定时间表，令 $X=T(B)/\Gamma_s,\ X_u=T(B\setminus V(u))/\Gamma_s$。有
$$
    \boxed{\qquad
          e^{-X}\le e^{-X_u},\qquad
          \mathbb E_u e^{-X_u}\le e^{-X}+C\theta^2+\Gamma_s^{-1}.
       \qquad}                                                      \tag{3}
$$
若 $X>0$，凸性给 $e^{-X_u}-e^{-X}\le (1-X_u/X)(1-e^{-X})$。由 (2)，除顶点外的损失期望至多 $C\theta^2$；顶点费用至多 $\Gamma_s^{-1}$。$X=0$ 无需估计。第一式配合[暂停后的未来权](../arm/pause.md)即可继续用整块压重的上界。

给定本步起图，记 $H_i=C_q(2i-2f)$，未启用时钟的点照样计入。按[单点时间标记](../arm/branch.md#每格共同的比较量)用 $T_i$ 乘 (3)，在 $\mu^q_{ff}$ 上积分后乘二。因而先取整时段、尚不加暂停时，随机留锥后该标记质量的期望至多是启用全块所得的量加
$(C\theta^2+\Gamma_s^{-1})H_i$。这是对每个 $i$ 各自的估计，故容许 $o$ 随 $i$ 改变。加入暂停时再付暂停概率乘 $H_i$，由 $H_i$ 逐图不增得到。$\Gamma_s^{-1}\lesssim s^{\rho-3}$。

## 近窗的整行费用

取任意固定 $A\ge C_0/\theta$，$C_0$ 充分大。在从
$$
                    I=o+\delta s u\quad\text{至}\quad
                    O=c+A s u
$$
的线段上放一列边长 $h$ 的体窗，首尾中心在端点，相邻中心沿第一轴的间距介于 $3h$ 与 $5h$，格点取整允许常数误差。测试为每个窗的平均自配对及相邻两窗的平均二点，均除以 $a_h$；也可加入 $o$ 与第一窗的平均二点除以 $a_h$。令 $\mathcal T$ 是这些测试。在任何有限自由削弱图，平方振幅任取 $q\in[0,1]^V$，所有外腿乘半径。$U$ 为从 $z$ 出发的普通根闭迹的绝对时间，有固定 $\eta>0$ 使
$$
 \boxed{\quad
   \frac1{\Gamma_s}\sum_{J\in\mathcal T}\sum_{z\in B\setminus V(u)}
       \int [J(q)-J(q-U)]\,d\mu^q_{zz}
                       \le C_{\theta,A}(h/s)^\eta .
   \quad}                                                          \tag{4}
$$
右侧常数与方向、$\delta_0$、$s$ 无关。给定 $\theta,A$ 以后再取 $\delta_0$ 小即可。测试列可伸到格块以外。

对一次测试 $J$，用[同图的一阶公式](../arm/jump.md#同图的一阶损失)及 Ginibre，积分项至多是
$$
          \frac1{2a_h}\operatorname{av}_{x,y} C(2z-x-y)
$$
的全格值，取相应两枚端。在距测试中心 $O(h)$ 的区域，求和 $z$ 至多为 $C h^3 B_h$。确实[一枚远腿 (2)](occupation.md#本地数据)给出
$C(a_l B_d+a_d B_l)$，其中 $l=1\vee|z-x|,\ d=1\vee|z-y|$。若端点分离，较大距离与 $h$ 可比，另一距离用
$\sum_{r\lesssim h} r^3 B_r\lesssim h^3 B_h$ 及普通行和。若平均两端，直接各用一次相应行和。所有半径和取二进。对距中心 $\asymp r$ 且 $r$ 大于充分大倍数的 $h$，每个测试在此壳的费用至多为 $C r^3 a_r B_r/a_h$。

给测试标一处相应窗中心。若该处中心沿第一轴离锥顶距离为 $t$，则其离 $o+t u$ 至多 $C t/A+O(1)$。这是因为内端在射线上，外端偏移不超过 $C s$。若有一枚锥外的 $z$ 距此测试至多 $C r$，$r\ge h$，必有 $t\lesssim r/\theta$。因此每个 $r$ 档只须为
$$
                         C_\theta r/h
$$
次测试求和。这包括最小的一档。除以 $\Gamma_s$ 后总费用至多为
$$
    C_\theta\sum_{h\lesssim r\lesssim A s}
            \frac{r a_r}{h a_h}\,\frac{r^3 B_r}{s^3 b_s}.
$$
由 (1)、[滑动红外](../../infrared/scale.md)及 $B_s\lesssim b_s$，被加项至多为
$$
        C_A\min\{1,(h/s)^\tau(s/r)^{1-\alpha}\}(r/s)^{3-\rho}.
$$
取 $\epsilon>0$ 使 $\epsilon(1-\alpha)<3-\rho$，且 $\epsilon<1$，以第二项的 $\epsilon$ 次幂代替最小值。几何求和即得 (4)，$\eta=\tau\epsilon$。

## 选角次序

用于嵌套记录时，每级角度可在进入该级以后独立选，前面各级若需保护含未来端点的测试，事先取所有可能的方向版本。涉及一对相邻方向时也只损固定的两次网格基数。这样当前起图及按它选择的格块标量均与新角独立。对同一格块内各根，已抽的角共用，较早级的锥顶只依赖下一格块。锥内的点钟省去只会减小各测试的同图损失速率。这里 (4) 估计同一级上**所选方向**的管内测试，更早步骤或更晚步骤对这列管的损失需另用尺度间距。
