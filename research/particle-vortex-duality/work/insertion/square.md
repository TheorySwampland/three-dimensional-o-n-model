# 方环、圆环与闭曲线的起压条件

**研究推导，待复核。** 取定层 GG 的无偏全空间磁通。[全空间大偏差](induction.md)先在同一层送长波 $L\to\infty$。写 $G(H)=G_N(t,H), A(B)=A_N(t,B)$ 为[物理自由能](burden.md)，$C=e^2/(4\pi^2)$。也可在长波之后沿该页同列让 $N\to\infty$，$G,A$ 即改为相应的局部一致聚点。定义
$$
    {\cal P}(F)=\lim_{L\to\infty} L^{-3}\log E e^{J_N(F_L)},
               \qquad F_L=F(\cdot/L).
$$
第二种取法在此右端外再加 $\lim_N$。下述积分式没有在连续真空上**先**去格距再取长波的断言。

## 物理单位

格步公式中把长度换成 $L/\epsilon$，源换成 $\epsilon F$，磁密度换成 $\epsilon^2 B$。得
$$
 \boxed{\quad
 {\cal P}(F)=\sup_{\operatorname{div} B=0}
       \left(\langle F,B\rangle-\int A(B)\right)
          =\inf_{\phi\in C_c^\infty}\int G(F+\nabla\phi).
       \quad}                                                       \tag{1}
$$
$L^{-3}J_N(F_L)$ 的场率为 $L^3$ 速度下的 $\int A(B)$，限于散度零 $L^2$。在每个固定层，测试可为有界紧支、间断集零体积，作有界采样或线平均。以光滑测试作 $L^2$ 逼近，离散差的归一平方和在 $L\to\infty$ 后由相同积分控制，Maxwell 界给任意精度的指数逼近，实对数矩用 Hölder 传递。两边的连续凸式本身则延拓至所有 $L^2$ 测试。

对第二种次序，(1) 右侧下确界中先固定一份 $\phi$，给上极限。左侧上确界先固定一份光滑紧支散度零场，给下极限。二者取等由[有限代价逼近与凸对偶](induction.md#有限代价场的逼近)，同样适用于极限 $G,A$。此证明不需要随 $N$ 一致控制整数切口。固定层取有限张额外中性荷表也不改 (1)，因[整数移位](plateau.md#带化学势的两点不超过一)只增加一份有限线性源及有限确定项。它及反向移位均有全部有限实矩，用 Hölder 再令指数趋一即可。相应局部常数允许依赖层号。

## 一枚方环直接读全轴

取 $z=x_2$，
$r_\square=\max(|x_0|,|x_1|)$，
$\tau_\square=(-\partial_1 r_\square,\partial_0 r_\square,0)$。除零体积棱外，$\tau_\square$ 恰是四个带符号坐标单位切向之一。$u$ 为有界紧支实轮廓，支在 $r>0$，取上述采样条件。则
$$
      \boxed{\quad
         {\cal P}(s u(r_\square,z)\tau_\square)
              =8\int_{\mathbb R}\int_0^\infty
                         r\,G(su(r,z)e_2)\,dr\,dz .
            \quad}                                               \tag{2}
$$
上界在 (1) 取 $\phi=0$。在轴上取凸共轭的最优标量 $b(r,z)$，当 $u=0$ 取零。可取单侧导数给可测有界选择。轴上反号及置换把逐点最优磁密度取为 $b(r_\square,z)\tau_\square$。它恰是闭场，因为取 $b$ 对第一变量的局部原函数后，在水平面内转梯度即得该表。球壳面积因子由 $|\{r_\square<r\}|=4r^2$ 得到，故下界也取等。

例如用一份矩形环带指示 $u=\mathbf1_{[a,b]\times[c,d']}$，物理缩放前体积 $V=4(b^2-a^2)(d'-c)$。一枚窗的每体积对数增压除以 $V$ 给**整条**轴向压强。有限层归一环流 $L^{-3}J_N(F_L)$ 取实值 $q$ 的率是 $V A(q e_2/V)$，因为上界用 $s$ 的共轭，下界把磁密度取为 $(q/V)F$。若用一般轮廓，$G$ 在轴上的零区半宽 $m_*$ 除以 $\|u\|_\infty$（本质上确界）即是剂量半宽。定层
$$
       m_*=h_{*,N}(t)/\epsilon
              =\lim_{l\to\infty}M_{l,N}/(l\epsilon)
$$
在左侧律由[开口柱](prism.md#结论)得到，端点改进见[恒源谱界](../current/chemical.md)。因此这一读数不要求单位单极本身达到最小每荷能量。

## 圆环的方向依赖

设 $F=u(r,z)e_\theta$ 用欧氏柱坐标和水平圆周。记
$$
    \bar A(b)=\frac1{2\pi}\int_0^{2\pi} A(b e_\theta)\,d\theta,
     \qquad
    \bar G(s)=\frac1{2\pi}\int_0^{2\pi} G(s e_\theta)\,d\theta .
$$
以 $d\nu=2\pi r\,dr\,dz$，则
$$
       \int \bar A^*(su)\,d\nu\le{\cal P}(sF)
                           \le\int \bar G(su)\,d\nu .
                                                                    \tag{3}
$$
下界在 (1) 用 $b(r,z)e_\theta$，求 $\bar A$ 的共轭。上界仍取零梯度。当 $G$ 在水平旋转下不变时两式相同，得到[XY 圆环公式](vortex.md#单窗阈值与曲线恢复)的同形版本。一般定层仅有立方对称，不能把这两份角平均混同。尤其不能借连续局部真空的全旋转性断言**这种次序**的一切 $G$ 必然全旋转。

无论方向如何，由[大源二次式](burden.md#结论)，任意 $F\in L^2$ 有
$$
           \lim_{s\to\infty} s^{-2}{\cal P}(sF)
                             =\tfrac12 C\|P_TF\|_2^2 .             \tag{4}
$$
上界取梯度，利用 $G(H)\le C|H|^2/2$。下界取 $B=s B_0$，$B_0$ 任意紧支光滑闭场，(2) 型的大密度界只在其支撑内付常数，再逼近 $C P_T F$。特别 (4) 的极限与先去格距的[实际大源结论](saturation.md#结论)相符。

## 全部闭曲线的检验

即使没有水平旋转，(1) 的零区也有明确的几何表达。令
$$
         K=\{H:G(H)=0\},\qquad
           \sigma(v)=\sup_{H\in K}H\cdot v
                       =\lim_{\lambda\downarrow0} A(\lambda v)/\lambda .
$$
最后等号因 $K=\partial A(0)$，可直接沿 $\lambda v$ 取支撑斜率的聚点。$K$ 是有界闭凸集，含零，按坐标反号及置换不变。故 $m_*=0$ 时 $K=\{0\}$，否则
$$
         m_*\{\|H\|_1\le1\}\ \subseteq\ K\
                              \subseteq m_*\{\|H\|_\infty\le1\}.
$$
对每个实光滑紧支 $F$，
$$
 \boxed{\quad {\cal P}(sF)=0
       \quad\Longleftrightarrow\quad
          \left|s\oint_\gamma F\cdot dx\right|
                     \le\int \sigma(\dot\gamma)
      \quad\text{对所有闭折线 }\gamma .\quad}                      \tag{5}
$$

证明必要性，沿任一闭折线取带向长度测度，平滑卷积成闭场 $B$。在 (1) 左边用 $\pm\lambda B$，令 $\lambda\downarrow0$ 得
$|s\langle F,B\rangle|\le\int\sigma(B)$。由正齐次和凸性，右边不超过折线的 $\sigma$ 长度。送光滑尺度至零即可。

反之，若 $K=\{0\}$，则所有环量为零，$F$ 在 $s\ne0$ 时是紧支梯度。否则每条折线赋费用
$\int[\sigma(\dot\gamma)-s F(\gamma)\cdot\dot\gamma]$。定义 $\phi(x)$ 为终点 $x$、起点任意的折线费用下确界，含零长度路径。费用有统一下界：取包含支撑的一只固定球，位于球外的首尾段非负，中间部分可在球内用代价有界的线段闭合，闭路费用非负。又因 $\sigma(v)\ge c|v|$，球外尾段足够长时全程费用非负，故 $\phi$ 紧支。由接上一小段直线可知它 Lipschitz，且
$$
          \phi(x+\tau v)-\phi(x)
             \le\tau\sigma(v)-s\int_0^\tau F(x+a v)\cdot v\,da
                   \qquad(\tau>0).
$$
取分布导数再卷积得 $\nabla\phi_\eta+s F_\eta\in K$ 逐点成立。由 $\int G$ 在 $L^2$ 连续及 $\|\nabla\phi_\eta\|_2$ 一致有界，(1) 给零，证 (5)。

对普通圆环，令 $s_c$ 为正剂量零区上端。由 (5) 用内接折线逼近各同轴圆，并用水平面上的 $K$ 内接 Euclidean 球，得
$$
   \frac{m_*}{\sqrt2}\le s_c\|u\|_\infty
             \le\frac{1}{2\pi}\int_0^{2\pi}\sigma(e_\theta)\,d\theta
             \le \frac4\pi m_* .
$$
若 $K$ 是 Euclidean 球则精确为 $s_c\|u\|_\infty=m_*$。一般情形的精确值由 (5) 的闭路费用比下确界给出。
