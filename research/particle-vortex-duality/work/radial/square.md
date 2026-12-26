# 物理尺度的热场由横向场的局部平方恢复

**研究推导，待复核。** 使用[粗标量的常量投影](coarse.md)、[粗键的局部实平移](../gauge/probe.md)及[涡线角、横向场和热场的共同极限](../lattice/phase.md)。工作在原 GG 的正 Poisson 概率，$B,T$ 正是最后一页的横向场和真实模长热场。先固定普通配平点，亦可用具备相同高层估计的齐次可微点或指定单侧真空。$\epsilon=d5^{-N}$，$a=d5^{-h}$，$g=e\sqrt a$，$c_e=e/(2\pi)$。先逐层热力学极限、再去格距，最后 $h\to\infty$。

## 结论

固定一枚高度 $h$ 的实单位方向键模板 $w$，在格步坐标中不变，$d w\ne0$。取[面窗换算 (6)–(7)](../gauge/vertex.md#两次极限下的面窗)的 $v$，即 $\mathcal C_\infty v=d w$ 的一份指数衰减代表。相应的连续帐篷测试记为 $h_v$，取
$$
    \lambda_w=\mathcal D_2(v)
        =\int |p|^{-2}|\Pi_T(p)\widehat h_v(p)|^2
                                         \frac{d^3p}{(2\pi)^3}>0 .
$$
它有限且严格正，因为 $\mathcal D_0(v)>0$ 由 $d w\ne0$ 及该页的投影公式得到。令
$$
         v_{a,x}(y)=a^{-3/2}h_v(y/a-x),\qquad
         L_{a,x}=\frac{B(v_{a,x})}{c_e g},\qquad x\in\mathbb Z^3 .
$$
上圆圈表示减实际期望。对任意实光滑紧支 $f$，在物理联合律上有
$$
 \boxed{\qquad
       \frac{e}{\lambda_w}\,a^2\sum_x f(ax)
                           (L_{a,x}^2)^\circ
                     \longrightarrow T(f)^\circ
                              \qquad\text{于 }L^2 .
        \qquad}                                                     \tag{1}
$$
允许在每个 $v_{a,x}$ 上只保留距 $a x$ 为 $O(a|\log a|^2)$ 的部分。因此在每个开集内，热场由同一开集内的横向场可测，均值用该处方的确定常数。这里没有将概率空间换成实际磁通 $J$ 的正积分空间。

特别在[单个强度的取等条件](intensity.md#结论)和[一个间距的恢复](vortex.md#一次条件期望)中，$\sigma(B,T)$ 可以换为 $\sigma(B)$。这一步不要求独立证明涡线角本身对横向场可测。相比[短距极限中的平方恢复](../lattice/quadratic.md#局部公式)，(1) 求出的是原来相互作用律里的固定物理热窗。

## 一枚模板的两种读法

以下计算 $B$ 侧的平方矩时，用另一个正积分中的 $Y=J/c_e$。对固定槽数，二者与热场的关系是
$$
    \mathbb E_{\rm vor} e^{B(z)/c_e+T(f)}
         =e^{\|\Pi_T z\|^2/2}
                         \mathbb E_{\rm real} e^{iY(z)+T(f)} .     \tag{2}
$$
这是[联合变换](../lattice/phase.md#结论)的无荷式，二次式按双线性延拓。先对光滑紧支做，再按真空二阶范数的各阶矩连续性推广。$L_{a,x}$ 与[固定模板的物质流](../gauge/connection.md#粗键方向)只可能相差一个总符号，因为 $\operatorname{curl}\mathcal A w=\Pi_T h_v$，按[物质流的正源公式](../diagonal/matter.md#横向场)，$\operatorname{curl}(\mathcal A_a w)/e=\Pi_T v_{a,0}/g$。故
$$
                       \sup_{a,x}\mathbb E_{\rm vor}|L_{a,x}|^4<\infty
                                                                    \tag{3}
$$
对充分细的 $a$ 成立。这只用四阶的固定模板界。

令 $s=5^{N-h}$，按[粗键变分的记号](../gauge/probe.md#读数与结论)取
$$
     I_x=I_s(\tau_x w),\quad k_{xy}=(\tau_x w,H_s\tau_y w),\quad
                      U_x=(k_{xx}-I_x^2)/g^2 .
$$
$U_x$ 在本页只表这个二次读数。$I_x$ 在真实增广律按真粗面作线性读数，局部变元平移时才替换成小场读数。$k_{xy}$ 一致按格距离散距离 $|x-y|$ 指数下降。按[精确的面投影](../gauge/vertex.md#两次极限下的面窗)，固定 $h$ 先送前两次极限，$I_x$ 对应 $Y(v_{a,x})$，$k_{xy}$ 对应两窗的横向内积。代表的核内差不改实际读数。可在各个 $s$ 的序列先抽取指数尾模板的极限，所有下述最终量都不依赖该选择。

对 (2) 取源导数得到
$$
 \begin{aligned}
    \mathbb E_{\rm vor} L_{a,x}^2
        &=\lim\mathbb E_{\rm real}U_x,\\
    \operatorname{Cov}_{\rm vor}(L_{a,x}^2,T(f))
        &=\lim\operatorname{Cov}_{\rm real}(U_x,T_N(f)),\\
    \operatorname{Cov}_{\rm vor}(L_{a,x}^2,L_{a,y}^2)
        &=\lim\left\{\operatorname{Cov}_{\rm real}(U_x,U_y)
             +\frac{2 k_{xy}^2-4 k_{xy}\mathbb E_{\rm real} I_x I_y}
                         {g^4}\right\}.
 \end{aligned}                                                      \tag{4}
$$
这里 $\lim$ 总指已经说明的前两次极限。末行两个交叉项不可直接丢去，后面在近点改用 (3)。

## 在互离根处换成粗标量

记 $\ell=-\log g$。对每个根 $x$，用[局部平移恒等式](../gauge/probe.md#局部平移恒等式)的同一小表和同一 $\partial$，令
$$
             A_x=g^{-2}\left(V''-k_{xx}-(V'-I_x)^2\right).
$$
$A_x$ 取在半径 $C_*\ell$ 的局部表，离开小表时可置零，上确界为固定对数幂，下文可将 $C_*$ 在选 $d,e$ 前取到足够大。$\partial$ 沿实际角增量 $g\lambda \tau_x w$ 对 $\lambda$ 在零点求导。由[阶数展开 (6)](../gauge/probe.md#分出两种阶数)，
$$
       A_x=L_t(w)+[D_w-J_w^2]_x+
                 g[F_3]_x+g^2[F_4]_x+O_{L^2}(g^3\ell^C).          \tag{5}
$$
符号并入 $F_3,F_4$。$F_3$ 的每个单项式恰有一枚面槽。所有模板均为固定次数和对数幂系数，可先将指数行尾截入上述半径。$L_t(w)$ 是不含数据的常数。

对 $|x-y|>C_1\ell$，$C_1$ 充分大，在前两次上极限意义有
$$
 \begin{aligned}
  |\mathbb E_{\rm real}(U_x-A_x)|&\le C g^{10}\ell^C,\\
  |\operatorname{Cov}_{\rm real}(U_x,U_y)
                 -\operatorname{Cov}_{\rm real}(A_x,A_y)|
                      &\le C g^8\ell^C .
 \end{aligned}                                                      \tag{6}
$$
对固定 $f$，若 $a x$ 离其支撑至少固定正距离，还有
$$
    |\operatorname{Cov}_{\rm real}(U_x-A_x,T_N(f))|
                                     \le C_f g^{10}\ell^C.         \tag{7}
$$
这里需比一枚键期望的两阶公式更小的**绝对误差**，因此列出变元平移的精度。

在[真实正活动积分](../gauge/boundary.md#只保留一份无违反的权重)里，给根 $x$ 的变化留一只固定物理盒和固定余地，先读至高度 $h$。在该处局部换元时若另有读数 $D$，只要它在平移下不变，就可以乘在同一积分中。给定小表内的局部密度比由[增量公式 (4)](../gauge/probe.md#局部平移恒等式)为
$$
        \exp[-\mathcal V(A+\lambda\tau_x w,Z)
                         +\mathcal V(A,Z)+O(g^{24})] .
$$
真面行尾 $I_x$ 换到局部表可先取误差 $O(g^{24})$，小场外误差小于任意幂。取 $\lambda=\pm g^6$。对 $1$ 用对称二差，对 $I_x$ 用对称一差，按该处 $I_x\mapsto I_x+\lambda k_{xx}$，得到
$$
  \mathbb E D\big((V')^2-V''\big)
               =O(g^{12}\ell^C\max(1,\|D\|_\infty)),\qquad
  \mathbb E D(I_x V'-k_{xx})
               =O(g^{12}\ell^C\max(1,\|D\|_\infty)).
$$
确实固定实表内所需至四阶的方向导数为对数幂，对称差商误差为 $O(g^{12}\ell^C)$，密度的数值误差至多付 $g^{-12}$。只对参考增量的光滑函数求导，真实锐截断不用求导。像集的差异仍在守卫例外内。两式组合给 $\mathbb E D(U_x-A_x)$ 的 $g^{10}$ 误差。

在 (6) 中先取 $D=1$，再取 $D=U_y$，后者的模板截到半径 $C_*\ell$，上界取 $C g^{-2}\ell^C$，以真实真面高斯尾和守卫恢复。两根切口在同一只固定物理盒中即可，因改变只在 $x$ 的一枚模板上，$D$ 在局部平移下不动。交换两根，再取 $D=A_x$ 即得二根替换。局部小表的树路径、截断和延零只读各自的邻域。选 $C_1$ 也使 (4) 末行的交叉项至多 $C g^8$。

在 (7) 中，选取只含 $a x$ 邻域的标记活动盒，让 $\operatorname{supp} f$ 的最细数据**留在外面**。这里盒及其余量可按给定两支撑间距取任意固定正数。具体沿[外部一枚标记](../gauge/boundary.md#盒外作为一枚标记)将固定扩大盒的补集全部保留，铺分和移除只再侵入 $O(a(1+\ell))$。改动处距保留标签的格步距离仍大于任意固定倍 $\ell$，守卫用覆盖此盒的固定多个 $d$ 盒。所用的是[球心区的单点开关及指数行尾](../gauge/probe.md#局部平移恒等式)，不使用大盒的体积边界误差。$\operatorname{supp}f$ 中的模长完全不变。取 $D=T_N(f)$ 先按 $\ell^3$ 截断，按[真实热窗的高矩界](../guard/thermal.md#结论)撤掉截断，代价小于 $a$ 任意幂。即得 (7)。

## 空间和的极限

记 $S_h(f)=a^2\sum_x f(ax)(L_{a,x}^2)^\circ$，$R_h(f)=a^2\sum_x f(ax)A_x^\circ$。在真实增广律，由 (5)、[三种投影收缩 (4)](coarse.md#三种收缩)和[常量二次项 (2)](coarse.md#结论)得到
$$
            R_h(f)=\frac{\tau_s(D_w-J_w^2)}e\, T_N(f)^\circ
                                      +o_{L^2}(1).                 \tag{8}
$$
确实 $g F_3,g^2 F_4$ 在空间和里分别至多付
$C\ell^C g a^{-1}a^{2/3},C\ell^C g^2 a^{-1}a^{1/3}$，余项付 $C g^3 a^{-1}\ell^C$，全部趋零。由[第一 Schur 系数及其极限](../gauge/vertex.md#两个恒等式)，$\tau_s(D_w-J_w^2)\to\lambda_w$。

把 (4) 末行用于两个空间和。在 $|x-y|\le C_1\ell$ 的根对上，Poisson 侧直接用 (3)，实际 $A$ 侧直接用对数幂矩界。这一切的总贡献至多 $C a^4 a^{-3}\ell^C=o(1)$。远根对才使用 (6)，总误差至多 $C a^4 a^{-6}g^8\ell^C=o(1)$。所以对任意固定光滑紧支 $f,f'$，
$$
       \lim_{h\to\infty}\mathbb E_{\rm vor} S_h(f)S_h(f')
          =(\lambda_w/e)^2
                       \mathbb E_{\rm vor}T(f)^\circ T(f')^\circ .
                                                                    \tag{9}
$$
右边用热场在两份概率的边缘相同。若 $f,f'$ 支撑互离，由 (4)、(7) 和 (8) 还有
$$
       \lim_{h\to\infty}\mathbb E_{\rm vor} S_h(f)T(f')^\circ
          =(\lambda_w/e)
                       \mathbb E_{\rm vor}T(f)^\circ T(f')^\circ .  \tag{10}
$$
(8) 始终在真实积分中使用，(9)–(10) 只在矩的层面转回另一份概率。没有令两个不同表示的随机变量直接相减。

## 消去最后一个接触并限制支撑

将任意 $f,f'$ 在固定盒内按边长 $r$ 作光滑单位分解，振幅一致有界。先固定 $r$ 送 $h\to\infty$。互离各项已有 (10)，相邻小盒至多 $C r^{-3}$ 对。由[热场的短距二点](../gauge/short.md#结论)及热窗二阶范数连续性，
$$
            \|T(f_i)^\circ\|_2\le C r^2 .
$$
这里用的是含接触的热场协方差。由[热场的全谱](../gauge/atom.md)或该短距页的高频式，协方差乘子至多按 $|p|^{-1}$ 下降，没有额外白噪声；在原点的可能有限质量低频部分也满足上式。由 (9) 对每个固定 $r$ 的极限，$S_h(f_i)$ 的二范数上极限同阶。用 Cauchy–Schwarz，所有相邻项的总上极限至多 $C r$。送 $r\downarrow0$，得到一般 (10)。结合 (9)–(10) 开平方即证 (1)。

因 $v$ 的指数行尾，$h_v$ 在半径 $|\log a|^2$ 外的二范数比 $a$ 任意幂更小。对 $B$ 用[横向场的次高斯矩](../diagonal/matter.md#横向场)，撤掉这一尾时每份 $L_{a,x}$ 的四阶范数误差只多 $g^{-1}$，空间和只多 $C a^{-1}$。故对 (1) 无影响。截断后可在给定开集内作光滑近似，每个 $a$ 只含有限个窗。这样得到所称局部可测性。
