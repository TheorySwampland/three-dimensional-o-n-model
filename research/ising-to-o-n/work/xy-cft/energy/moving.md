# 任意压强下的联合位移与一次热化

**研究推导，待复核。** 三维最近邻零场 XY，取 $\beta_\chi$ 的真自由平面。使用[矩形联合位移](../modular/toeplitz.md)和[全外端直接核分解](../action/direct.md)，保留随半径变动的压强上界。本页的联合位移包括内外共享同一参考的测试。

## 能量单位

物理空间格距为 $1/R$，$H$ 为原格能量。固定 $\alpha\ge0$，按[压强参数](../action/direct.md#几何与参数)写
$$
       \mathcal P_R=1+\sup_{m=2^i,\ 4\le m\le R}
            (m/R)^\alpha\big(\log Z(m,m,m)-\mathsf p m^3\big).
$$
无条件有 $\mathcal P_R\le C R^{1-\delta_0}$，某个 $\delta_0>0$。以下任取
$$
              \mathcal P_R\le g_R=o(R),\qquad
              K_R=(\gamma R/g_R)H,\qquad P_E^R=\mathbf1_{K_R\le E} . \tag{1}
$$
$\gamma>0$ 是[矩形位移](../modular/toeplitz.md#结论)所取的固定小常数。

给定固定有界开矩形 $A\Subset W$，$C=W^c$，取任意参考空间 $D_R$。在任意格距超滤下，取 $\mathcal R$ 为所有固定有限 $E$ 的 $\operatorname{Ran}[P_E^R]$ 之并在带参考超积中的闭包。记 $b$ 为单次压缩，$K$ 为 $[K_R]$ 在此处的正能量实现，$\alpha_s$ 为 $e^{isK}$ 的共轭作用。精确地，在每个有限带上由有界超积定义 $K$，再取并的闭包。

## 联合正曲线

令 $\mathcal A$ 为逐格 $\mathcal B(A C D_R)$ 的范数超积。存在固定 $d>0$ 和保单位完全正映射
$$
       \Phi_s:\mathcal A\longrightarrow\mathcal B(\mathcal R),
                            \qquad |s|<d ,
$$
满足
$$
 \boxed{\quad
       \Phi_0(F)=b(F),\qquad
       \Phi_s(X)=\alpha_s(b(X)),\quad
       \Phi_s(Y)=b(Y) .\quad}                                       \tag{2}
$$
这里 $X$ 是 $A D_R$ 上的**任意联合**算子列，$Y$ 是 $C D_R$ 上的**任意联合**算子列。二者共享 $D_R$，并不要求它们对易。

记 $P_E=[P_E^R]$，$K_E=K|_{P_E\mathcal R}$。每个 $\Phi_s^E=P_E\Phi_s(\cdot)P_E$ 都有固定盘 $|z|<d$ 上的完全有界全纯延拓，满足
$$
     \|\Phi_z^E\|_{\rm cb}\le e^{(C+E)|\Im z|},\qquad
     \|\Phi_z^E(\cdot)e^{izK_E}\|_{\rm cb}\le e^{C\Im z}
                                               \quad(\Im z\ge0).      \tag{3}
$$
这里 $C$ 与 $E$、超滤及参考无关。若 $\mathcal P_R/g_R\to0$，则可取 $C=0$。若 $g_R\to\infty$，则可取任意固定的盘。最后两句只在相应前提下使用。

## 实时间收缩

按[Toeplitz 估计](../modular/toeplitz.md)置 $G_R=\gamma R h_*(H)$。在未除以 $g_R$ 的时间变量 $t$ 上，取联合映射
$$
       L_t^R(X_0\otimes Y_0)=P_E^R\,Y_0 e^{itG_R} X_0\,P_E^R,
       \qquad B_t^R(F)=e^{-itG_R}L_t^R(F) ,
$$
$X_0$ 只作用 $A$，$Y_0$ 作用 $C$，参考按线性放大。每个固定 $E$ 和充分大 $R$ 时，$P_E^R$ 位于引文的固定原格带内。故有同一正规延拓及引文的 Toeplitz 收缩界。

在 $|t|\le d_1$ 的固定小实段上，有
$$
                  \|L_t^R\|_{\rm cb}\le 1+o_E(1).                    \tag{4}
$$
为说明常数一，令 $\chi$ 为所引文的 Gevrey 窗，取该窗等于一的区间。对 $\chi B_t^R$ 的 Fourier 级数，频率 $|n|\ge N_R$ 的尾按完全有界范数为任意幂小，其中
$$
         N_R=\left\lceil \sqrt{R\max\{g_R,R^\rho\}}\right\rceil=o(R),
                 \qquad \mu/\nu<\rho<1 .
$$
$\mu,\nu$ 是[联合位移 (3)–(4)](../modular/toeplitz.md#次指数的幂次)的幂次。确实，负频率直接用[单投影导数的频尾](../modular/fejer.md#圆周读数)于 $L_t^R$，界为 $C e^{C R^\mu-c|n|^\nu}$。乘上端点 $e^{-itG_R}$ 只引入宽度至多 $E g_R$ 的谱平移。可先多加一份稍宽的 Gevrey 窗，再用引文的卷积论证，端点乘子超出 $N_R/4$ 后频尾仍为伸缩指数小。正频率用反次序式，$\chi B_t^R(F)$ 与 $\chi B_t^R(F^*)^*$ 的差在支撑上至多 $e^{-cR^\nu}$。该项只累加至 $C_0 R$，再高频率直接用 $G_R$ 的全谱有界及上述核展开。论证只用端点谱宽 $o(N_R)$，同时允许任意额外参考。

取支在 $[-M,M]$ 的归一平滑标号 $w_j=c_M w(j/M)$，其中 $M$ 是引文的固定正比例乘 $R$ 后取整，$w$ 是非零光滑紧支实窗，$\sum |w_j|^2=1$。用 $e^{ijt}w_j$ 或其共轭的等距嵌入压缩 Toeplitz 矩阵，得 $\chi B^R$ 与核 $|\sum_j w_j e^{ijv}|^2$ 的圆周卷积，范数至多 $1+o(1)$。该核的归一积分是一，绝对一阶矩为 $O(1/M)$，由两次差分求和即可。频尾以下的多项式按 Bernstein 不等式有导数界 $N_R$ 乘自身上确界。故其上确界不超过
$$
              1+o(1)+C(N_R/M)\sup_t\|\chi(t)B_t^R\|_{\rm cb}.
$$
吸收即得 (4)。使用平滑标号是为避免要求 $g_R\log R=o(R)$。

## 上半盘不付端点能量

若 $t=x+iu$，$0<u\le1$，则有
$$
             \|L_t^R\|_{\rm cb}\le
                     \exp\{ C\mathcal P_R\, u^{-(2+\alpha)}\}.        \tag{5}
$$
分出 $e^{it\gamma R d_*} I$，其中 $d_*$ 是 $h_*$ 的高能常数。对应的联合映射为同层读数乘此数，范数至多一。余下算子 $D_t$ 支在 $H\le h_1$，可写成
$$
              D_t=B_t e^{-c u R H},\qquad \|B_t\|\le 2 ,
$$
因为 $h_*(h)\ge c'h$ 在该段成立。这里 $B_t$ 只是一个谱乘子。

对 $X_0$ 的热映射 $X_0\mapsto e^{-c u R H}X_0 e^{-c u R H}$，核范数至多 $\exp(C\mathcal P_R u^{-(2+\alpha)})$。给出压强变化时的计算。用[热板公共核 (4)](../action/direct.md#两套坐标)和相同正文中[任意矩形的调整](../action/direct.md#任意两层矩形)，秩的对数为 $C(\mathcal P_R+\mathcal P_R^{1-\delta}J^\delta)$，$\delta=(2+\alpha)/(3+\alpha)$。在共同核内由插值得热映射的范数至多 $e^{C\mathcal P_R-c'uJ}$。按[相邻差](warm.md#正时间核分解)取核分解，代价至多
$$
          C\sum_{J\ge1}
                  e^{C\mathcal P_R+C\mathcal P_R^{1-\delta}J^\delta-c'uJ}
                    \le e^{C'\mathcal P_R u^{-(2+\alpha)}} .
$$
由[一次热化的完全正支配](positive.md#只热化一次)，$D_t X_0 D_t^*$ 受同阶费用的正泛函乘恒等按完全正序控制。故 $Y_0 D_t X_0$ 在联合代数上的完全有界范数亦有这一上界。这里的支配泛函可取正规，式 (3) 中以其循环表示给出的延拓亦正规。得 (5)。

对固定 $R$，$L_t^R$ 在复平面全纯，由[固定原格带上的核展开](../modular/toeplitz.md#次指数的幂次)作用于 $H\le h_1$ 部分及余下标量项看出。先在底边落于 (4) 实段的上半菱形上乘
$$
                  \exp\{-\mathcal P_R (b^2-t^2)^{-k}\}
$$
其中 $k>2+\alpha$ 为整数，菱形足够窄。按[端点乘子](warm.md#压住实轴两端)用 (4)–(5)，在一个固定上半小圆盘内得到 $e^{C\mathcal P_R}$ 的界。在其底边保留 (4)，再用上半盘圆弧的调和测度，在固定更小的上半盘有
$$
           \|L_t^R\|_{\rm cb}
                      \le (1+o_E(1)) e^{C\mathcal P_R\Im t}.         \tag{6}
$$
常数独立于固定的 $E$，允许开始适用的 $R$ 依赖 $E$。

## 在实轴拼合

在上半盘读取
$$
                  \Phi_z^{E,R}(F)=L_{z/g_R}^R(F)e^{-izG_R/g_R}.
$$
右端指数只作用于 $P_E^R$，故 (6) 给上半盘 (3) 所需的两项估计，常数 $C$ 改为 $C\mathcal P_R/g_R$，另乘 $1+o_E(1)$。下半盘取 $F^*$ 在共轭点的上式的伴随。实轴两者及一阶导数相差至多 $e^{-c R^\nu}$，由[反次序 (4)](../modular/toeplitz.md#次指数的幂次)得到，端点微分的 $R$ 因子可吸收。

在任意固定可用圆盘上用这两个半圆周的 Cauchy 积分拼成全纯函数。由[直径积分](local.md#矩阵大小只付对数)，在半径缩小后两侧直至实轴的误差均一致趋零，按完全有界范数计算。具体地，沿直径的 Cauchy 项只含上述差，先在最近实点减去它的常数值，用一阶导数界估计余下积分，常数项的积分在远离直径端点处有界。因此对任一联合收缩列，取超积后有固定盘上的全纯极限，实轴保持原有的压缩。逐级矩阵的估计同时保留，故由 Cauchy 公式也可按完全有界范数读取 (3)。

对实 $s$，各有限带的压缩相容，给出整个 $\mathcal R$ 上的完全收缩 $\Phi_s$。因保单位，自动完全正。取 $F$ 只在内侧加参考或只在外侧加参考，开端和末端 $G_R/g_R$ 在每个固定有限带就是 $K_R$，故其作用给出 (2)。$g_R\to\infty$ 时，在令 $R$ 无穷之前可取任意固定半径的 $z$ 盘。这个证明没有对各自与参考纠缠的 $X,Y$ 假设乘积交换。
