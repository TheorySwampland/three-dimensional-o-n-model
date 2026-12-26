# 三个边向慢变偏移的二次上界

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2,\ \beta>0$，$P$ 为 $X,Y$ 平面，$T$ 为这个平面的单位转动。令 $r>0$，在普通偶周期立方体 $\mathbb T_M$ 上每条正边 $(x,x+e_i)$ 用
$$
           \beta(\exp(-\mathrm i r a_{x,i}T)s_x)\cdot s_{x+e_i}.
$$
每点另加 $r^2(B_x X_x+\mathrm i C_x Y_x)$。各表实且一致有界，有 $B_x-|C_x|\ge c>0$。$Z$ 表示此配分，$Z_0$ 去掉场与偏移。平面角 Fourier 展开保证 $Z>0$。记 $V=M^3$，$\mathrm{Av}$ 为空间平均。

令 $m=m_*(\beta)$，$\rho_*$ 为[体压强的二次系数](../../../ising-to-o-n/work/continuity/pressure-stiffness.md#结论)所用的零场相位曲率频率上限。在有序区 $\rho_*=\rho=m^2/A$。设
$$
      \max_{x\sim y,i}|a_{x,i}-a_{y,i}|\longrightarrow0.
$$
在先 $M\to\infty$ 再 $r\downarrow0$ 的次序下，有
$$
 \boxed{\quad
 \limsup_{r\downarrow0}\limsup_{M\to\infty}
 \left[\frac1{r^2 V}\log\frac Z{Z_0}
               -m\,\mathrm{Av}\, B
               -\frac{\rho_*}2\,\mathrm{Av}\sum_i a_i^2\right]\le0 .
        \quad}                                                      \tag{1}
$$
可用子列，不要求偏移为梯度。施加的场没有慢变要求。结论也允许 $B=C=0$，只需先因角展开而外加 $\epsilon r^2 X$，最后送 $\epsilon\to0$。

## 反射时保留的量

使用[随机折叠](../../../ising-to-o-n/work/continuity/fold-spectrum.md)的几何约定，每次均匀选一对相对切口，公平选择留哪一侧。反射时取共轭。坐标半整面每次使条件平均对数配分不减。跨面的法向边即使已有偏移也可原样留在两张输出表中，因为
$$
              K(s,t)=\exp\big(\beta(\exp(-\mathrm i r a T)s)\cdot t\big)
$$
为 Hermitian 正定核。事实上 $\exp(-\mathrm i r a T)$ 是 Hermitian 正矩阵，取转置后仍是正矩阵，再用指数的非负幂级数。沿法向的其它边在反射复制时保持偏移值，切向边变号。点场的 $B$ 保持，$C$ 变号。

面对角整面如 $x_1+x_2=j$，用[斜环面粘合](../../../ising-to-o-n/work/continuity/fold-spectrum.md#一两种折法)。先固定这面及对面自旋，积分两侧后取模。界面内第三向边的作用取实部时，至多比无偏移多 $\beta(\cosh(r a)-1)\le C' r^2$。所以只要在界面内把 $a_3=0$，点场 $C=0$，再作反射 Cauchy，每一步付 $O(r^2 M^2)$ 对数代价即可。其它点场的变换与坐标切面相同，第一、二向正边互换且保持偏移值，第三向边在复制时变号。以上每一步都在条件平均下保持 $\mathrm{Av}\,B$，保持或减小 $\mathrm{Av}\sum_i a_i^2$。选其它面对角也同理。

在两轮斜切之间要回到普通环面。把第一次斜切后的整张表提升到边长 $2M$ 的立方环面。它由八份斜环面拼成，在每份的基本区域只改边界接法，故单位体积对数配分的误差至多 $O_r(M^{-1})$。这里对复边不能直接用实作用的有限改边界。为说明所用估计，在切边再缝合的过程中，保留 $p_i z_i+q_i\bar z_i$，$z_i=X_i+\mathrm iY_i$，$p_i,q_i\asymp r^2$。给定平面外记录，以 $m_i^\pm$ 表示两种单荷均值。如[单点界 (2)](termination.md#任意半径表上的单点界)，有 $m_i^+m_i^-\le1$ 及
$$
    0\le \operatorname{Cov}(\bar z_i,z_j)\le m_i^-/p_j.
$$
后一式由全部正荷源与负荷源反向缩放得出，未用场的齐次性。取 $m_i^+=\max_j m_j^+=D>0$，入出平衡给 $p_i D\le q_i/D+C'(1+1/(D\min_j p_j))$，反向同理。所以一切单荷和相邻异号二荷均值为 $O_r(1)$。平面外记录的边缘为正，平面外读数有界，沿每一条所改边的耦合常数积分即得。无偏移零场的平铺误差也是 $O(M^{-1})$。

## 先把各自方向的谱限于一张平面

沿坐标方向 $1,2,3$ 各作 $\lfloor Mt/2\rfloor$ 次独立半整切口折叠，$t>0$。取均匀根读取表的协方差，以下均指未减均值的二点矩。沿子列设 $\mathrm{Av}\,a_i^2\to b_i$。在 $M\to\infty$、$r\downarrow0$ 的极限中，方向 $i$ 的谱为
$$
             b_i\,\delta_0(d k_i)\prod_{j\ne i}\lambda_t(d k_j),    \tag{2}
$$
$\lambda_t$ 是[一维奇折叠 (3)](../../../ising-to-o-n/work/continuity/fold-spectrum.md#二一维随机折叠)从常一表得到的概率谱。它除 $\pi$ 处质量 $\tanh^2(t/2)$ 外有密度，随 $t\downarrow0$ 弱趋于 $\delta_0$。

具体地，先将全表作独立均匀平移。两个固定相对位移的同向边，在所有折叠下回读中点的距离不增。对新抽的平移取平均后，原偏移值的积因慢变而一致等于 $\mathrm{Av}\,a_i^2+o(1)$。每次法向为 $i$ 的折叠不改符号，包括跨界面固定的边。其它两轴的符号恰为从常一表出发的两份独立一维奇折叠。故二点取极限给出 (2)。不需要对不同方向的混合二点作独立性假定。

## 两轮面对角折叠

在方向 $1,2$ 作第一轮 $\lfloor Mu/2\rfloor$ 次斜切，$u>0$。先以一半概率作一次全局斜反射加共轭，使标量表关于法向的二点偶化。在切面的周期选择和第一步的粘合上都用[格边坐标](../../../ising-to-o-n/work/continuity/fold-spectrum.md#三格边的坐标与迹谱)。

对所交换的两个方向，用边中点 $p$ 的整数坐标
$$
      n=p_1+p_2-1/2,\qquad v=p_1-p_2-1/2,\qquad l=p_3.
$$
在这张标量表中作的是半整切口的偶折叠。原格的两个方向迹谱是标量表的谱乘二再按
$$
      \mathcal R(\omega,\eta,\xi)=(\omega+\eta,\omega-\eta,\xi)     \tag{3}
$$
推前，因为原格位移 $x$ 在这张表上读作 $(x_1+x_2,x_1-x_2,x_3)$，两种方向各占一半。先前的全局偶化对应把 $\omega$ 等概率反号，在原频率中是 $(k_1,k_2)\mapsto(-k_2,-k_1)$。由[一维偶折叠 (4)](../../../ising-to-o-n/work/continuity/fold-spectrum.md#二一维随机折叠)，本轮在保持 $(\eta,\xi)$ 下对 $\omega$ 使用概率核
$$
        \mathcal K_u(\omega,d\omega')
         =\frac{(1-e^{-u})^2}{1-2e^{-u}\cos\omega+e^{-2u}}\,\delta_0
                                      +\text{有密度部分}.
$$
在输入谱关于 $\omega$ 偶化后，$u\downarrow0$ 时输出弱趋于该输入。以上只需 (3) 的迹谱关系，并不要求标量谱已知，因为 $\mathcal R$ 是二对一覆盖。若原格输入在 $k_1=0$ 或 $k_2=0$ 上有平面密度，标量谱相应部分在 $(\eta,\xi)$ 上有二维边缘密度，且 $\omega=0$ 没有质量。三维有密度输入也有这两个性质。故这些部分的输出除质量随 $u\downarrow0$ 趋零的部分外，均有三维密度。这个小质量控制对一切可能的提升一致，可对 (3) 的两个逆像把原子系数取最大再积分。

对第三向边，在起点用 $n=x_1+x_2,\ v=x_1-x_2,\ l=x_3$，在 $n-v$ 为奇的格点填零。第三向迹谱同样由标量谱乘二经 (3) 推前。现在是整数切口，切口上置零，复制时变号。记法向位移 $d\ge0$ 的二点为 $c_d$，另可附带任意切向位移。与半整切口相同地计数并作有限维 Euler 极限，得到
$$
       \partial_u c_0=-c_0,\qquad
       \partial_u c_d=-(d+1)c_d-\sum_{j=1}^{d-1}c_{|d-2j|}
                                              \quad(d\ge1).
$$
两端点在内，段中共有 $d+1$ 个可能的切口位置，只有内部切口保留非零积。整面反射保持所填零的奇偶类。第一次变更粘合时，在半条带作共同提升，保持切向位移，故同一计数仍适用。令 $D_u(z)=c_0+2\sum_{d\ge1}c_d z^d$，求和得
$$
       D_u(z)=e^{-u}\frac{1-z^2}{1-e^{-2u}z^2}\,D_0(e^{-u}z).
$$
对 $c_d(0)=\cos(d\omega)$，右侧为
$$
       \frac{e^{-u}(1-z^2)}
                    {1-2e^{-u}z\cos\omega+e^{-2u} z^2}.
$$
该函数解析到闭圆盘外，在单位圆上的实部非负。故对应频率核有密度，总质量 $e^{-u}$，$u\downarrow0$ 时弱趋于原偶化谱。这样，第三向在 $k_3=0$ 上有平面密度的输入仍在该面上有密度，三维有密度的输入也保持有密度。

完成这一轮后，第一、二向迹谱除小质量外有三维密度，所以各自除小质量外也有三维密度。第三向除小质量外在自己的零频平面上有密度。提升到 $2M$ 的普通环面不改变任何固定距离的二点。再对方向 $1,3$ 作 $\lfloor (2M)v/2\rfloor$ 次斜切，$v>0$，含开头的全局偶化。以上论证给出三个方向的迹谱除小质量外都有三维密度。

更明确地，给定 $\epsilon>0$，先取 $t$ 小，再依次取 $u,v$ 小。使最终的迹谱 $\sigma$ 满足
$$
     \sigma(\mathbb T^3)\le\sum_i b_i,\qquad
     \sigma_{\rm sing}(\mathbb T^3)\le\epsilon,\qquad
                       \sigma\{|k|>\epsilon\}\le\epsilon .            \tag{4}
$$
低频集中由各轮的弱极限给出，全局偶化只作保持 $|k|$ 的置换与反号。选择参数时可以先对 (2) 的最大允许 $b_i$ 求和作控制测度。每次标量提升都由前一份控制测度的两个逆像之和控制，各方向由相应迹谱控制。对好部分的原子费可直接用该控制测度，坏部分单独用质量不增。各核在偶化后对每个固定 Fourier 系数随折叠时间趋零一致趋回输入，由有限维微分方程即见。故以上选择及 (4) 中有密度部分的积分截断可对所有子列统一使用。两轮的总对数代价除以 $r^2$ 及体积至多为 $C'(u+v)+o_M(1)$，可令 $u+v\le\epsilon$。

## 条件方差

在输出环面用[有限盒代价 (3)](../../../ising-to-o-n/work/continuity/pressure-stiffness.md#一有限盒的代价)，保持该文 $H_l$ 的记号。额外场只在二阶加入实部，得到
$$
         \log\frac{Z}{Z_0}
             \le \log\mathbb E_0
                    \exp\left[r^2\left(\tfrac12 H_l+\sum_x B_xX_x\right)\right]
                                           +O_l(r^3)V .
$$
这里 $Z,Z_0,V$ 改在该输出环面读取。倾斜期望、均匀错开放盒和取局部极限后，给定全表、格子与遍历分量，局部自旋律仍是所选的零场平移遍历 Gibbs 态。额外局部作用有界且趋零，故同一论证适用。由于 $B\ge0$，场项每点期望的上界为 $m\,\mathrm{Av}\,B$，再对折叠取平均回到原值。对于 $H_l$，用该文的[预测矩阵与频率截断 (4)–(8)](../../../ising-to-o-n/work/continuity/pressure-stiffness.md#二局部方差恢复及频率上界)。按 (4)，单位体积上界在送 $l\to\infty$ 后至多是
$$
         \left(\sum_i b_i\right)\sup_{0<|k|\le2\epsilon}
                              \sup_\nu\|\widehat{\mathcal K}_\nu(k)\|
                                        +O(\epsilon),
$$
其中 $\nu$ 取零场平移遍历态。奇异谱使用预测矩阵的算子界，有密度的部分在控制测度下截断后用其迹为 $o(l^3)$。固定 $r$ 送 $M\to\infty$ 后接缝代价消失。依次送 $r\downarrow0$、$l\to\infty$、$\epsilon\downarrow0$ 即得 (1)。
