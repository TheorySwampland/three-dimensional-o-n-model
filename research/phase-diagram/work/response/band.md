# 有序区每一条低频上的谱质量随场减少

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。取 $\{m_*>0\}$ 内任一紧区间 $J$，以下估计对 $\beta\in J$ 一致。写 $R=h^{-1/2}$，$h e$ 为齐次正场，$M=\mu_h(s_0\cdot e)$，$m=m_*(\beta)$，$\rho$ 为[零场刚度](../thermal/smoothness.md)。记
$$
 \lambda=m/\rho,\qquad A=(N-1)m^3/\rho^2,\qquad
 S_h(k)=\sum_{x\in\mathbb Z^3}e^{-\mathrm i k\cdot x}
                  \big(\mu_h(s_0\cdot s_x)-M^2\big).
$$
$k$ 取 $[-\pi,\pi]^3$，积分 $dk$ 下文均含 $(2\pi)^{-3}$。存在 $\eta>0$ 使得小正场上
$$
 \boxed{\qquad
  -\partial_h S_h(k)=\frac{A}{(|k|^2+\lambda h)^2}
                  +O_J\big((|k|+\sqrt h)^{-4+\eta}\big).
 \qquad}                                                           \tag{1}
$$
此外，在避开原点的任一紧集上，$\partial_h S_h$ 在 $h\downarrow0$ 时有关于频率的 $C^\infty$ 极限。特别地，存在与 $h$ 无关的原点邻域，整个邻域内 $\partial_h S_h<0$。这里微分的是**连通谱的迹**，没有给出每个分量相同的符号。下页用于[所有距离上的实际点积](distance.md)。

## 场尺度内的计算

对 $R|k|\le C R^{1/4}$，用[场系数的扩大范围 (3)](../thermal/correction.md#一条频率较大的腿)中的三阶。取两枚同轴互反频率与一枚零频纵场，按[单腿的归一化](../thermal/texture.md#场波系数满足的方程)，实际系数为 $h^2$ 乘该轴连通谱对 $h$ 的导数。变分式在常量纵场 $1+t$ 处的横向二次系数是
$$
              \frac{m^2}{m(1+t)+\rho|Rk|^2},
$$
纵向二次系数是零。对 $t$ 微分，在零处遍历全部内轴，得
$$
   -\partial_h S_h(k)= A(|k|^2+\lambda h)^{-2}
                                  +O_{J,C,\epsilon}(R^{3+\epsilon}).
                                                                    \tag{2}
$$
这已给出 $R|k|$ 有界的情形。要得到 (1)，还须控制场远小于 $|k|^2$ 时对场的**未缩放**导数。

## 在指定频带保留起点

使用[平滑分拆](../thermal/packet.md#光滑截断与主要估计)的二次幂 $n$，乘子 $W_n,D_n$ 及二次型 $H_l^\circ,X_d$。另取实偶光滑函数 $\psi$，支撑在 $1/3\le|p|\le5/2$。写 $\psi_n(k)=\psi(nk)$，只在 $n\ge2$ 时如此。$n=1$ 时单独取支撑在 $|k|\ge1/3$ 的环面光滑实偶函数。记 $\check\psi_n$ 为卷积核，$\xi_i=s_i-\mu_H s_i$，增加一份指定读数
$$
 X=\frac1{2\sqrt n}\sum_{i,j}\check\psi_n(i-j)\xi_i\cdot\xi_j,
 \qquad E(h)=\frac1{2\sqrt n}\int\psi_n(k)S_h(k)\,dk .
$$
以下用 $K_h(Y,Z)$ 表示除体积的二阶累积量，$E$ 是 $X$ 的每点期望。均在热力学极限下取值，依[体量与插值规则](../thermal/motion.md#体量与插值规则)也可先在周期图计算。

取 $b=3/4$，$0<\delta,\epsilon\le10^{-3}$ 充分小，$R_n=C_* n^{1/(1-\delta)}$，$C_*$ 充分大。$R\ge R_n$，$d\le R$，$l$ 为不超过 $R^{1-\delta}$ 的最大二次幂，则有
$$
 \begin{aligned}
 |h\partial_h K_h(X,X_d)|&\le C_\psi R^\epsilon (R_n/R)^b,\\
 |K_h(X,X_d)|&\le C_\psi R^\epsilon\min(1,(R_n/d)^b),\\
 |K_h(X,H_l^\circ)|&\le C_\psi R^{5/2+\epsilon}l^{-3}.
 \end{aligned}                                                       \tag{3}
$$
前两行用[保留起点 (4)、(6)](../thermal/short.md#保留起点的大小)，末行用[取出一份大块 (4)](../thermal/velocity.md#取出一份大块)的第一轮。说明为何可在**指定**位置改用 $\psi_n$。

* [频带矩 (3)、(4)](../thermal/packet.md#频带的矩)中对均值只须绝对值上界。分块后核与任意阶缩放导数都有 $C_{\psi,L}n^{-3}(1+|x|/n)^{-L}$ 界。旋转源在块内的消去只用核的对称，块边界估计只用零行和及同一尾界。
* [第一轮场微分](../thermal/packet.md#第一轮场微分)用于 $X$ 时，拆开总平方的仍是**原来**的 $W_l,D_d$，不要求有 $\psi_n$ 的分割恒等式。再按[指定首枚频带](../thermal/short.md#指定首枚频带)递推，涉及该读数显式中心的导数都为零。确实只需把所用有限个小频率之和保持在 $1/(3n)$ 内，可统一放大 $C_*$。其余位置及其支撑不改。故 (3) 仍成立，$C_*$ 只用公共支撑条件。

## 积到零场

均匀场上 $X$ 的显式中心恒被乘子消去。由 $\frac12|\xi_i|^2=\frac12(1+M^2)-M e\cdot s_i$ 及总平方分拆，
$$
       M E'(h)=-K_h(X,H_l^\circ)-\sum_{d<l}\sqrt d\, K_h(X,X_d).
                                                                    \tag{4}
$$
固定 $d$，先在 $R=\max(R_n,d)$ 用 (3) 第二行，再向更大 $R$ 积分第一行，得到
$$
        |K_h(X,X_d)|\le C_\psi
          \begin{cases}
            R_n^\epsilon,&d\le R_n,\\
            R_n^b d^{-b+\epsilon},&d\ge R_n .
          \end{cases}                                               \tag{5}
$$
此处不能保留依赖于**终点**的 $R^\epsilon$。求和即得 $|E'(h)|\le C_\psi R_n^{1/2+\epsilon}$。

比较 $R\ge T\ge R_n$ 与 $T$ 处的 (4)，$h_0=T^{-2}$。在 $d$ 小于两次截断的较小者时，每项 $K$ 的差由 (3) 第一行积分，至多 $C_\psi R_n^b T^{-b+\epsilon}$。其余用 (5) 的第二种上界，即使 $d<R_n$ 它也是上界。大块各自用 (3) 末行。因 $M=m+O(R^{-1})$ 且在 $J$ 上有正下界，
$$
 |E'(h)-E'(h_0)|\le C_\psi\left(
 R_n^b T^{-(1-\delta)(b-1/2-\epsilon)}
       +T^{-1/2+3\delta+\epsilon}+R_n^{1/2+\epsilon}T^{-1}\right).
                                                                    \tag{6}
$$
因此固定频带的导数有极限。对 $0<h,h'\le u$，$u^{-1/2}\ge R_n$，取 $T=u^{-1/2}$ 可得
$$
 \left|\int\psi_n(k)(\partial_h S_h(k)-\partial_{h'} S_{h'}(k))\,dk\right|
                   \le C_\psi n^2 u^{1/10}.                         \tag{7}
$$

取 $T_n=C' n^{11/10}\ge R_n$。记
$$
    B_h(k)=-\partial_h S_h(k)-A(|k|^2+\lambda h)^{-2}.
$$
这里 $B_h$ 仅表示误差。则
$$
                    \left|\int\psi_n B_h\,dk\right|
                                \le C_\psi n^{1-1/100}.              \tag{8}
$$
确实 $R\le T_n$ 时 $R/n\le C R^{1/4}$，直接由 (2) 得 $C_\psi n^{-3}T_n^{3+\epsilon}$。$R\ge T_n$ 时和 $T_n$ 比较，(6) 右边乘 $2\sqrt n$ 至多 $C_\psi n^{0.98}$，显式主项的差在频带上积分至多 $C_\psi n^3 T_n^{-2}$。$n=1$ 的有界起点可直接用正场光滑性。

(7)、(8) 左边去掉绝对值并除右边的幂次后，都是允许的光滑实偶函数空间上的连续线性泛函。支撑限制给光滑函数空间的闭子空间。由一致有界原理，两个 $C_\psi$ 都可取成 $C\|\psi\|_{C^K}$，$K$ 为同一个有限整数，与 $n,h,h',u,\beta$ 无关。$n=1$ 单独应用同一原理。

## 从光滑测试回到逐频

对格向量 $x$，$r=|x|$，写
$$
 f_n(h,x)=\int D_n(k)S_h(k)\cos(k\cdot x)\,dk .
$$
对每个 $j$，实场上一致有
$$
       |f_n(h,x)|\le C_j(1+r/n)^{-j},\qquad
       |\partial_h^2 f_n(h,x)|\le C h^{-3}.                          \tag{9}
$$
第一式只须 $r$ 比 $n$ 大时说明。按[空间正则化](../../../ising-to-o-n/work/infrared/decay.md#空间正则化)，在坐标重排和反射后取 $x_1\ge r/\sqrt3$，其余坐标非负。用格基 $v=e_1,e_1+e_2,e_1+e_3$。在 $x$ 的小固定比例邻域中，沿每个 $v$ 的 $j$ 阶向前差分至多 $C_j r^{-j}$。确实齐次场不破坏点面、键面和所用整数斜面的空间反射正性。沿 $v$ 的转移是正压缩，可从位移中取出 $\lfloor c r\rfloor$ 步，使用 $\|(1-T)^j T^{\lfloor c r\rfloor}\|\le C_j r^{-j}$，两端反射范数由单点有界性控制。将 $D_n$ 光滑分到 $|e^{\mathrm i k\cdot v}-1|\ge c/n$ 的区域，在每块除以相应差分乘子 $j$ 次。所得核为 $O_{j,L}(n^{j-3}(1+|y|/n)^{-L})$。近区卷积用刚证的差分界，远区直接在原分块核上用有界性。具体可先把实空间函数乘上在 $x$ 附近为一、缩放 $r$ 的光滑截断，差分作用在截断上也每次付 $C/r$，余项用原核的快速尾。$n=1$ 时格基的三个乘子只在原点同时为零，论证相同。

第二式由[正场复邻域](../disorder/analytic.md#结论)中逐点均值的界，对另一点的同轴场取一次导数，再对齐次场取两次导数，三个半径均可取 $ch$。$D_n$ 核的绝对和一致有界。可在周期图使用此证明，再由局部一致有界和实正场收敛传给极限。

任给 $\tau>0$，有
$$
    r\ge n^{1+\tau}\quad\Longrightarrow\quad
            |\partial_h f_n(h,x)|\le C_{j,\tau}(1+r)^{-j}
               \quad\text{对所有小正场}.                           \tag{10}
$$
将 (7) 用于 $D_n(k)\cos(k\cdot x)$，费用为 $C(1+r/n)^K$。选 $u=c(1+r)^{-B}$，$B$ 充分大，使 $u^{-1/2}\ge R_n$ 且 $n^2(1+r/n)^Ku^{1/10}\le C_j(1+r)^{-j}$。于是只须证明 $h\ge u$。用实差商，步长 $c'(1+r)^{-B'}$，$B'>3B+j+1$。由 (9) 第二式控制余项，由第一式任意高阶及 $r/n\ge r^{\tau/(1+\tau)}$ 控制差商，即得 (10)。可缩小最终的小场范围以容纳步长。

最后对于 $n\ge2$，$D_n$ 乘主项的 Fourier 系数由分部至多 $C_j n(1+r/n)^{-j}$。因此 $D_n B_h$ 的系数在 $r>n^{1+\tau}$ 上绝对和有界，在其内按 (8) 及同一余弦测试求和，得
$$
         \|D_n B_h\|_\infty\le C_\tau n^{4-1/100+(3+K)\tau}.
$$
选 $\tau$ 使指数严格小于四。$n=1$ 直接对 $D_1\partial_h S_h$ 用 (7)、(10) 和固定场起点，主项在支撑上有界，不对 $|k|^2$ 在环面边界作光滑延拓。对 $|k|\ge R^{-1}$ 用有界重叠求和，$|k|<R^{-1}$ 用 (2)，得 (1)。固定 $n$ 时，由 (7)、(10) 还可逐系数取极限并带任意固定次频率微分求和，便得原点外的光滑收敛。
