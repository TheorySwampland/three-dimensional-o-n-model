# 中心化点积的全阶比较

有限零场铁磁 XY 图上取 $X_i=\cos\theta_i$，$Y_i=\sin\theta_i$，以及一个实对称矩阵 $R$。写 $G_{ij}=\mathbb E\cos(\theta_i-\theta_j)$，
$$
 T_R=\sum_{ij}R_{ij}\cos(\theta_i-\theta_j),\qquad
 A_R=\sum_{ij}R_{ij}\cos(\theta_i+\theta_j).
$$
$T_R$ 是整体旋转下的标量，$A_R$ 是荷二读数的实部。用撇号表示独立副本，令 $|R|$ 为逐项绝对值。下面的比较在有限窗口中可传至零场自由极限。

## 两份的差

对任意整数 $k\ge1$，
$$
 \boxed{\quad
 \mathbb E(T_R-\mathbb ET_R)^{2k}
 \le\mathbb E(T_R-T'_R)^{2k}
 \le\mathbb E(A_{|R|}-A'_{|R|})^{2k} .
 \quad}                                                               \tag{1}
$$
左边用条件 Jensen。右边在二阶时给出[能量与荷二的比较](../embedding/energy.md#精确比较)。同一个证明也给不同矩阵的乘积比较。任取 $k\ge1$ 个实对称矩阵 $R_j$，另取有限个单点和或差 $W_a=X_{i_a}\pm X'_{i_a}$，则
$$
 \left|\mathbb E\prod_{j=1}^k(T_{R_j}-T'_{R_j})\prod_a W_a\right|
 \le\mathbb E\prod_{j=1}^k(A_{|R_j|}-A'_{|R_j|})\prod_a W_a .              \tag{2}
$$
因而允许用非负磁窗替换单点。还可在两边同时乘入任意个 $A_{H_j}-A'_{H_j}$，这里要求 $H_j$ 逐项非负。

**证明。** 先把矩阵逐项展开，选择每一个带标记的端点对。令
$$
 \theta=\alpha+\delta,\qquad \theta'=\alpha-\delta .
$$
逐点独立的两套 Haar 角推前仍为两套独立 Haar 角。双份的 Gibbs 指数成为
$$
 2\sum_{\{i,j\}}J_{ij}\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j).
$$
对每条边按重数展开，系数非负。一个点积差插入给
$-2\sin(\alpha_i-\alpha_j)\sin(\delta_i-\delta_j)$，换成荷二差插入时只须将两处角减法换成角加法。磁和给 $2\cos\alpha_i\cos\delta_i$，磁差给 $-2\sin\alpha_i\sin\delta_i$。固定重数后，两套角积分相同，故读数为一层积分的平方乘常数。常数可能出现的负号来自正弦因子的总数，但为奇数时单层积分由整体反射等于零。

单层把 $e(\alpha_i)=(\cos\alpha_i,\sin\alpha_i)^\mathsf T$ 当作实向量。普通边收缩恒等矩阵，正弦差与正弦和分别收缩
$$
 J_*=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 K_*=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
磁端固定为第一或第二坐标向量。每点的均匀圆周矩可按半边完全配对求和，度数 $2d$ 时每种配对系数 $1/(2^d d!)$，由标准二维高斯拆成半径和方向得到。奇数度项为零。固定所有配对后，每条闭圈读一个矩阵乘积的迹，每条开链读两个指定端点坐标间的矩阵元，逆向经过矩阵时使用转置。因 $|J_*|=K_*$ 逐项成立，且所有其余矩阵和端向量逐项非负，取绝对值后至多为所有 $J_*$ 换成 $K_*$ 的读数。这个比较允许同点端头和任意次数的重复边。对配对求和、平方、再按重数求和即得 (2)。

底图还可加非负实纵场 $\sum_i h_i X_i$。双份额外项为 $2h_i\cos\alpha_i\cos\delta_i$，展开后仍为非负端向量，所以上述证明同样适用。以下指数矩界回到零场。

## 指数矩

若 $K=G^{1/2}|R|G^{1/2}$，$\operatorname{tr}K^2\le C$，则某个只依赖 $C$ 的 $t_0>0$ 满足
$$
 \sup\mathbb E\exp\{t_0|T_R-\mathbb ET_R|\}<\infty .                     \tag{3}
$$
确实由 (1) 的偶次幂级数及两份独立性，
$$
 \mathbb E\cosh(t(T_R-\mathbb E T_R))
 \le (\mathbb E e^{t A_{|R|}})^2
 \le \det(I-t^2 K^2)^{-1}.
$$
第一步还用整体旋转使 $A_{|R|}$ 对称。第二步用[复 Wick 比较](../loop/overlap.md#极点以内)换成协方差为 $G$ 的圆高斯，再将实对称 $K$ 对角化。取 $t_0\sqrt C\le 1/2$ 即得 (3)。

例如 $b=\|G\|_{\rm HS}$，若 $\max_i\sum_j |R_{ij}|\le C_0/b$，则 $\operatorname{tr} K^2\le C_0^2$，用 Hilbert–Schmidt 的 Cauchy 和 $|R|$ 的算子范数上界即可。此时无须假设 $\mathbb E T_R$ 有界。估计 (3) 不保留取矩阵绝对值前的符号消去，所以还不能直接用于[块内高通方差判据](../dimer-hit/highpass.md)。


## 反号荷扰动下高阶累积量的首个可能阶数

设一列 $n$ 点窗口满足[常数窗条件](easy.md)，具体为
$$
 b=\|G\|_{\rm HS},\qquad
 n^{-1}\sum_{ij}G_{ij}\ge c b,\qquad \max_i\sum_j G_{ij}^2\le C b^2/n .
$$
设常数窗 $M=\sum_i f_i z_i$，$f_i=(\sum_{jk}G_{jk})^{-1/2}$，趋于标准复圆高斯。磁读数 $L$ 可取自任意固定有限个系数逐项至多 $C f_i$ 的实线性组合，允许两个分量及符号。能量读数取任意固定有限个 $E_j=T_{R_j}-\mathbb ET_{R_j}$，其中实对称矩阵 $R_j$ 的绝对行和至多 $C/b$，位置不限。则对偶数 $m\ge4$ 和 $0\le k<m$，
$$
 \boxed{\quad
 \lim\kappa(L_1,\ldots,L_m,E_1,\ldots,E_k)=0 .
 \quad}                                                               \tag{4}
$$
各腿可重复。奇数 $m$ 总由整体反号为零。这意味着在任何联合极限中，小的实能量倾斜 $e^{\lambda E}$ 下 $m$ 阶磁累积量为 $O(\lambda^m)$，特别是负四阶累积量至多在四阶才开始增长。这里不要求扰动边在原图中已有铁磁作用，亦不控制端点间的距离。

**证明。** 先用同一非负纵窗 $F=\sum a_i X_i$，$0\le a_i\le C f_i$，以及同一逐项非负矩阵 $R$。写 $E=T_R-\mathbb E T_R$，$A=A_R$。由 (3)、磁窗与荷二窗的[指数上界](exchange.md#一致可积与倾斜独立)，可取共同联合极限，记号不变。对所有实 $s$，在
$$
 P(s,\lambda)=\log\mathbb E e^{sF+\lambda E}-\log\mathbb E e^{\lambda E}
$$
中，$\lambda$ 可在零附近作解析展开，解析半径允许依赖 $s$。在 $s=0$ 附近有共同的双变量解析邻域。

对小的正 $\lambda$，有限图上相当于增加非负普通边。由[实对称表示](easy.md#两源的实对称表示)，或直接由 Lee–Yang 乘积，传极限后
$$
 D(\lambda)=-\partial_s^4P(0,\lambda)\ge0,\qquad
 |\partial_s^{2r}P(0,\lambda)|\le(2r-1)!(D(\lambda)/6)^{r/2},
 \quad r\ge2 .
$$
因 $D(0)=0$，有 $D(\lambda)=O(\lambda)$。于是对每个固定 $k\ge1$，$\partial_\lambda^k P(s,0)$ 是 $s$ 的至多 $4k$ 次偶多项式。事实上 $r>2k$ 的所有系数均为零。局部恒等式沿实 $s$ 解析延拓到整条实轴。

记 $\mathbb E_s$ 是磁倾斜 $e^{sF}$ 下的期望，先对 $s\ge0$。由 (1) 在非负实场下的版本，
$$
 \mathbb E_s|E-\mathbb E_s E|^{2l}
 \le\mathbb E_{s,s}(A-A')^{2l}.
$$
比较先在有限图上成立，再传至相同极限。由[同号荷的高斯传播](phase/mixed.md)，对小的实 $u$，
$$
 \log\mathbb E_s e^{uA}=\log\mathbb E e^{uA}
           +\tfrac12 s^2(\mathbb E_u F^2-\mathbb E F^2),
$$
右边的下标 $u$ 只代表 $e^{uA}$ 的倾斜。故 $\mathbb E_{s,s}(A-A')^{2l}=O_l((1+s)^{2l})$，按矩与累积量关系，每个非零因子至少用两个腿，而每个因子至多二次。由 Hölder 对每个 $k\ge2$ 立得
$$
 |\partial_\lambda^k P(s,0)|=|\kappa_{k,s}(E)-\kappa_{k,0}(E)|
 \le C_k(1+s)^k .                                                     \tag{5}
$$
对 $k=1$，在 (2) 的两份上分别放 $sF$ 与零场，即将 $sF$ 写成磁和与磁差各一半。按非负指数级数求和得
$$
 |\mathbb E_s E-\mathbb E E|\le\mathbb E_s A-\mathbb E A=O(s^2).
$$
所以最初的多项式次数可降到 $\max(k,2)$。取 $m>k$ 且 $m\ge4$ 即得 (4) 的纵向部分。

对同时含两个分量的磁腿，先让 $F$ 是非负实窗且旋转全部分量，可得共线的结论。但只有共同转角还不能分离任意各腿。为此采用[非负荷系数的形式倾斜](phase/mixed.md#非负荷系数的形式倾斜)，把 $F$ 改成 $\sum_i(a_i z_i+c_i\bar z_i)$，$a,c$ 逐项非负。在 $s=0$ 附近及小正 $\lambda$ 仍有完全相同的实对称迹估计，故多项式次数最初仍至多 $4k$。下面说明如何在这个形式源下保留次数降低。


实际上无须在形式源上直接使用磁和磁差比较。已证的纵向部分以 $F=\operatorname{Re}M$ 给出
$D_{\operatorname{Re}M}(\lambda)=O(\lambda^4)$。对小正 $\lambda$，有限图仍是普通零外场 XY。因此任意这样的形式源，取 $0\le a_i,c_i\le C f_i$，在同一 $\lambda$ 下有
$$
 0\le D_F(\lambda)\le (2C)^4 D_{\operatorname{Re}M}(\lambda),
$$
因为展开四腿后只有两正两负荷，且逐个未乘权的亏损非负。这一比较传至极限。故
$|\partial_s^{2r}P_F(0,\lambda)|=O(\lambda^{2r})$，$r\ge2$，直接得到低于 $2r$ 次的所有消失结论。对各个试验窗和非负矩阵取正线性组合，在一个固定开立方体上按各系数作多项式恒等，得到混合结论。一般实对称矩阵按正负部拆开，磁腿按两种荷的系数线性展开。任意联合极限上都有 (4)，所以沿原序列成立。


## 再加入任意同号荷

(4) 左边允许再插入任意固定数量的 $z^\mathsf T S z$ 或其共轭，$S$ 为复对称矩阵且绝对行和 $O(1/b)$。消失条件 $k<m$ 中的 $k$ 仍只计反号荷的能量次数。

为证此事，先在有限图施加小的非负 $\lambda E$。所得点积矩阵记为 $G_\lambda$。有逐项估计
$$
 G\le G_\lambda\le G(I-2\lambda R G)^{-1}.
$$
第一式由 Ginibre。第二式由
$0\le \partial_\lambda G_\lambda\le 2G_\lambda R G_\lambda$
与逐项比较得到，导数用四腿复 Wick 上界减去直接配对，松弛一个因子二。可在共同的有界区间用积分方程控制正部之差再作 Grönwall，右边的非负幂级数在 $2\lambda\|R\|_{\rm op} b<1$ 内收敛。因此 $\|G_\lambda\|_{\rm HS}\asymp b$ 且
$\max_i\|e_i^\mathsf T G_\lambda\|_2\lesssim b/\sqrt n$，常数窗均值下界仍在。新的零场图上磁窗亏损未必趋零，但[同号荷传播的不等式](phase/mixed.md#传播与联合高斯)只需这些二点界和有限图的原始亏损。故以有限个非负矩阵和形式磁源系数作正线性组合，另作小正参数同号倾斜时，形式磁源负四阶量仍至多为固定倍数的 $D_{\operatorname{Re}M}(\lambda)$，相应 $m$ 阶磁累积量至多为其 $m/4$ 次幂的常数倍。所有原始窗的指数矩在 (3) 和[同号荷比较](phase/mixed.md)下一致有界，可传至共同极限。由 $D_{\operatorname{Re}M}(\lambda)=O(\lambda^4)$，对固定小正的同号参数得 $O(\lambda^m)$。于是对能量参数低于 $m$ 次的导数在同号正参数开集恒零，再延拓、取导、极化如上即可。
