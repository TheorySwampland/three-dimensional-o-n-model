# 双副本任意次数的串并联正性

研究推导，待复核。固定整数 $N\ge2$，设 $s_v,t_v$ 是有限多重图各点两份独立均匀单位向量。对有编号的边副本 $e=uv$ 记 $x_e=s_u\cdot s_v,y_e=t_u\cdot t_v$。两条不同副本 $e,f$ 有标记，其余无标记。

## 结论

从一条标记边出发，保留其两个端点。每步可以任选下列一种操作。

* 与任意普通两端多重图串联。
* 与任意普通两端串并联多重图并联。

串联时只共用一个端点，积分掉它，保留两个外端点。并联时只共用两个保留端点。普通两端串并联图是从单边经任意次这两类基本接合生成的图，这里的串联也只对串并联图进行。允许任意重数、任意层数。将两个这样构成的单标记网络沿最后一对端点并联，则
$$
 \boxed{\quad I(H;e,f)=\mathbb E_0\left[
 (x_e-y_e)(x_f-y_f)\prod_{g\ne e,f}(x_g+y_g)\right]\ge0.\quad}       \tag{1}
$$
一侧可以只是一条标记边。该结论去掉了[二步路与有限次数结论](weyl.md)对并联旁支的限制。

这还蕴含任意普通两端串并联图中任选两条标记副本的 (1)。沿构造树找到两条标记第一次归到同一子图的位置。该位置以上的普通部分，积分其余点后在这张子图的端点给出普通串并联角核，允许常数。确实从根以常数一向下传递，每层按旁支并联或串联即可。若两标记初遇时是并联，直接用上面的结论。若是串联，则把这个外部角核串入其中一张单标记图，再沿另一张的两个端点闭合，仍是上面情形。常数一可看成空图。

这里固定的是展开图上每个实际副本。对给定的铁磁图，如把每一条真键换成任意非负重数后仍有以上结构，则可对各重数乘通常的正阶乘权求和得到两键正关联。缺失的边可用常数一代替。例如两键同在一张两端串并联铁磁图上时，所得物理正关联也已由[原单元的另一方法](../../../ising-to-o-n/work/longitudinal-zero/jacobi.md)得到。本页另给出逐项符号。它没有覆盖一般三维环面。

## 普通核和标记核

积分两端之间的内点，各端在两份自旋中的内积记为 $x,y$。并联角核相乘，串联为两球面同时卷积，记作 $*$。置
$$
       S=x+y,\qquad T=1+xy,\qquad
       Z_b=\mathbb E(T+\sqrt{T^2-S^2}\,\zeta)^b,\qquad
       F_{a,b}=S^a Z_b ,
$$
其中 $\zeta$ 为 $\mathbb R^{N-1}$ 中均匀单位向量的第一坐标。注意 $F_{a,b}$ 在本页换了定义。$Z_b$ 是多项式，$Z_0=1,Z_1=T$。以 $p_i$ 表示 $N$ 维归一带状球谐，则
$$
                   Z_b=S^b p_b(T/S).
$$
例如可用球面第一坐标的偶矩展开两侧，或把 $p_b$ 写成复零向量的 $b$ 次幂对固定轴的旋转平均。具体地，固定单位方向 $w$，在 $w^\perp$ 取均匀单位方向 $w'$。$(w+\mathrm i w')\cdot(w+\mathrm i w')=0$，所以对单位 $u$，$(u\cdot(w+\mathrm i w'))^b$ 的平均是 $p_b(u\cdot w)$。展开后作多项式代换即可。取 $\lambda+\mu=T,4\lambda\mu=S^2$ 时，$Z_b$ 正比于两变量的单行 Jack 多项式，这一名称不参与下文论证。

以下证明普通核的锥
$$
                 \mathcal C=\left\{\sum_{a,b}c_{a,b}F_{a,b}
                   :c_{a,b}\ge0\text{ 且只有有限个非零项}\right\}
$$
对相乘及卷积均封闭。相乘最简单。因 $p_b p_c$ 有非负球谐展开，代入上式即可。事实上球谐加法公式使 $p_b,p_c$ 都给出半正定核，逐项积仍半正定，故展开系数非负。出现的 $p_j$ 满足 $b+c-j$ 非负且为偶数，留下因子 $S^{b+c-j}$。特别是 $\mathbb R_{\ge0}[S,T]\subseteq\mathcal C$。

标记核仍用 $U_{ij}=p_i(x)p_j(y)-p_j(x)p_i(y)$，$i>j$，的非负线性组合。初始核为 $U_{10}$。由[三向量并联的计算](channel.md)，乘 $Z_b$ 保持此条件。乘 $S$ 及串联任意普通两端图也保持，见[有序的次数](weyl.md#有序的次数)。于是只要证成普通锥的卷积封闭，两个标记核取内积的正交性就给出 (1)。

在 $N=2$ 时 (1) 直接由双角变换得到。取每个点独立的两角 $u_v,v_v$，自旋角置为 $u_v+v_v,u_v-v_v$。此映射保持环面 Haar 概率。普通边给出两份余弦之积乘二，标记边给出两份正弦之积乘负二，故积分为实数的平方乘正数。下文取 $N\ge3$。

## 卷积的有限格点

令 $\gamma=(N-2)/2,\alpha=N/2$。记
$$
        \widehat H(i,j)=\int p_i(x)p_j(y)H(x,y)\,d\omega_N(x)d\omega_N(y),
$$
$\omega_N$ 是球面第一坐标律。由球谐加法公式，$\widehat{H*K}=\widehat H\widehat K$。对称核只需读 $i\ge j$。固定非负整数 $m$，看 $a+2b\le m$ 且 $a\equiv m\bmod2$ 的 $F_{a,b}$。这些核的读数只可能在 $i+j\le m$ 且 $i+j\equiv m\bmod2$ 处非零。令
$$
               u=(m-i+j)/2,\qquad v=(m-i-j)/2 .
$$
于是 $0\le v\le u\le\lfloor m/2\rfloor$，与[二行插值多项式的格点](grid.md)一一对应。沿用该页 $z_s=s(m+2\gamma-s)$，格点坐标
$$
                       X=z_{\gamma+u},\qquad Y=z_v .
$$
特别地 $X=(u+\gamma)(m-u+\gamma)$。

先算一个在整个格点均正的读数 $W_m=\widehat{S^m}$。有
$$
         W_m(i,j)=\frac{m!}{2^m}
                 \frac{(N+m-1-v)_v}{v!\,(\alpha)_u(\alpha)_{m-u}}. \tag{2}
$$
事实上，
$$
   \int p_i(x)e^{tx}\,d\omega_N(x)
       =\sum_{k\ge0}\frac{t^{i+2k}}{2^{i+2k}k!(\alpha)_{i+k}}.
$$
用上文复零向量的幂取代 $p_i$，球面配对时这 $i$ 个向量不能互配，立得此式。两级数相乘取 $t^m$ 项再乘 $m!$，用
$$
  \sum_{k=0}^v\binom vk
      \frac{1}{(\alpha)_{i+k}(\alpha)_{j+v-k}}
         =\frac{(2\alpha+i+j+v-1)_v}{(\alpha)_{i+v}(\alpha)_{j+v}}
$$
即可。后一等式乘掉右侧分母后是降阶乘的二项式定理。特别是 $m\ge2$ 时
$$
       W_{m-2}/W_m=h_m XY,\qquad
       h_m=\frac{4}{m(m-1)(m+2\gamma)(m+2\gamma-1)}.                 \tag{3}
$$
$v=0$ 时两边均零。

## 角 Laplace 算子只给两次转移

令 $\mathcal L$ 为两球面 Laplace 算子之和，在 $x$ 上的一份是 $(1-x^2)\partial_x^2-(N-1)x\partial_x$。令 $\Gamma$ 为相应切梯度内积。置
$$
       \lambda_{ij}=i(i+2\gamma)+j(j+2\gamma).
$$
则
$$
 \begin{aligned}
   \mathcal L F_{a,b}
      &=-\lambda_{a+b,b} F_{a,b}
                +A_{a,b} F_{a-2,b+1}+D_{a,b} F_{a,b-1},\\
       A_{a,b}&=a(a-1)\frac{b+2\gamma}{b+\gamma},\\
       D_{a,b}&=\frac{b}{b+\gamma}(a+2b+2\gamma)(a+2b+2\gamma-1).
 \end{aligned}                                                       \tag{4}
$$
下标越界的零项省略。为证此式，先由[三向量的条件表示](channel.md#三向量的表示)将 $Z_b$ 看成 $(1+u\cdot v)^b$ 分别对 $u,v$ 绕 $w$ 的旋转平均。旋转与球面 Laplace 算子交换，故
$$
       \mathcal L Z_b=-2b(b+2\gamma) Z_b
                            +2b(2b+2\gamma-1) Z_{b-1}.
$$
又有
$$
 \begin{aligned}
       \Gamma(S,S)&=2T-S^2,\qquad \Gamma(S,T)=(2-T)S,\\
       \Gamma(S,Z_b)&=2b S Z_{b-1}-b S Z_b,\\
       T Z_b&=\frac{b+2\gamma}{2b+2\gamma}Z_{b+1}
                         +\frac b{2b+2\gamma}S^2 Z_{b-1}.
 \end{aligned}
$$
后两式由 $Z_b=S^b p_b(T/S)$ 及归一 Gegenbauer 的两条关系 $(1-t^2)p_b'(t)=b(p_{b-1}(t)-t p_b(t))$ 和三项递推得到，也可代入上述复零向量的幂展开验证。用乘积法则即得 (4)。

## 格点上的乘子

以 $P_{r,d}^{(s)}$ 表示[格点递推 (1)](grid.md#格点与递推)的多项式，起点为零时省略上标。核心是
$$
       \boxed{\quad
       \frac{\widehat F_{m-2r,r-d}}{W_m}
                   =c_{m-2d,r-d}\left(\prod_{l=0}^{d-1}h_{m-2l}\right)
                         P_{r,d}(X,Y),\quad
                 0\le d\le r\le\lfloor m/2\rfloor,\quad}             \tag{5}
$$
其中
$$
              c_{m,r}=\frac{2^r(\gamma)_r(m-2r)!}{(2\gamma)_r m!}.
$$

先证 $d=0$。在 (4) 取 $a=m-2r,b=r$，对第 $i,j$ 个球谐读数用 $\widehat{\mathcal L H}=-\lambda_{ij}\widehat H$。除以 $W_m$ 后，主项差为
$$
                \lambda_{m-r,r}-\lambda_{ij}
                         =2(X+Y-z_{\gamma+r}).
$$
写 $\widehat F_{m-2r,r}/W_m=c_{m,r} L_r^{[m]}$。当 $r+1\le \lfloor m/2\rfloor$ 时，由 (3) 与 (4) 得
$$
 L_{r+1}^{[m]}=(X+Y-z_{\gamma+r}) L_r^{[m]}
                  -b_r XY\,L_{r-1}^{[m-2]},\qquad
 b_r=\frac{r(r+2\gamma-1)}{(r+\gamma)(r+\gamma-1)} .
$$
$r=0$ 略第二项。这里用到 $A_{m-2r,r} c_{m,r+1}=2c_{m,r}$，以及 $r\ge1$ 时
$$
         \frac{D_{m-2r,r}c_{m-2,r-1}h_m}{2c_{m,r}}=b_r .
$$
下标 $m-2$ 时仍读同一球谐 $i,j$，即 $u,v$ 都减一，两个格点坐标各减 $z_1$，正是格点递推的起点平移。若 $v=0$，该项由 $Y=0$ 消去，无须引用范围外的比值。因为 $L_0^{[m]}=1$，同时归纳所有 $m$ 得 $L_r^{[m]}=P_{r,0}$。

一般 $d$ 只须以 $m-2d$ 作上面的计算，再乘 (3) 的连续 $d$ 个比值。若 $v<d$，左侧因读数的总次数过高而为零，右侧也含因子 $Y-z_v=0$。否则两个坐标同时减 $z_d$，得到起点 $d$ 的行多项式，前面的因子恰有 $\prod_{l=0}^{d-1}(X-z_l)(Y-z_l)$，证明 (5)。

## 由乘子回到卷积

记 $\mathcal C[m]$ 为 $a+2b\le m$ 且 $a\equiv m\bmod2$ 的 $F_{a,b}$ 的非负线性组合。由 (5)，这些核除以 $W_m$ 后的球谐读数恰给出[格点上的乘法锥](grid.md)。因此若 $H,K\in\mathcal C[m]$，则还存在 $L\in\mathcal C[m]$ 满足
$$
                  \widehat L=\widehat H\widehat K/W_m
$$
（格点外取零）。这一步的正性来自[两行乘法公式及其推论](grid.md#两行分别相乘的显式公式)。还需补回一个 $W_m$，这是重要的一步。

由[两侧单线幂的正展开](weyl.md#二步路的正展开)，$S^m*S^m$ 在 $S,T$ 中有非负系数，故属于 $\mathcal C$。其总次数至多 $m$，奇偶同 $m$，这是对每个副本作球面配对可见的。$S,T$ 的展开不会在换基时产生更高次数，因为最高齐次部分 $(x+y)^i(xy)^j$ 在 $i+2j$ 固定时线性无关，且 $T Z_b$ 的递推保持权重。因此 $S^m*S^m\in\mathcal C[m]$，除以 $W_m$ 后的读数就是 $W_m$，也在格点乘法锥中。把 $\widehat H/W_m,\widehat K/W_m,W_m$ 一起相乘仍在该锥中，再用 (5) 回去便得到
$$
                            H*K\in\mathcal C[m].
$$

两项不同奇偶时卷积为零，奇偶相同时可取两项权重的较大值作 $m$。这证明 $\mathcal C$ 的卷积封闭，完成 (1)。

本页证明的是较大的 $S^a Z_b$ 锥封闭。比如 $Z_2=(NT^2-S^2)/(N-1)$，单个基元未必有非负 $S,T$ 展开。因此早先[更强的坐标问题](weyl.md#有限次数下任意层的串并联)对一般次数仍未解决。需要处理不可串并联的多端图时，三向量的转移和二行格点各提供了可继续使用的正性。

同一格点方法也给出[标记端点的更强传递](marked.md)，其中标记核直接属于 $(x-y)\mathcal C$。这要求串联的普通核也在 $\mathcal C$ 中。
