# 两份逐点振幅和排除缩窗中的小块

**研究推导，待复核。** 采用[缩窗的空间式](../radiallaw/space.md)及[实向量场](../radiallaw/vector.md)的三维最近邻铁磁球面模型、周期磁化率端点及 W。先取偶周期图热力学极限。设 $N=3,4$，二进 $r\ll s$ 均为可积二荷牛顿纪录，$s g_s/(r g_r)\to1$。记
$$
      \theta=\frac{g_s}{g_r},\qquad \tau=\frac{b_s}{b_r},\qquad
               \frac{\tau}{\theta}=\frac{c_s}{c_r}.
$$
则
$$
 \boxed{\qquad
        \liminf\frac{c_s}{c_r}>0\quad\Longrightarrow\quad H=0 .
            \qquad}                                                  \tag{1}
$$
这里 $H$ 是[缩窗余向量协方差](../radiallaw/vector.md#磁条件矩)。因此该页 (1) 在此分支只剩 $Q=b\,\operatorname{tf}{:}\mathbf X\mathbf X^{\mathsf T}{:}$，两份缩窗桥中一大一小的质量趋零。未证明 $\tau/\theta\to0$ 时的同样结论。

## 保留全部逐点和的异色比较

把坐标分成不超过二维的两块 $A,B$，$X\in A,\ Y\in B$ 各取一根实轴，均含 $\sqrt2$。记 $\lambda=|A|/N$，$q_i=\sum_{a\in A}(s_i^a)^2$，$\mu$ 是整份 $q$ 的无场律。给两枚非负窗 $u,v$，
$$
              K_X(q)=\widehat{X_u X_v},\qquad
              K_Y(q)=\widehat{Y_u Y_v},
$$
帽号表示给定 $q$。给定 $q$ 后两块坐标分别独立取样，故两份磁乘积之积的条件均值恰为 $K_XK_Y$。依[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，$\mu$ 满足格条件，$K_X$ 按 $q$ 递增，$K_Y$ 递减。

取两份独立 $q,q'$。对任意非负可测 $\Psi$ 有
$$
 \boxed{\quad
      \mathbb E\big[K_X(q)K_Y(q)\Psi(q+q')\big]
           \le\mathbb E\big[K_X(q)K_Y(q')\Psi(q+q')\big] .
       \quad}                                                       \tag{2}
$$
确实，给定每个点两份数值的无序对，选某点第一份取大值为正号。各符号的联合律与全反号对称，且仍有格条件，因为原两份密度在各点交换后一个按符号递增排列，另一个反序排列，见[交换符号](../discovery/gap.md#一张非负密度)。$K_X(q)$ 与 $K_Y(q')-K_Y(q)$ 都是符号的递增函数，后者条件均值为零。用 FKG 即得 (2)。事实上可保留全部逐点无序对。下面只读一份线性和。

## 两根磁端的壳读数

用[缩窗母型](../radiallaw/patch.md) $p_r$，取 $u=p_{r,x}$、$v=p_{r,y}$，分别平移到 $[sx],[sy]$，位置用两份非负光滑紧支窗 $\phi(x),\psi(y)$ 积分，两窗支撑互离。记
$$
    D_A(q;l)=\frac1{s^3 b_s}\sum_i l(i/s)(q_i-\lambda),\qquad
               d_X=1-\lambda,\quad d_Y=-\lambda .
$$
对给定 $x$ 用[若干小壳](../radiallaw/clock.md#逐位置取许多小壳)的 $v_{n,x}$，
$$
    v_{n,x}=\frac1n\sum_{j=1}^n l_j^{-2}\eta((\,\cdot-x)/l_j),
       \qquad l_j=4^{-j-j_0},\qquad \alpha\int\eta G=1,
$$
其中 $\eta$ 平滑非负支于 $1\le |z|\le2$，选 $j_0$ 使小壳远离 $y$。记 $S(q)=D_A(q;v_{n,x})$。在真空下，先取格距极限，$\mathbb E S(q)^2=O(1/n)+o_s(1)$。又有
$$
 \begin{aligned}
     \frac{\mathbb E K_a}{\theta}&\longrightarrow G(x-y),\\
     \limsup_s\frac{\mathbb E K_a(q)|S(q)-d_a|^2}{\theta}
                                           &\le C/n,\qquad a=X,Y .
 \end{aligned}                                                       \tag{3}
$$
极限也可对 $x,y$ 用上述权积分，固定 $n$ 时各项在分离紧区有共同上界。

说明 (3) 的单对磁腿取极限。$K_X$ 去帽后是两枚 $X$ 缩窗磁腿，其每根再除以 $\sqrt\theta$ 就是尺度 $s$ 上质量一的普通位置平均，物理宽度 $r/s\to0$。张量窗只读在距 $x,y$ 有固定间隙的区域。用[分离磁链](../tensor/apply.md)和[余核消失](../plateau/selector.md)，极限即两枚普通实腿 $\mathbf X(x),\mathbf X(y)$，以及
$$
             \frac\alpha2\sum_a d_a {:\mathbf X_a^2:},
      \qquad d_a=\mathbf1_{a\in A}-\lambda.
$$
为核对两枚张量碰撞及任意颜色组合的可积性，可对两枚不同平方差的乘积用 Cauchy 于带两磁端的正测度。因此只需在每一对实轴 $a,b$ 上估计
$$
      D_{ab}(v)=\frac1{s^3 b_s}\sum_i
                     v(i/s)\big((s_i^a)^2-(s_i^b)^2\big).
$$
这里若 $D_{ab}$ 不是 $q$ 的函数，应先在真实有源测度中取绝对值及各轴符号平均，保留这两轴的**平方**。条件于所有绝对值，两枚 $X$ 端的符号积分非负，故同样可以对平方差使用 Cauchy。$D_A$ 为这些差的固定线性组合。对同一对轴中的两份平方差用[两种混色表](../tensor/coarse.md)，再以[逐腿界](../twoplane/envelope.md#分离多点)和 $2\rho<3$ 切掉张量碰撞。若两枚普通磁腿在平面外，可按正配对把它们转为一对相反复色。若在平面内，直接用平面二荷。

上述极限下，真空方差只付 $G^2$，各壳平均给 $O(1/n)$。按一对 $X$ 外腿时，真空二阶项不变，均值另有
$$
       \frac{\alpha d_X}{G(x-y)}\int G(x-z)v_{n,x}(z)G(z-y)\,dz
                                           =d_X+O(1/n).
$$
二次矩中连接两枚张量的两个次序之和除以 $G(x-y)$ 后得 $d_X^2+O(1/n)$，按[同一壳估计](../radiallaw/clock.md#逐位置取许多小壳)，从小壳到大壳的项为主。$Y$ 同理，证明 (3)。

## 两份有源质量下的比较

用 $\phi(x)\psi(y)$ 积分，记
$$
      \mathcal J=\iint\phi(x)G(x-y)^2\psi(y)\,dx\,dy,\quad
      \mathcal H=\iint\phi(x)G(x-y)H(x-y)\psi(y)\,dx\,dy .
$$
在 (2) 代
$$
                      \Psi=(S(q)+S(q')-d_X-d_Y)^2 .
$$
右侧以 $\theta^2$ 除，先取格距极限后至多 $C/n$，由 (3) 及两份独立即得。左侧以 $\tau^2$ 除，按[两桥分类](../radiallaw/category.md)及[每个类别的平方读数 (2)](../radiallaw/clock.md#保留不读块符号的测量)，$K_X K_Y$ 的三种非零类别质量依次为
$$
        b^2\mathcal J,\qquad \mathcal H,\qquad\mathcal H .
$$
在两块都大、仅 $X$ 大、仅 $Y$ 大时，$S(q)$ 分别在二阶趋于
$d_X+d_Y,\ d_X,\ d_Y$，误差在先取格距再送 $n\to\infty$ 后消失。为说明一般分块，在每个类别下只需读各轴相对第三轴的平方差。若出现另一根闲轴，其平方差在两端都没有该色腿，读数只有真空二阶费用。条件于全绝对值及开边，平方标签不读符号，可以在分类的系数公式中保留，极限按[余场的条件矩](../radiallaw/vector.md#磁条件矩)与 Gaussian Wick 平方计算，和三色的证明相同。亦可不分块，直接对 $Q_s^{XY}(x)Q_s^{XY}(y)$ 用[实向量场 (1)](../radiallaw/vector.md)。它的条件二阶式恰是
$$
 b^2\,\mathbf X(x)\mathbf X(y)\mathbf Y(x)\mathbf Y(y)
     + H(x-y)\big[\mathbf X(x)\mathbf X(y)+\mathbf Y(x)\mathbf Y(y)\big] .
$$
其余观测 $S$ 是磁平方的函数，逐项用 (3) 的极限计算即可。位置依赖的壳窗按固定 $n$ 先作平滑窗的有限和逼近，见[逐位置取许多小壳](../radiallaw/clock.md)。因 $q'$ 在左侧只有真空项，故
$$
   \lim_{n\to\infty}\lim_s\frac1{\tau^2}
       \iint \phi(x)\psi(y)\mathbb E[K_X(q)K_Y(q)\Psi]\,dx\,dy
                         =(d_X^2+d_Y^2)\mathcal H .                  \tag{4}
$$
由 (2)、(3) 和 $\liminf\tau/\theta>0$ 得 $\mathcal H=0$。$\phi,\psi$ 任取，由核的连续性得 (1)。
