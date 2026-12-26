# 角流背景中的无迹应变与消失的混合接触

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，只假设[标准柱曲率](../../os/vector/twist.md)一致有界。按[无迹应变的形式展开](jet.md)取固定支撑半径 $r$ 的光滑局部无迹模板 $F_x$，要求内部 $O(2)$ 不变，各固定阶导数有统一界，允许逐点不同。以下各式都在全格自由态中，除特别注明外只论每个固定的形式系数。

正向格边 $e$ 上用
$$
   C_e=\cos D_e\theta,\qquad j_e=\beta_\chi\sin D_e\theta,
   \qquad P_a=\exp\sum_e\beta_\chi[\cos(D_e\theta-a_e)-C_e] .
$$
取支在 $Q_R$ 的复键表 $a$，反向取负，要求
$$
             |a_e|\le C/R,\qquad
           \left|\sum_{e\in\partial p}a_e\right|\le C/R^2
                     \quad(p\text{ 为每个定向单位方格}).
                                                                    \tag{1}
$$
只控制旋度，容许叠加快速振荡的梯度。对每个 $z\in x+Q_r$ 选一条从 $x$ 到 $z$ 的格路，长度统一有界，令 $\xi_x^a(z)$ 为沿该路的键表之和。定义
$$
     F_x^a(\theta)=F_x(\theta-\xi_x^a),\quad
        D^a=\sum_{x\in Q_R} h_x F_x^a,\quad
          |h_x|\le C/R,\qquad D=D^0.
$$
可在同一位置叠加固定多份这样的模板。对非解析模板，沿 $a$ 始终取形式 Taylor 系数。$M$ 是同文任意重叠的磁源，$Y$ 是 $Q_{(1+\vartheta)R}$ 外全部真角，$\vartheta>0$ 固定。则有
$$
 \boxed{\quad
   E\left[P_a e^M
       \left(\exp\{D^a-\tfrac12 E D^2-\tfrac16 E D^3\}-1\right)
                               \ \middle|\ Y\right]
                      =O_{L^1}(R^{-\delta}) .
        \quad}                                                       \tag{2}
$$
$\delta>0$ 可取只依赖小接线指数的固定数。这里 $\tfrac12 E D^2,\tfrac16 E D^3$ 均在零相位计算，**没有**应变与角流的混合补偿。该结论涵盖近邻键各向异性的真实相位偏移。若采用[未随背景变化的模板](jet.md)，则一般还要付混合接触。

## 一枚模板的混合接触

先在 $x=0$ 取 $F=F_0$，记 $j_i(y)=j_{(y,y+e_i)}$，$C_i$ 同理。令
$$
     \partial_i F=\left.\frac d{dt}
           F((\theta_z+t z_i)_{z\in Q_r})\right|_{t=0}.
$$
有绝对收敛的恒等式
$$
 \boxed{\quad
      \sum_{y,z} E[F j_i(y)j_l(z)]
          = E[\partial_i\partial_l F]
             +\mathbf1_{i=l}\,\beta_\chi
                           \sum_y\operatorname{Cov}(F,C_i(y)).
       \quad}                                                        \tag{3}
$$
左边由[含一枚无迹读数的三点和](jet.md#逐档计费)绝对收敛，且距离大于 $L$ 的绝对尾为 $O(L^{-\delta})$。右边的和由[两类单端幂](character.md#两色都为奇的插入与一般单端估计)与[无迹模板的五半次](tree.md#两个单端指数)绝对收敛。具体地在相距 $d$ 的两端，先各投到半径 $\lfloor d/32\rfloor$ 的真壳，再切出两只四倍自由盒，用多组删边。所得上界为 $C(1+d)^{-5/2-2\gamma}$，其中 $\gamma>1/2$ 为小接线指数。

取有限支撑的标量格表 $\phi,\psi$，$d\phi(e)=\phi(e^+)-\phi(e^-)$。由格角代换
$$
          E[P_{t d\phi+u d\psi}F]=E[F(\theta+t\phi+u\psi)] .
$$
取 $tu$ 系数得
$$
    E[F J(d\phi)J(d\psi)]-\beta_\chi\sum_e
            d\phi(e)d\psi(e)\operatorname{Cov}(F,C_e)
                  = E[\partial_\phi\partial_\psi F],
            \qquad J(a)=\sum_e a_e j_e .
$$
用了 $EF=0$。令 $\phi=z_i,\psi=z_l$ 在 $Q_L$ 上成立，向 $Q_{2L}$ 外平滑截到零，保持两份梯度有界。由绝对收敛送 $L\to\infty$，得到 (3)。

## 局部插入按系数次数分类

写
$$
          T=\log P_a+M,\qquad T'=T+D^a .
$$
对任一固定总阶，将两式内每一枚局部求和的读数减去全格均值，把减掉的常数单列。除了 $D,J(a),M$，其它插入均可按如下规则处理。

1. $P_a$ 对数中的二阶是 $-\frac12\beta_\chi\sum a_e^2 C_e$。三阶及以上仍只使用 $C_e$ 或 $j_e$，逐键系数模为 $O(R^{-l})$，$l$ 为阶数。
2. $D^a-D$ 中一份含 $l-1$ 个 $a$ 的项，包含在内的 $h$ 也计一次，故逐点系数模为 $O(R^{-l})$。读数仍为固定半径，中心化后有界，在全部自旋同时取负下不变。$l$ 偶时在内部镜反射 $\theta\mapsto-\theta$ 下变号。

凡 $l\ge2$，这类中心化叶在单端长 $s$ 时的预测费至多为 $C s^{-2\gamma}$，由[内部奇偶的单端界 (3)](character.md)。在[逐档计费](jet.md#逐档计费)中把相应系数指数取为 $l$，该叶的净增长为 $3-l-2\gamma\le 1-2\gamma<0$。非单叶组的奇偶性及计费不变，系数指数只可能增加。因而沿用该文的 Taylor 多项式归纳，可得
$$
  \begin{aligned}
       E\left[\frac{e^{T'}}{E e^{T'}}-
                     \frac{e^T}{E e^T}\ \middle|\ Y\right]
                                    &=O_{L^1}(R^{-\delta}),\\
       E\left[\frac{e^T}{E e^T}\ \middle|\ Y\right]
                                    &=O_{L^1}((1+\log R)^{C_m}) .
  \end{aligned}                                                     \tag{4}
$$
第二式 $m$ 是所取系数总阶。因每一枚额外标签本身至少一次，对固定阶只需有限种标签表。单个新标签单独预测时直接求和，得 $O(R^{3-l-2\gamma})$。

对 $\log E e^{T'}-\log E e^T$ 的连通矩，含 $D$ 或其修正的每个根以下的档均有固定负增益。根以上的档用 $3-\sum\beta_i$，其中 $\beta_i$ 是各标签的系数指数，磁腿至少 $3/2$。因此只剩总指数不超过三的情形。单个磁腿由同时反号消去。按内部镜反射，未修正的 $D$ 与 $J$ 及 $D^2$ 与 $J$ 不配对，$D$ 与 $D^a$ 的一次修正也不配对。一次修正本身均值为零，高于三次的单个确定项为 $O(R^{-1})$。整理后，
$$
 \begin{aligned}
     \log E e^{T'}-\log E e^T
       &=\tfrac12 E D^2+\tfrac16 E D^3+
             \tfrac12\sum_x h_x B_x(a)+O(R^{-\delta}),\\
     B_x(a)&= E[F_x J(a)^2]
          -\beta_\chi\sum_e a_e^2\operatorname{Cov}(F_x,C_e)\\
       &\hspace{8mm}
          -2E[(\partial_{\xi_x^a}F_x)J(a)]
                  +E[\partial_{\xi_x^a}^2F_x] .
 \end{aligned}                                                       \tag{5}
$$
式中的 $a,h,M$ 可分别带独立形式参数。

## 局部梯度与真旋度

对有限支撑的精确梯度 $a=d\phi$，任意格路均有 $\xi_x^a(z)=\phi(z)-\phi(x)$。故
$$
                 E[P_{t a}F_x^{t a}]=E F_x=0 .
$$
二阶导数给 $B_x(a)=0$。还需在 (1) 的非梯度下估计误差。

对每个 $x$ 单独取 $L=\lfloor R^{1/2}\rfloor$。从 $x$ 到任意 $z\in x+Q_{2L}$ 沿三个坐标依次行走，令 $\phi_x(z)$ 为键表之和。把 $\phi_x$ 乘以一个在 $x+Q_L$ 上为一、在 $x+Q_{2L}$ 外为零、梯度至多 $C/L$ 的截断，所得梯度记为 $\tilde a$。则
$$
     \|\tilde a\|_\infty\le C/R,\qquad
     \sup_{e\subset x+Q_L}|a_e-\tilde a_e|\le C L/R^2 .
$$
确实，相邻两条坐标路及末尾一键围成的回路，交换该键与余下坐标段时只扫过 $O(L)$ 个单位格。外圈另用 $|\phi_x|\le C L/R$。模板上的任意指定短路也都在内圈内。

(5) 中第一、二项使用 (3) 前述的绝对尾。第三项中 $\partial_{\xi_x^a}F_x$ 是有界个固定半径的两色同时反号不变读数的线性组合，系数 $O(R^{-1})$，这些读数均为内部镜奇。与远处 $j_e$ 的绝对配对至多为 $C R^{-1}(1+d)^{-2\gamma-2}$，由两端分别用 $2\gamma$ 与[角流单端二次](jet.md#每一局部组仍居中)得出。因 $2\gamma>1$，也有严格幂的可和尾。故对某个 $\epsilon>0$，
$$
            |B_x(a)|=|B_x(a)-B_x(\tilde a)|
                      \le C R^{-2}(L/R+L^{-\epsilon}).
$$
在 $x$ 上乘 $h_x$ 求和仍有严格负幂，故 (5) 中的混合项消失。

## 去掉归一化

还要控制 $E e^T$。同一连通矩估计在根以下各档给非正指数，根以上只有一、二阶可能有正增长。其中 $J,M$ 一阶都为零，$J M$ 也因共同反号为零。$M^2$ 已由磁单位控制。余下的二阶是
$$
             E J(a)^2-\sum_e\beta_\chi a_e^2 E C_e
                              =-E(a\cdot I)^2
$$
的二分之一，$I$ 为无源净整数流。即使在 (1) 的旋度条件下，右端也有一致界。按[净流的频率权](../screen/source.md#纯流的随机分布)，中点约定中的协方差符号 $\widehat K(p)$ 满足
$$
      \|\widehat K(p)\|\le C|p|,\qquad \widehat K(p)w(p)=0,
                           \quad w_i(p)=2\sin(p_i/2).
$$
令 $a_\perp$ 为 $\widehat a$ 逐频率在 $w^\perp$ 的正交投影，$p=0$ 处任取。因 $|w|\asymp|p|$，Parseval 及 Cauchy 给
$$
 \begin{aligned}
        E|a\cdot I|^2
              &\le C\int |w|\,|a_\perp|^2
               \le C\|a\|_{\ell^2}\|\mathrm d a\|_{\ell^2}
               \le C .
 \end{aligned}
$$
这里 $\mathrm d a$ 为 (1) 的有向方格和，Fourier 符号按格面中点记为 $\mathrm i w\wedge\widehat a$。

所以 $\log E e^T$ 及 $E e^T$ 的任何固定系数均至多为对数的固定幂。把 (5) 代入 (4)，余项的对数幂由减小 $\delta$ 吸收，即证 (2)。若 (1) 加强为固定的 $C^1$ 连续一形式在格边上的积分，则[相位与磁源的整泛函](../screen/source.md)已给出各阶一致常数。这里没有由形式展开推出在实的非零应变参数处 (2) 成立。
