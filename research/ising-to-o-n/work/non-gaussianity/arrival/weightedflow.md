# 磁窗的正梯度必须集中在小概率事件上

**研究推导，待复核。** 在[符号热浴冻结](../cascade/glauber.md)的条件下，对单点可逆生成元求一份有界时间的原函数。它的每个单点梯度都是非负的。这些梯度在磁窗附近的二阶质量必须比 $R^2$ 大任意倍，但按点先取均值再平方，所得质量只有 $O(R^3g_R)$。同时，围绕梯度所在的点，把其它位置的翻转速率乘以距离平方，得到的梯度能量与其二阶质量之比仍有统一上界。这里的均值对绝对值及条件符号都取平均，距离权只作用在符号更新上。

## 取到第一次固定的亏损

采用[三维磁窗](../cascade/glauber.md#三维磁窗)的最近邻、周期磁化率端点、W、纯牛顿平台可积纪录和全部符号约定。取非负非零光滑紧支 $v$，写
$$
         M=\sum_i f_i\sigma_i,\qquad
              f_i=\sqrt2\,|s_i^X|v(i/R)/(R^3\sqrt{g_R}).
$$
$\mathbb E$ 平均所有轴的绝对值，$\langle\cdot\rangle$ 给定它们后平均 $X$ 轴的条件符号，$\langle\cdot\rangle_{-i}$ 表[去掉一个位置](../cascade/glauber.md#一张有限-ising-图)后仍用原分母的正积分。置
$$
       P_t=e^{-t\mathcal L},\qquad
                    \mathcal L=\sum_i \nabla_i^*\nabla_i .
$$
在每个有限周期图上，用确定的 $T$ 使
$$
       \mathbb E\langle M(M-P_T M)\rangle
                          =\tfrac12\mathbb E\langle M^2\rangle .
$$
该时间存在，因为每份条件图不可约，$M$ 给定绝对值的均值为零，左边连续并递增到全方差。由[冻结式 (5)](../cascade/glauber.md#三维磁窗)，先送周期图热力学极限再送格距时，$T/R^2$ 的下极限为无穷。记
$$
       U=\int_0^T P_tM\,dt,\qquad F_i=\nabla_i U,\qquad
       e_i=\mathbb E\langle F_i^2\rangle_{-i},\quad
       h_i=\mathbb E\langle F_i\rangle_{-i}.
$$
保序性给 $F_i\ge0$。在周期格图上用最短距离 $d$，取 $\rho_i=\exp[-d(i,0)/R]$。则
$$
     \boxed{\quad
        \frac{E_R}{R^2}\longrightarrow\infty,\qquad
        E_R=\sum_i\rho_i e_i,\qquad
        \limsup_{\mathrm{体积}}\sum_i\rho_i h_i^2
                                   \le C_v R^3g_R .
          \quad}                                                    \tag{1}
$$
第一式仍按上述次序读下极限。

确实在[有限时间提升 (2)](../cascade/glauber.md#有限时刻的提升)中用紧支 $a$，在 $v$ 的支撑附近取第一坐标。记 $D_i=\nabla_i^*F_i$。在该页的[平方恒等式 (1)](../cascade/glauber.md#一张有限-ising-图)中只在 $a_i-a_j\ne0$ 的最近邻边需要上控正项。这些点都在一座固定比例大盒内，$\rho_i$ 有固定正下界，故有
$$
            \mathbb E\left\langle\left(\sum_i a_i D_i\right)^2\right\rangle
                     \lesssim_v 1+R^{-2} E_R .
$$
若 $E_R/R^2$ 沿子列有界，用[随机测试 (6)](../cascade/glauber.md#三维磁窗)即得该列上时间 $T$ 的亏损趋零，与选择矛盾。

其次，按分部及 FKG，
$$
      0\le\langle F_i\rangle_{-i}
             =\langle \sigma_i(M-P_T M)\rangle
             \le\langle \sigma_i M\rangle .
$$
对 $j\ne i$，在整个球面模型中有
$$
           0\le\mathbb E_{\rm spin}[\sigma_i s_j^X]
                         \le C\mathbb E_{\rm spin}[s_i^X s_j^X] .
$$
确实先把 $i$ 外各位置的 $X$ 符号暂时留着不积，固定外面各轴绝对值及外面其它轴的符号。将 $i$ 的球面先验分解为 $a=|s_i^X|$、本点符号与其它轴。其余轴同邻点的作用在给定 $a$ 下积分后给出介于两个固定正数之间的权，不读外面 $X$ 符号。本点符号的积分在左侧给
$\sinh(\beta_* a\sum_{k\sim i}|s_k^X|\sigma_k)$，
右侧另乘 $a$。逐项展开，每个单项式乘 $s_j^X$ 后，在去掉 $i$ 的零场铁磁符号图上的积分非负。把 $a^l$ 换成 $a^{l+1}$ 时，先验积分之比有一致正下界，因为对任意 $[0,1]$ 上的概率律有 $\mathbf E a^{l+1}\ge\mathbf E a^l\,\mathbf E a$。故得此比较，同点也直接成立。于是
$$
              h_i\lesssim \mathbb E_{\rm spin}[s_i^X M].
$$
在热力学极限用[普通增长 (1)](../twoplane/regular.md#结论)及轴值单调性，右边至多 $C_v\sqrt{g_R}$，在所有位置上一致。取极限时先固定 $R$，用 $h_i\le\|M\|_2$ 和指数空间尾去掉远处。这样得到 (1) 的末式。

## 距离平方加权的混合梯度

有绝对上界
$$
 \boxed{\qquad
     \sum_i \rho_i\sum_{j\ne i}
              (d(i,j)^2\wedge R^2)
                     \mathbb E\langle(\nabla_j F_i)^2\rangle_{-ij}
                  \le C(E_R+R^2).
       \qquad}                                                      \tag{2}
$$
常数只依赖固定模型和磁窗。取平稳高斯表 $\zeta_i$，每个格点方差一，令 $a_i=\sqrt{\rho_i}\zeta_i$。选取使
$$
          \mathbf E_\zeta(a_i-a_j)^2
                \asymp(\rho_i+\rho_j)\min(1,d(i,j)^2/R^2).
$$
例如在边长 $2L$ 的周期图上，用独立实标准高斯 $A_l,B_l$，$1\le l\le3$，先构造欧氏向量
$$
        p(i)=\frac{L}{R}\left(
                 \cos(\pi i_l/L),\sin(\pi i_l/L)\right)_{l=1}^3 .
$$
取协方差 $e^{-|p(i)-p(j)|^2/2}$ 的高斯表即可。核的半正定性由六个高斯变量给出的特征函数得到。弦长与短弧可比，且 $|\log\rho_i-\log\rho_j|\le d(i,j)/R$，这就给出所需的双向界。

在同一[平方恒等式 (1)](../cascade/glauber.md#一张有限-ising-图)中对该独立表取平均。左边非负，第一项由保序性及 $\mathbf E_\zeta a_i^2=\rho_i\le1$ 至多是
$\mathbb E\langle M(M-P_T M)\rangle\lesssim1$。
第二项只在最近邻出现，用 $\sinh J$ 一致有界及补回相邻点前后的固定因子比较，至多是 $C E_R/R^2$。最后一项非正，用 $\cosh J\ge1$ 移项即得 (2)。

## 一份集中性要求

用 $\mathbb E\langle\cdot\rangle_{-i}$ 的总质量归一成 $\nu_i$，该质量由 $\cosh h_i^{\rm loc}$ 的统一界在两个正的固定常数之间，这里的 $h_i^{\rm loc}$ 是局部 Ising 场。于是对任意正数 $B_R$ 满足 $B_R^2 R^3 g_R=o(E_R)$，有
$$
    \frac1{E_R}\sum_i\rho_i\,\mathbb E
      \left\langle F_i^2\mathbf1_{\{F_i\le B_R\sqrt{g_R}\}}\right\rangle_{-i}
                                                           \to0 .
$$
在每个点，超过门槛的 $\nu_i$ 概率在热力学上极限中至多 $C_v/B_R$。只需使用 $F_i\ge0$ 和 (1) 中的均值上界。由[普通红外上界](../../continuity/endpoint.md#方差单位和场) $R g_R\lesssim1$，可取趋于无穷的 $B_R$，例如沿任意取到 (1) 的有限图对角列充分慢地增长。

特别地，若对这些 $F_i$ 能证明任意小的 $\epsilon>0$ 下有
$$
      E_R\le C_\epsilon\sum_i\rho_i h_i^2
                 +\epsilon\sum_i\rho_i\sum_{j\ne i}(d(i,j)^2\wedge R^2)
                         \mathbb E\langle(\nabla_j F_i)^2\rangle_{-ij},
$$
就与 (1)、(2) 冲突。这个检验涉及从全部符号和绝对值的联合一阶矩到二阶矩的比较，不能直接使用固定绝对值后的符号 Poincaré 不等式。上面的混合梯度界还没有控制只由绝对值造成的集中，也没有给出此比较。
