# 正交扭角和分离面弱场

本页取有限铁磁 XY 图。先证一个带背景场的混合压强界。它允许在三维把全固定平板移到一系列趋零的内层场，损失与单臂磁化成正比。这里的场还没有降到临界磁窗归一化的量级。

## 混合压强

纵场 $h\ge0$ 的配分函数为 $Z(h)$，$P(h)=\log Z(h)$。取不交的三组源 $L,W,H\ge0$，其名称也表示对应的支撑。定义
$$
 \begin{aligned}
 F(L,H\mid W)&=P(W+L+H)+P(W)-P(W+L)-P(W+H),\\
 T(A,B)&=A^{\mathsf T} K_{A+B}B,
 \qquad K_h(i,j)=\langle Y_iY_j\rangle_h .
 \end{aligned}
$$
这里 $X_i=\cos\theta_i,Y_i=\sin\theta_i$。假定 $W$ 分离 $L,H$，即任一相关路径都要经过 $W$。令 $D$ 控制 $W$ 上各点的内边耦合之和，$0<v\le W_i\le1$ 于 $W$，记
$$
 m=\max_{j\in W}\langle X_j\rangle_H .
$$
则有
$$
 \boxed{\quad 0\le F(L,H\mid W)\le
 C_D\frac m v\big[T(L,W+H)+T(H,W+L)\big].\quad}                         \tag{1}
$$
允许对 $L,H$ 的场强取无穷极限。若在 $W$ 处还可估计到一批其他点的横向响应，则 $v$ 可换成下文 (8) 的较大分母。

## 对转角求导

$W,L$ 的角为零，$H$ 的角为 $\theta\in[0,\pi/2]$，下标 $\theta$ 表示这一模型。写
$$
 D_\theta(A,H)=\log Z(A+H)-\log Z(A+H_\theta).
$$
这里 $H_\theta$ 专指相应平面向量场。正交 Ginibre 比较给
$$
 0\le F(L,H\mid W)
 \le D_{\pi/2}(W+L,H)-D_{\pi/2}(W,H).                              \tag{2}
$$
确实，$L$ 和 $W$ 沿 $X$，加上沿 $Y$ 的 $H$ 只会减小沿 $X$ 增加 $L$ 的对数配分增量。下界来自平行场比较。对两分量的任意非负场仍能用这里的正交比较。给定各点 $X^2$，两组符号分别是带非负场的铁磁 Ising，条件 $X$ 磁化随各点 $X^2$ 增，条件 $Y$ 磁化随之减。振幅边缘密度为两个 Ising 配分函数之积乘独立弧正弦律，两因子均满足格条件，由 Ising 的 GKS 对不同点的幅度求交叉导数可见。由 FKG 得异色磁化之间的协方差非正。另见[正场与分离源](../lee/response.md#正场与分离源)。

整体旋转后微分有 $D'_\theta(A,H)=\sum_i A_i\langle Y_i\rangle_{A+H_\theta}$。从 $W$ 增加 $L$ 时，$W$ 上 $Y$ 磁化只会减小。因此
$$
 D'_\theta(W+L,H)-D'_\theta(W,H)
 \le \sum_i L_i\langle Y_i\rangle_{\theta}.                           \tag{3}
$$

## 转角存在时的首达

在 $\theta$ 模型中用[有标记开路展开](../lee/screen.md)的球面偶矩配对。每个闭迹给 $2$，每个源间开迹按两端方向内积给权。所有这些内积非负。记 $N_{LW}$ 是两端分别来自 $L,W$ 的开迹数。

沿用[首达递推](../lee/phase/stop.md)，用 $p\in[0,1]^V$ 将耦合换为 $p_i p_j J_{ij}$，各点的平面场乘 $p_i$。对出发点 $i$，插一条额外腿，要求它的搭档外腿来自某组源 $A$。这条特定开迹省去两端方向内积，搭档场的量值仍计入。除以相应配分函数后记为 $U_A(p,i;\theta)$。于是
$$
 \langle Y_i\rangle_{p,\theta}=\sin\theta\,U_H(p,i;\theta),\qquad
 \mathbb E_\theta N_{LW}=\sum_i L_i U_W(\mathbf1,i;\theta).               \tag{4}
$$
第二式把某条 $L$ 腿标记出来，用它消去指数阶乘的一阶因子，且 $L,W$ 两方向内积为一。

写 $p'$ 为仅把 $p_i$ 乘上 $\sqrt s$ 的向量，$R_\theta=Z_{p'}(\theta)/Z_p(\theta)$。沿标记的那条迹先走一步或当场接到 $A$，得到
$$
 U_A(p,i;\theta)=\frac{p_i}2\int_0^1 R_\theta
 \left[A_i+\sum_{j}p_jJ_{ij} U_A(p',j;\theta)\right]ds.               \tag{5}
$$
在这一步中，若原点余下 $2a$ 条半边，配对分母之比是 $1/[2(a+1)]=\tfrac12\int_0^1s^a ds$，正是所有余下半边各乘 $\sqrt s$。这也解释了回访时的缩放。整条路径展开是绝对收敛的非负级数，按首次到达分组即可。若需直接控制余项，规定 $k_x$ 次访问后，削弱积分带有 $1/k_x!$，路径长 $l$ 时 $1/\prod_x k_x!\le |V|^{l+1}/(l+1)!$，配分比有界。

对 $A=W,H$ 使用完全相同的传播项，从 $L_i$ 质量出发，到 $W$ 的首达点 $j$ 时停止。由分离性，停下前的局部项都为零。首达时 $p_j=1$，加在 $j$ 的场只有 $W_j$。所以在每个首达历史下
$$
 \begin{aligned}
 \sin\theta\,U_H(p,j;\theta)
    &=\langle Y_j\rangle_{p,\theta}\le m,\\
 U_W(p,j;\theta)&\ge \tfrac12 v e^{-D-1}.
 \end{aligned}                                                         \tag{6}
$$
第一行先去掉全部 $X$ 场，再把所有耦合和 $Y$ 场增到无削弱的 $H$，使用正交比较及 Ginibre。第二行只保留 (5) 中当场停止的一项，$R_\theta\ge e^{-D-1}$ 来自逐个构形的能量差。对共同的首达测度积分，得
$$
 \sum_i L_i\langle Y_i\rangle_\theta
 \le 2e^{D+1}\frac{m}{v}\,\mathbb E_\theta N_{LW}.                      \tag{7}
$$

更一般地，若有 $b>0$ 使所有首达历史都满足
$$
 \sum_{z\in W} W_z K_{p,0}(j,z)\ge b,                                  \tag{8}
$$
可在 (7) 中把 $2e^{D+1}/v$ 换成 $1/b$。此处 $K_{p,0}$ 是同一削弱图中全部外场对齐时的横向核，首达时整个 $W$ 尚未削弱。确实，[任意实偏移单调性](../lee/phase/rayleigh.md)给每次 $R_\theta\ge R_0$。逐项比较 (5) 的路径权便有 $U_W(p,j;\theta)\ge U_W(p,j;0)$，后者正是 (8) 的左边。

## 倾斜配对中的开迹数

不能直接用零角均值放大 (7) 右侧。取固定 $a>0$，$c=\log\cosh a$。按角零的配对概率取期望，则
$$
 e^{c\mathbb E_\theta N_{LW}}
 \le\mathbb E_\theta e^{cN_{LW}}
 =\frac{\mathbb E_0[(\cos\theta)^{N_{LH}+N_{WH}}
                             (\cosh a)^{N_{LW}}]}
        {\mathbb E_0[(\cos\theta)^{N_{LH}+N_{WH}}]} .
$$
分子以 $\mathbb E_0[(\cosh a)^{N_{LW}+N_{LH}}]$ 放大，这是 $L$ 对 $W+H$ 转纯虚角 $a$ 的配分比。分母是 $H$ 对另两端转实角 $\theta$ 的配分比。由[相对角零点乘积](../lee/phase/angle.md)，有
$$
 c\mathbb E_\theta N_{LW}
 \le (\cosh a-1)T(L,W+H)+2\log(2)T(H,W+L).                             \tag{9}
$$
这一步的两个相对角都只涉及两组方向，开迹相互独立没有用到。固定 $a=1$，合并 (2)、(3)、(7)、(9) 就证明了 (1)。

## 全固定平板的替代

在[剩余力](force.md)的自由截面平稳柱上，令 $L,H$ 为相距 $n$ 的两层全固定，记 $D_n$ 为对齐配分相对于两端首态的对数。它就是 $F(L,H\mid0)$，可先在外接长柱和有限场上证明，再取极限。令 $W_r^+$ 为半径 $r$ 自由立方体外顶点全锁到正向时的中心磁化。取 $2k<n$，$W$ 为离 $H$ 距离 $k$ 的内层，场强 $v\le1$。恒等式与同色正性给
$$
 F(L,H\mid0)\le F(L,W\mid0)+F(L,H\mid W).
$$
在 (1) 中 $m\le W_{k-1}^+$，两个曲率分别不超过 $t_{n-k}$ 和 $t_k$。例如，要放大 $T(L,W+H)$，把 $W$ 的场送至无穷，切断 $W$ 后的部分即无贡献。再在离 $L$ 距离 $k$ 处取另一内层 $W'$，同样强度，交换左右重做。此时原来的 $W$ 成为普通远源，曲率不超过 $t_{n-2k},t_k$。于是
$$
 D_n\le F(W',W\mid0)+
 C_\beta\frac{W^+_{k-1}}v(t_{n-2k}+t_k).                               \tag{10}
$$
反过来 $F(W',W\mid0)\le D_{n-2k}$，只须增场。取横截面热力学极限，上式按面积保留，$D,t$ 换成 $d,s$。例如二进纪录 $x_n=n^2s_n$ 上取 $k=n/4$ 时，误差至多 $C_\beta (W^+_{k-1}/v)s_n$。若 $W^+_r\to0$，可取 $v=\sqrt{W^+_{k-1}}$，从而以趋零的场强得到 $o(s_n)$ 的误差。此处只声称内移后的上界。内移的压强差以及弱场混合项本身都还需估计，单由 (10) 没有得到临界 $n^3\Pi_n$ 有界。

## 不改层距的结论

令 $f_n(v)$ 为平稳柱内相距 $n$ 的两层各加 $v$ 场时，$F$ 除以面积的极限。若不先取这个极限，下述上界对任一上、下极限仍成立。其存在可由有限外接柱的增边比较得到。确实，$P(h)-P(0)$ 对添边和增边单调，固定长度后任意自由横截面可平铺，故其单位面积热力学极限为自由方截面上确界。对外接长度和截面取上确界的次序可交换。四项差分别用此结论即可。

对 (10) 用长度 $n+2k$，中间两层距离恰为 $n$。由 $d_n-d_{n+2k}\le2k\Pi_n\le C (k/n)s_{n/2}$，得到二进 $n\ge4$、二进 $1\le k<n$ 时
$$
 0\le d_n-f_n(v)\le C_\beta\left[
             \frac{k}n s_{n/2}+\frac{W^+_{k-1}}v s_k\right].           \tag{11}
$$
这把层的移动误差换成已知的剩余力粗界。特别地，在 $x_n$ 的二进严格纪录上取 $k=n/2^j\ge2$，有
$$
 0\le\frac{d_n-f_n(v)}{s_n}
 \le C_\beta\left(2^{-j}+4^j W^+_{k-1}/v\right).
$$
只要 $W^+_r\to0$，每个固定 $v>0$ 都有左端沿无界纪录趋零，甚至可以取某一列 $v_n\downarrow0$。这是在原长度上对齐压强的**双向**近似。更一般地，任取 $R$ 上 $X_R^*=\max_{r=2^l\le R}x_r$，可用 $X_R^*/n^2$ 代替左端分母，对所有二进 $n\le R$ 给出同一个右端上界。

## 多个分离层

设从 $L$ 到 $H$ 依次有 $p$ 道分离面 $W_1,\ldots,W_p$，场强均为 $v\le1$，任意两组的 $\ell^\infty$ 距离至少 $k$，记 $W=\sum W_a$。在三维自由子图上可把 (1) 增强为
$$
 F(L,H\mid W)\le
 C\left(\frac{2e^{6\beta+1} W^+_{k-1}}v\right)^p
 [T(L,W+H)+T(H,W+L)].                                                  \tag{12}
$$
具体地，在首达 $W_1$ 处的 (6) 第一行，先删去 $L,W_1$ 和 $H$ 自身的 $X$ 分量，保留 $W_2,\ldots,W_p$ 的 $X$ 场和 $H$ 的 $Y$ 场，这只放大 $Y$ 磁化。对 $W_2$ 再用同一首达论证，首达前没有 $Y$ 源。首达处的当场停止项仍至少为 $v e^{-6\beta-1}/2$。从 $W_1$ 出发的 $U_{W_2}$ 至多是出发点的 $X$ 磁化，因为所有 $X$ 源都是所保留的分离面。去掉 $Y$ 场、放大边并固定距离 $k$ 处的外边界，得到 $U_{W_2}\le W^+_{k-1}$。因此从 $W_1$ 出发的 $Y$ 磁化至多为 (12) 括号乘以首达 $W_2$ 时的 $Y$ 磁化上确界。归纳重复，末层只用 $W^+_{k-1}$。每次再启程时都可以保留已经造成的任意削弱，因为它们仅在下一分离面之前。若图上原本没有足够的点，扩大到自由盒只用于最后的单色上界，不用于比较转角模型。

把这 $p$ 层放在长 $n+2pk$ 的柱的两端内侧，逐边替代。令 $f_{n,k,p}(v)$ 为两组各 $p$ 层场的单位面积混合压强，组内间距 $k$，两组最近层距 $n$。对 $k\le n/2$、偶数 $n\ge4$ 得
$$
 0\le d_n-f_{n,k,p}(v)\le C_\beta\frac{pk}n s_{n/2}
     +C\left(\frac{2e^{6\beta+1}W^+_{k-1}}v\right)^p s_k .              \tag{13}
$$
左边是因为把所有层锁定后，内侧两层已分离，结果等于 $d_n$。若 $W^+_{k-1}$ 已经足够小，可取 $v=4e^{6\beta+1}W^+_{k-1}$，使误差第二项按层数指数下降。此估计没有给出 $W^+_{k-1}$ 本身的充分下降速率，也没有给出临界归一化的弱场压强上界。

## 任意背景下的两点界

更强的结论对任意三组非负场成立，无须分离或支撑不交，
$$
 \boxed{\quad 0\le F(L,H\mid W)\le
  2\log(2) L^{\mathsf T} K_{L+W+H}H.\quad}                               \tag{14}
$$
特别地这里测量的是有全部背景场时的两个指定端点之间的横向核。证明仍从 (2)、(3) 出发。把三组场接到三个独立角标签，使用[带标记的角因子](../walsh/finite/release.md#一条带标记的角因子)式 (4)。设 $H$ 的角为 $\theta$，对 $L$ 的角求导，其他两角取零。该页有限逼近中，标签导数除以同一角度的配分函数为
$$
 \sin\theta\sum_\ell\frac{b_\ell}{1-s_\ell+s_\ell\cos\theta},\qquad
 b_\ell\ge0,\qquad 0<s_\ell\le1/2 .
$$
逼近极限中左边为 $\sum_i L_i\langle Y_i\rangle_\theta$，$\sum b_\ell$ 的极限为 $L^{\mathsf T} K_{L+W+H}H$，可由零角的混合二阶导数读出。在 $0\le\theta\le\pi/2$ 上分母至少为 $(1+\cos\theta)/2$，故
$$
 \sum_i L_i\langle Y_i\rangle_\theta
   \le 2\tan(\theta/2) L^{\mathsf T}K_{L+W+H}H .
$$
积分并用 (2)、(3) 给 (14)。将彼此重合的场腿看成分别通到不同标签的平行源即可，逼近和正交比较都不变。

因而 (1)、(12) 的右端都只需保留 $T(L,W+H)$，常数可相应调整。具体地，在 (5) 取零角并读 $U_H$，首达处 $U_H\le m$ 直接由[横向核首达上界](../lee/phase/stop.md)给出，比较 $U_W$ 得
$$
 L^{\mathsf T} K_{L+W+H}H
 \le 2e^{D+1}\frac{m}{v}L^{\mathsf T} K_{L+W+H} W .
$$
有多层时，去掉当前层及所有前层的场只会增大读出的 $U_H$，然后再从下一层使用首达。每次 $U_{W_a}$ 都不超过相应单臂，逐层重复即得。前文保留带角首达与 (9)，它们本身对转角存在时的开迹数作估计，并提供不依赖标记角零点的证明。

如此代回 (10)–(13)，误差中的 $s_k$ 均可换成较远两源的曲率。例如对 (11)，两次替代时，保留的 $L$ 标签到最近新分离面的距离均至少 $n$。所以
$$
 0\le d_n-f_n(v)\le C_\beta\left[\frac kn s_{n/2}
                                  +\frac{W^+_{k-1}}v s_n\right].        \tag{15}
$$
对 (13)，右侧末项中的 $s_k$ 亦可改成 $s_n$。若第二次替代时保留的远标签是多层之和，则先锁定该标签的最近一层，另一端同理，按相位单调性所得曲率仍不超过 $t_n$。

## 只看趋零的场强

固定 $0<\beta_0<\beta_\chi$，取 $\beta_0<\beta<\beta_\chi$。记
$$
 X^*=\max_{l\ge2}l^2s_l,\qquad x_n=n^2s_n,\qquad
 a_n=n s_n,\qquad n\in\operatorname*{arg\,max}_{l\ge2}x_l .
$$
由于零场指数衰减，这些最大值存在。以下常数可在此温度区间一致取定。由[单臂压强比较](../lee/equation.md)、[平板与标准柱](../large-charge/force.md)及红外上界，
$$
 (W^+_{k-1})^2\le C\, X^*/k,\qquad k\ge2 .                            \tag{16}
$$
具体地，对大 $k$ 取 $r=\lfloor(k-1)/5\rfloor$，先用 $W^+_{k-1}\le W^+_{5r}$，再用 $(W^+_{5r})^2\lesssim \mathcal T_r\chi_{2r}/r^3$、$\mathcal T_r\lesssim X^*$ 与 $\chi_{2r}\lesssim r^2$。小 $k$ 时 $X^*\ge4s_2(\beta_0)>0$。

置 $\delta=a_n/v^2$，$0<v\le1$。有
$$
 0\le d_l-f_l(v)\le C s_n\min(1,\delta^{1/3}),
 \qquad n/2-1\le l\le n,\quad l\ge2 .                                  \tag{17}
$$
先说明实用的整数取整。长度 $l$ 为奇数时，(15) 中将 $s_{l/2}$ 换成 $s_{\lfloor l/2\rfloor}$ 即可，此变动只来自凸性粗界 $\Pi_l\le C s_{\lfloor l/2\rfloor}/l$。对 $l\asymp n$ 及 $n$ 充分大，$s_{\lfloor l/2\rfloor}\le C X^*/n^2=C s_n$。当 $\delta$ 小时取 $k=\lceil n\delta^{1/3}\rceil$，此时 $\delta\ge4s_2(\beta_0)/n$，向上取整无碍。(16) 得 $W^+_{k-1}/v\le C\sqrt{\delta n/k}$，代入 (15) 即得 (17)。其余情形用 $f_l(v)\ge0$ 与 $d_l\le 2\log(2)s_l$。

这给出一个等价判据。令
$$
 v_n=\min(1,a_n^{1/4}).
$$
采用[单温零刚度](../continuity/onset.md)的研究输入 $\rho(\beta_\chi)=0$，则
$$
 \boxed{\quad
 \sup_R\mathcal T_R(\beta_\chi)<\infty
 \quad\Longleftrightarrow\quad
 \sup_{\beta_0<\beta<\beta_\chi}\quad
 \sup_{n\in\operatorname*{arg\,max}x_l,\ n\ge4}
 n^2\big[f_{\lfloor n/2\rfloor}(v_n)-f_n(v_n)\big]<\infty .
 \quad}                                                                  \tag{18}
$$
右端的 $\operatorname*{arg\,max}$ 按 $l\ge2$ 取。必要性由 $0\le f_l(v)\le d_l$、$d_l\le 2\log(2)s_l$ 及增温比较立即得到。若左侧失败，按[中性力 (5)](../large-charge/force.md)可选 $\beta\uparrow\beta_\chi$、极大尺度 $n\to\infty$，使 $x_n\to\infty$ 且
$$
 d_{\lfloor n/2\rfloor}-d_n\ge c\,s_n .
$$
此时 $a_n(\beta)\le a_n(\beta_\chi)\to0$，故 $v_n\to0$ 且 $\delta\to0$。由 (17)，同一差换成 $f(v_n)$ 仍至少为 $c s_n/2$，与右侧矛盾。证明也允许在这些极大尺度上用任意满足 $v_n\le1$、$a_n/v_n^2\to0$ 的场代替。若用 $p$ 层版本，取 $k=\lceil C_0 n\delta\rceil$、$p=\lceil\log_2(1/\delta)\rceil$，以充分大的 $C_0$ 使 (13) 中的括号至多 $1/2$。当 $\delta$ 充分小时，(17) 的误差改为 $C\delta\log(2/\delta)s_n$。这里使用了 (14) 后的改进。

(18) 检验的是同一温度、同一场强、两个距离的混合压强差。它消去了无限钉扎和单步插值，但所需有限场上界依旧未得。
