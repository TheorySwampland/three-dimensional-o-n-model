# 固定稀疏格上的磁窗求积

**条件引理，研究推导待复核。** 在[法向平移差](normal.md)的磁场条件下，$1/2<\Delta<1$，二点为常数乘 $\delta_{ij}|x-y|^{-2\Delta}$，无接触。取单色磁场 $\phi$。允许在三条格轴分别使用该引理，可由原格坐标置换取得。下文把[随机位置求积](scatter.md#一次随机求积)换成固定整数格。只需误差具有某个严格幂，后续用[信号同伦](enlarge.md#小量的传递)而不微分求积误差。

## 一枚归一窗

固定非负径向光滑函数 $\chi$，支于单位球，积分一，$\chi_{r,x}=r^{-3}\chi((\cdot-x)/r)$。在一张边长 $2g,g,g$ 的矩形格 $\Gamma$ 上读 $\phi(\chi_{r,x})$，允许整格任意平移。$r\le g,\ R\ge 4g$。令
$$
            f(u)=R^{\Delta-3} f_0((u-u_0)/R)
$$
且 $f_0$ 的支撑直径和 $C^5$ 范数有固定上界。实数 $L\ge3$，假设 $R/r$ 至多是 $L$ 的固定幂。则对任意固定 $p\ge2$，
$$
 \boxed{\quad
    \left\| 2g^3\sum_{x\in\Gamma}f(x)\phi(\chi_{r,x})-\phi(f)\right\|_p
       \le C_p\left[\left(\frac gR\right)^{3/2}
                        \left(\frac Rr\right)^\Delta\log L+\frac rR\right].
       \quad}                                                      \tag{1}
$$
同一估计允许将归一读数 $r^\Delta\phi(\chi_{r,x})$ 超出 $\log L$ 的部分光滑截掉。结论对支撑位置一致。

## 整格平移

记 $\mathcal Q(z)$ 为左侧和式中将每个 $x$ 换成 $x+z$ 后的结果，尚未扣除 $\phi(f)$。它按三条格轴周期。格胞平均等于 $\phi(\chi_{r,0}*f)$，在 $p$ 阶中与 $\phi(f)$ 的差至多 $C_p r/R$，由光滑窗的一阶误差和绝对值窗磁矩界即得。

设 $e$ 是一条坐标轴，周期为 $d=g$ 或 $2g$，$\Pi_e$ 表沿此轴平均。则
$$
           (\Pi_e-1)\mathcal Q(z)
                     =d^{-1}\int_0^d(T_{te}-1)^5\mathcal Q(z)\,dt .
$$
因为 $kt$ 模 $d$ 在每个正整数 $k$ 上都均匀。三条轴的平均差按次序望远镜，所以只须对 $z$ 一致控制一次这样的五阶差。此处同时移动 $f$ 的取值点及小窗。

令 $B_x=r^\Delta\phi(\chi_{r,x})$。对 $b=4,5$ 和 $0\le t\le 2g$，任意有限实系数有
$$
       \left\|\sum_{x\in\Gamma}a_x(T_{te}-1)^b B_x\right\|_p
          \le C_p\log L\left(\sum_x a_x^2\right)^{1/2}
                       +C_{p,J}L^{-J}\sum_x |a_x|                 \tag{2}
$$
对任意固定 $J$。将小窗按 $e$ 方向写成长度 $2r$ 内的等时窗积分，取归一时间变量。每枚等时窗取 $r^{\Delta-2}$ 乘以缩放到平面的截面，因 $2\Delta<2$，二阶一致有界，同色 Wick 给一致次高斯尾。该读法先按时间光滑逼近等时窗，二点的局部可积与磁矩界使极限确为所写的普通磁窗。
把每枚等时窗在模 $\log L$ 截断，再取差。截掉部分用逐项 $p$ 阶界给出第二项。保留读数除以 $\log L$ 后，支在半径 $g$ 的同层圆盘，每个半径 $g$ 球中只有有界多个中心。由[法向平移差 (1)](normal.md)得第一项，再按时间积分。证明 (2)。

对 $fB$ 的五阶差作离散乘积展开。若 $k$ 次差落在 $f$ 上，其余 $5-k$ 次在 $B$ 上，允许统一错开有界倍 $g$ 的位置。落在 $f$ 上的因子模至多
$$
                          C R^{\Delta-3}(g/R)^k .
$$
只有 $C(R/g)^3$ 个非零位置。$k\le1$ 时用 (2) 的平方和项，再乘 $2g^3 r^{-\Delta}$，得到至多 $C_p (g/R)^{3/2}(R/r)^\Delta\log L$，余尾按任意给定大 $J$ 吸收。$k\ge2$ 时只对 $B$ 用三角不等式，代价至多 $C_p(g/R)^2(R/r)^\Delta$。这给 (1)。直接在 $B_x$ 上作最终截断的代价也由次高斯尾及绝对系数和处理，不要求两种截法相同。

## 确定的一位表

取 $L\ge3$ 为整数，固定 $s\ge0$，
$$
      \mathcal J_L=\mathbb Z^3\cap[-L,L]^3,\qquad
      n=(2L+1)^3,\qquad r=L^{-s}/10,\qquad c(i)=1+(i_1\bmod 2).
$$
每处独立抽一位，给定真场的均值取
$$
       U_i=\frac{a}{4\log L}
              L_L\big(r^\Delta\Phi^{c(i)}(\chi_{r,i})\big),
               \qquad L^{-\gamma}\le a\le1 .                       \tag{3}
$$
$L_L$ 是[稀疏窗截断](scatter.md#固定设计)，在 $[-\log L,\log L]$ 等于恒等，模至多 $2\log L$。每处只读一个实数磁窗的截断信号，真窗的支撑互不相交。物理上先整体改用格距 $g$ 完全等价，此时表半边 $gL$、窗半径 $gL^{-s}/10$。参数要求
$$
                \boxed{\qquad \gamma+s\Delta<\tfrac32-\Delta ,
                    \qquad\gamma\ge0.\qquad}                      \tag{4}
$$

设目标 $X$ 是本节第一段的归一窗族，尺度可比于 $R$，各窗支在 $[-L/2,L/2]^3$。允许双分量的线性组合。指标可离散或连续，总测度至多 $P$，各分量的窗界相同。在每个输出位置、每个输入分量 $c$ 用线性算子
$$
        (Ty)_{f,c}=
             \frac{8\log L}{a r^\Delta}
                        \sum_{i\in\mathcal J_L,\ c(i)=c} f(i)y_i .
$$
按输出分量所需系数合并。由 (1) 及 Minkowski，
$$
 \begin{aligned}
       \|T\|_{\rm HS}&\le C\sqrt P\,L^{\gamma+s\Delta}
                              R^{\Delta-3/2}\log L,\\
       \big\|\|TU-X\|\big\|_p&\le C_p\sqrt P\,
             \big(L^{s\Delta}R^{\Delta-3/2}\log L+r/R\big).
 \end{aligned}                                                     \tag{5}
$$
因此若 $R\asymp L^{1-u},\ P\le C L^{2v}$，只需
$$
            v+\gamma+s\Delta<(1-u)(3/2-\Delta),\qquad v<1-u+s ,
                                                                    \tag{6}
$$
两项便都有固定负幂余量。由 (4) 可先选充分小的 $u,v>0$。

与[真实符号的每个前段](symbol.md#真实符号的每个前段)相同，给定真场，$n$ 位独立。$(5)$ 给出对任意固定 $J$，在概率至少 $1-C_J L^{-J}$ 的事件上，所有前段取实际位、后段取均值、另任意改动至多五个坐标的向量 $y$ 都有 $\|Ty-X\|\le1$。若 $X$ 是有限张量，允许在实际目标中将每个固定有限维组在 $\log M$ 截断，$M$ 是 $L$ 的固定正幂量级。因为单组固定坐标有一致次高斯尾，仍然可用同一好事件估计。常数对 (3) 中的单个振幅一致，无须在同一个样本上同时控制所有振幅。
