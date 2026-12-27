# 非磁物理荷的下界是磁二荷维数的两倍

**研究推导，待复核。** 在三维最近邻临界自由 XY 的每一伸缩不动磁场 $P$ 上，用[整个物理真空空间](../cofinal/intrinsic.md) $\mathcal K$ 及其磁子空间 $\mathcal H$。记 $H$ 为物理时间能量，$D$ 为[完整物理径向能量](../fixed/group.md)，$\Pi_\perp$ 为 $\mathcal K\ominus\mathcal H$ 的投影。$\Delta$ 是磁维数，$\Delta_2$ 是**磁径向空间中内部转角权二**的最低能量。非磁荷则指[物理紧交换群](../comparison/symmetry.md)的非平凡特征标，二者不混用。无需 W。

## 结论

有
$$
 \boxed{\quad
        \mathbf1_{[0,2\Delta_2)}(D)\mathcal K
                    \subset\mathcal H,\qquad
     2\Delta+\alpha\le\Delta_2\le3/2-\alpha
      \quad}                                                       \tag{1}
$$
其中 $\alpha>0$ 可取[原格接线 (1)](../aperture/kernel.md)的共同指数。特别一切非磁物理荷的最低能量严格大于二。证明先对**任意**支在半径 $s$ 的时零物理盘中的收缩 $X$ 得到
$$
                  \|\Pi_\perp e^{-H} X\Omega\|
                              \le C s^{2\Delta_2}\qquad (0<s<1).   \tag{2}
$$
在普通聚点上相同证明给下面 (4) 的二荷比值平方。没有把固定半径比的自由盒切口尾假定为一致可积，也未据此排除能量恰为三的非磁荷。

## 固定场的二荷率

取实现 $P$ 的原格列，以 $N$ 为每单位长度的格数。写
$b_r^2=E[z_0^2\bar z_{r e_1}^2]$，$z$ 为单位圆复自旋；$g_r=E[z_0\bar z_{r e_1}]$。对每个固定的小 $u>0$，有
$$
        \limsup_N b_N/b_{\lfloor uN\rfloor}\le C u^{\Delta_2}.
                                                                    \tag{3}
$$
先说明荷二空间非零及此界的由来。令 $l=\lfloor uN\rfloor$，取两个有界读数
$$
              b_l^{-1}E[z_x^2\mid x+\partial Q_l],
                               \qquad x=0,\ Ne_1 .
$$
共同上确界由[共同转角 (2)](../wire.md#两张角表的共同转角)及[两阶接线 (2)](../aperture/kernel.md#两阶接线)得到。确实只须把含中心的单位小盒转动，$\tau_2(1,l)\lesssim b_l$。两个读数的共轭配对正是 $b_N^2/b_l^2$，由给定两道壁后的分隔。这一比值有 $c u^{3-2\alpha}$ 的下界。

在取得上极限的子列上，这份配对等于 $P$ 中两枚内部荷二、有共同界的磁读数的配对，支在相应中心半径 $2u$ 的欧氏球内。这里盒的外接半径 $\sqrt3 u<2u$。理由如下。两份读数各对球内的固定有界磁柱取弱极限，抽取可数稠密测试的共同子列；逐个先用有界连续柱，再用共同上确界得该侧磁记录上的有界函数。可同时按转角取荷二分量。由[两个正隙盒的磁分箱 (5)](../aperture/cube.md#两张表同时保留)，原联合律可在总变差下以任意精度换成先读两盒内各自固定有限磁分箱、再在本侧按给定分箱的边缘独立重抽。可选两只略大的开立方体仍在上述球内。分箱指标的配对可从连续柱用零边界质量逼近；有需要时把这些测试并入共同列。故两个变化读数的配对传给上述弱极限，误差可任意小。等价地可在两边缘积下用固定磁柱张量在一阶范数中逼近密度。

在 $P$ 中各自给定半径 $1/4$ 球外，按[球面共同芽的径向表示](../oddgain/fixed.md#有限带在真球上的矩)，每份预测的二阶范数至多 $C(8u)^{\Delta_2}$。这里在半径 $2u$ 处开始的真预测范数已由上确界控制。若荷二空间为空，预测为零，违反上面的正下界。两大球互离，可各换成各自的外部预测，最后用 Cauchy 即得 (3)。下界同时给 $\Delta_2\le3/2-\alpha$。

反过来，取单位球内紧支的有界荷二磁读数，在最低荷二层投影非零。可先取有界磁柱再按转角投影，由球面芽两侧生成与径向有限带稠密性可作到。把这份读数按 $u$ 缩小，在球外用单位球反演的共轭读数，配对至少 $c_P u^{\Delta_2}$。可让原柱支撑避开球心，球外读数仍是紧支有界磁柱。原格上用[共同转角](../wire.md#两张角表的共同转角)控制该配对至多 $C_P\tau_2(\lceil 2uN\rceil,\lfloor N/2\rfloor)$。按[二荷严格幂及两阶接线](../aperture/kernel.md#两阶接线)，这不超过
$C_P u^\alpha g_{\lfloor N/2\rfloor}/g_{\lceil 2uN\rceil}$，极限用[聚点上固定两距的普通二点](../surplus/coefficient.md#正时间的同一标记)为 $O_P(u^{2\Delta+\alpha})$。故 $\Delta_2\ge 2\Delta+\alpha$。还可不取严格幂，直接用 $b_R/b_r$，得到与 (3) 同幂的下界，常数可依赖 $P$。

## 在远壁只保留不可截幅部分

以下暂不要求 $P$ 不动。固定 $s>0$ 足够小。取 $h=\lceil 2sN\rceil,\ t=2h$，远壁半径 $R=\lfloor N/64\rfloor$。令 $X$ 为半径 $s$ 的时零盘内物理收缩，取实际 $D_h$ 内代表 $X_N$，算子范数有绝对上界。按[实际局域实现](../cofinal/exact.md#所有边界位置的对偶)与[两层能量截断](../cofinal/family.md#一个共同的嵌入)可使
$$
                  [T_N^N X_N\Omega_N]=e^{-H}X\Omega
$$
在所取超滤下成立，$T_N$ 是原格一步真空正转移。可以用收缩的酉线性组合先实现，再逐格以连续有限秩核在真空上任意逼近，保留固定范数界。以下写 $Z_N$ 为[整数平面的切口](../energy/band.md#整数插入的欧氏块)，必要时按真空槽的次序取转置。其支撑在 $Q_t$ 内，且由[量子切口对角积分 (2)](../twoleg/slit.md#结论)有 $m_t(Z_N)\le C$。令 $W_N=E[Z_N\mid\partial Q_R]$，给定壁的内核不依赖外图，$\pi$ 取 $Q_{4R}$ 的自由态。

对任意壁事件 $A$，按[内切口的高水平证明 (1)](../screen/low.md#一枚壳上的高水平)，将其中外图比较换成[两色二荷版 (4)](../screen/pairflag.md#改接外图)，直接得到
$$
                E_\pi[|W_N|\mathbf1_A]
           \le C\big[\pi(A)+\tau_2(32t,\lfloor R/8\rfloor)^2\big].
$$
具体地，先预测到 $t$ 壁，然后在 $4t$ 切出，代价至多为 $C m_t(Z_N)$ 乘删后图上 $A$ 的概率。删边的全部端点落在 $Q_{4t+1}$，故上式的 $32t$ 可改为 $32t+8$，或按固定倍率比较吸收取整。对删后图与原自由图比较真壁边缘，仅用固定常数外的二荷平方误差。整个步骤先保持 $t/R$ 足够小且固定，再送格距极限。

取 $A=\{|W_N|>M\}$，$M$ 大于前式常数两倍。右边概率项可由左侧除以 $M$ 吸收。由[单边正热隙 (2)–(3)](../copy/slit.md#用单边正热隙)，把壁中心平移到实格时间 $N$，再预测到零面，得到 $T_N^N X_N\Omega_N$。将 $W_N$ 改成 $W_N\mathbf1_{\{|W_N|\le M\}}$，热向量的二阶误差至多 $C E_\pi[|W_N|\mathbf1_A]$。截幅后的零面预测在超积中属于磁空间，因读数有界、与零面有正时间间隙，用[单盒磁分箱](../aperture/cube.md)及有界时的一阶转二阶即可。这给出
$$
 \boxed{\qquad
           \|\Pi_\perp e^{-H} X\Omega\|
              \le C \limsup_N
                         \left(b_{\lfloor R/8\rfloor}/b_{32t+8}\right)^2 .
        \qquad}                                                     \tag{4}
$$
在不动场上，(3) 的同一证明给出 (2)，两个距离同时乘常数只须在相应物理单位上读取。对 $s$ 不足够小时用收缩性放大常数。此处截幅后要求其像落到磁空间；余下部分只付自由壁的一阶代价，不是它的平方根。

## 热时间一与盘模的关系

回到不动场。记 $C$ 为反演后的时间能量，$B=(H-C)/2$ 为单位盘模生成元，$\mathcal J=e^{-\pi B/2}$。令 $L_r$ 表长度乘 $r$ 的真实物理伸缩。由[物理群律](../fixed/group.md#全部物理荷上的盘模量)，在单位盘真空图上有
$$
               \boxed{\quad e^{-H}x=L_2 e^{-C}\mathcal J x .\quad}  \tag{5}
$$
为验证，在三维时间轴子群中用矩阵
$$
            iH\leftrightarrow
                  \begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
            iC\leftrightarrow
                  \begin{pmatrix}0&0\\-1&0\end{pmatrix},\qquad
            L_r\leftrightarrow
                  \begin{pmatrix}\sqrt r&0\\0&1/\sqrt r\end{pmatrix}.
$$
对零附近的实 $t$ 相乘得
$$
         e^{itH}=L_{1-t^2}\,e^{it C}\,e^{2i\operatorname{artanh}(t)B}.
$$
在左侧先乘 $L_{1/(1-t^2)}$，把它移到有限径向能带的测试向量上。向上半面延到 $t=i$。确实在从零到 $i$ 的竖段附近，$\log(1-t^2)$ 的虚部可取任意小，由[有限带伸缩解析 (3)](../copy/frame.md#伸缩和盘模的解析宽度)保证该测试向量的延拓。$H,C$ 正，$x$ 在 $e^{-\pi B}$ 的定义域，$2\operatorname{artanh}t$ 的虚部在开段及 $i$ 附近落在 $(0,\pi)$。故两侧在实边有共同连续值，沿竖段可作全纯延拓。在 $i$ 取值，$2\operatorname{artanh}i=i\pi/2$，得 (5)。

由[全物理四分之一模幂 (2)](../screening/low.md#全部荷上的四分之一模幂)，对单位盘局域收缩 $Y$ 有
$$
              e^{-H}L_s Y\Omega
                    =L_2 e^{-C}s^D\mathcal J Y\Omega,\qquad 0<s<1 .
$$
$\mathcal J Y\Omega$ 的线性包稠密。若最小的非磁能量 $d<2\Delta_2$，它由[物理谱带有限](../copy/purity.md)实际达到，且可取 $Y$ 使 $\Pi_\perp\mathbf1_{\{d\}}(D)\mathcal J Y\Omega\ne0$。磁空间约化这些群，投到非磁部分并除以 $s^d$，右侧强趋于
$L_2 e^{-C}\Pi_\perp\mathbf1_{\{d\}}(D)\mathcal J Y\Omega$，非零，因为 $e^{-C}$ 单射。左侧取 $X=L_sYL_s^*$ 用 (2) 却趋零，矛盾。证明 (1)。
