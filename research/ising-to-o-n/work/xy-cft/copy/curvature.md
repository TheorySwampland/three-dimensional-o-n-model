# 反向曲率只需达到磁维数减去二分之一

**条件定理，研究推导待复核。** 在三维零场自由 XY、$\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)下，取 $d=\Delta-1/2\in(0,1/4)$。用[外楔交](../action/moment.md)的
$$
                 H=P_u,\quad p=P_v,\quad Q=P_{y^2}=p(Y^2+R^2).
$$
这里 $R$ 是外楔交半径。以下加强[反向曲率判据](../weakform/curvature.md)，不要求角算子笔的一次项有自伴实现或弱交换子上界。

## 结论

设在 $p$ 的正紧段及 $Q$ 的有界段有谱支撑的 $\operatorname{Dom}H^2$ 向量 $\xi$ 都有
$$
       \boxed{\qquad
          Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle
                                     \ \ge\ d\, H[\xi].
             \qquad}                                                \tag{1}
$$
则全部磁矩共形。等价的局部假设是[任意一个有非零谱投影的小开盒](../weakform/curvature.md#一个开盒中的检验)上，令 $r_O(E)$ 为上式左端除以 $H[\xi]$ 在 $E<H[\xi]<2E$ 的单位测试中的下确界，要求
$$
                      \limsup_{E\to\infty} r_O(E)\ \ge\ d .
                                                                    \tag{2}
$$
这是因为[光向复制及高能推进](../weakform/curvature.md#光向移远及推进)给出局部高能极限等于全局下确界。这里只用下确界的等式。该文从阈值一推出共形的凹性论证并不直接适用于 $d<1$。

这里尚未得到 (1) 所需的严格正下界。给定 W，若不共形，则每个小开盒上所有充分高的能量档都存在曲率比严格低于 $d$ 的向量，且亏损有一个共同正下界。若不先使用磁维数的数值，(1) 右侧取 $H[\xi]/4$ 已足够。

## 消去横向坐标

在[共同表示](../atlas/causal.md#三种半径)中
$$
        pH=H_Y+H_*,\quad Q/p=Y^2+Q_*,\qquad
        H_Y=-\partial_Y^2/4,\quad H_*=\mathsf M^2/4,\quad Q_*=R^2 .
$$
取 $p$ 的正紧支单位波包、$Y$ 的光滑紧支单位波包 $g$ 及重数空间中有界 $R$ 支撑的 $\zeta\in\operatorname{Dom}H_*^2$，后者亦取单位范数。代入 (1)，约去 $1/p$ 的平均，得
$$
       H_Y[g]+ Q_*[H_*\zeta]-\Re\langle H_*^2\zeta,Q_*\zeta\rangle
                         \ge d\left(H_Y[g]+H_*[\zeta]\right).
$$
这里 $Y^2$ 与 $R^2$ 分属两份，混合项展开后完全消去，横向一项由两次普通分部积分给 $H_Y[g]$。把 $g$ 的宽度任意放大，得到[径向单侧条件 (1)](harmonic.md#单侧曲率下的低谱零能方程) 的 $h=d$。以下只需要该径向条件。

## 带高斯权的物理伸缩

仍令 $K_*=H_*+Q_*$，$E=\operatorname{Dom}H_*^{1/2}$。固定 $0<\lambda<d$ 及 $P=\mathbf1_{[0,\lambda]}(K_*)$。写 $S_t$ 为物理伸缩在重数空间上的作用，有
$$
       S_t^* R S_t=e^t R,\qquad S_t^* H_* S_t=e^{-2t}H_* .
$$
对 $\eta=P\eta$ 和任意实 $t$，置
$$
           F_t\eta=e^{-Q_*} S_t f_\eta
                  =S_t e^{(1-e^{2t})Q_*}\eta,\qquad
                 f_\eta=e^{Q_*}\eta .                               \tag{3}
$$
第一式内的 $f_\eta$ 沿用[局部方程](harmonic.md#结论)，在每个有界半径段读取。第二式由半径的伸缩给出。若 $t<0$，正指数系数仍严格小于一，故由[指数界 (2)](harmonic.md#结论)知 $F_t$ 从 $P$ 的像有界地映入 $K_*$ 形式域。若 $t\ge0$，由光滑有界半径乘子立即得同一结论，$t=0$ 为恒等。

对任一有界半径的形式测试 $\psi$，由[径向一次项](harmonic.md#半径截断的基本式)及[局部零能方程 (3)](harmonic.md#结论)，有
$$
       \langle\psi,K_*\eta\rangle=-iL(e^{-Q_*}\psi,f_\eta).
                                                                    \tag{4}
$$
这一步只把[加权配对](harmonic.md#得到指数权)用于有界半径测试，亦即先把 $f_\eta$ 在其支撑的稍大邻域截断，按相位多项式比较。没有在全空间上应用 $e^{Q_*}$。$S_t f_\eta$ 仍解局部零能方程，由 $H_*$ 的精确伸缩所得。$L$ 在物理伸缩下不变，因为 $Q_*$ 与 $H_*$ 的缩放因子正好相反。因此
$$
 \begin{aligned}
       K_*(\psi,F_t\eta)
          &=-i L(e^{-Q_*}\psi,S_t f_\eta)\\
          &=-i L(S_{-t} e^{-Q_*}\psi,f_\eta)\\
          &=\langle e^{Q_*} S_{-t} e^{-Q_*}\psi,K_*\eta\rangle
            =\langle\psi,F_t K_*\eta\rangle .
 \end{aligned}                                                       \tag{5}
$$
所有测试仍有有界半径。由其在形式域中的稠密性，$F_t\eta\in\operatorname{Dom} K_*$，且 $K_*F_t\eta=F_t K_*\eta$。迭代得 $\|K_*^n F_t\eta\|\le\|F_t P\|\lambda^n\|\eta\|$。谱定理给 $F_t\eta=P F_t\eta$。于是 (3) 中的全部 $F_t$ 都在同一低谱上有界且与 $K_*$ 交换。由 (3) 的局部写法，
$$
                          F_s F_t=F_{s+t},\qquad F_t^{-1}=F_{-t} .
$$
这里负时间的有界性保证了满射，不能仅从正时间的收缩推出。

## 低谱上动能和二次矩相等

对 $\eta=P\eta$ 有
$$
               H_*[\eta]=Q_*[\eta]=\tfrac12 K_*[\eta].              \tag{6}
$$
用[指数界 (2)](harmonic.md#结论)记 $f_s=e^{sQ_*}\eta$，$0<s<1$。用[切开式 (4)](harmonic.md#半径截断的基本式)的极化形式，在实半径乘子 $g=e^{-sQ_*}$ 上有
$$
          H_*[\eta]=\Re H_*(f_s,e^{-sQ_*}\eta)+s^2 Q_*[\eta].
$$
$g$ 可由光滑截断在值及导数上一致逼近，或直接用高斯的 Fourier 表示。$e^{-sQ_*}\eta$ 在 $s\uparrow1$ 时的形式范数有界，而 $H_*[f_s]\to0$，所以第一项趋零。给出 (6)。

由 (3)，在 $t=0$ 右微分有
$$
          \left.\frac d{dt}\|F_t\eta\|^2\right|_{0+}
                  =-4Q_*[\eta]=-2 K_*[\eta].
$$
在整个低谱上是算子范数意义的二次式导数，因为 (2) 的指数权使任意固定 $Q_*$ 矩有共同上界。故 $V_t=e^{tK_*}F_t$ 在 $P$ 的像中为酉。具体地，设 $A_t=F_t^*F_t$ 限在该子空间。由 $F_{t+s}=F_s F_t$ 的群律、导数及 (5)，
$$
                \frac d{dt}A_t=-2K_* A_t,\qquad A_0=1.
$$
可以先取右导数，或直接对 (3) 的平方范数在每个有限 $t$ 附近用指数权微分。故 $A_t=e^{-2tK_*}$，再用可逆性得结论。

## 一枚磁点的权

正时间下 $F_t=S_t e^{-(e^{2t}-1)Q_*}$。真磁点标签 $\gamma$ 满足
$$
          S_t\gamma=e^{dt}\gamma,\qquad e^{-aQ_*}\gamma=\gamma
                                                \quad(a\ge0)
$$
在 $E^*$ 中，前式用质量表示，后式用[一次半径中趋于零的高斯](drift.md#在整步上读取磁点)，只需二次矩比较。于是
$$
      \langle\gamma,F_t\eta\rangle=e^{-dt}\langle\gamma,\eta\rangle
                         \qquad(t\ge0,\ \eta=P\eta).
$$
因 $V_t$ 是低谱中与 $K_*$ 交换的酉，取该子空间中泛函范数可得
$$
                   \|e^{-tK_*}P\gamma\|=e^{-dt}\|P\gamma\| .
$$
左侧至少为 $e^{-t\lambda}\|P\gamma\|$，而 $\lambda<d$，故 $P\gamma=0$。令 $\lambda\uparrow d$，由[磁点的正振子检验](oscillator.md#结论)得全阶共形。

该证明只用 (1) 的径向部分，并在最终一步用 $d<1/4$ 的定量高斯比较。物理伸缩在半径零处的真实作用得到保留。没有从形式二重交换子写出未经定义的自伴漂移群。
