# 大正质量下磁通生成泛函的全长度首项

**研究推导，待复核。** 取[原闭 Villain 模型](unique.md)的固定 $\kappa,d,e$，$t\to+\infty$ 为物理质量平方增量，每个 $t$ 先取周期热力学及连续极限。容许任一周期聚点、单侧真空及同一 $t$ 的任意这类混合。令
$$
   h_L(x)=L^{-3/2}h(x/L),\qquad Y_L(h)=Y(h_L),\qquad
   \alpha=\frac{e^2}{\sqrt t},\quad u=L\sqrt t,\quad
                \beta=\min(\alpha,e^2 L).
$$
$Y=J/c_e$，$c_e=e/(2\pi)$。$R_L(h)=R(h_L)$ 是[互补物质场](../diagonal/matter.md#横向场)，特别 $R_L(\operatorname{curl}b)=e\sqrt L\,K_L(b)$，物质流的窗为 $L^{-1}b(\cdot/L)$。各场分别取期望，不需有共同正概率。记 $c(h)=\|P_T h\|_2^2$，
$$
   d_{t,L}(h)=\alpha\int
      \frac{\Pi_1(|p|^2/u^2)}{|p|^2/u^2}\,
                |\widehat h_T(p)|^2\,\frac{d^3p}{(2\pi)^3}
        =e^2 L\int\frac{\Pi_u(|p|^2)}{|p|^2}
                      |\widehat h_T(p)|^2\,\frac{d^3p}{(2\pi)^3},
$$
$\Pi_m$ 见[有质量极化](screening.md#极化与全窗极限)，在零点取连续商。以下 $\beta$ 只表误差尺度。

## 结论

对固定的有限组实 Schwartz 窗和任意复系数的线性组合 $h$，$c,d$ 作双线性延拓，在 $0<L<\infty$ 一致，系数在紧集一致，
$$
 \boxed{\begin{aligned}
     \mathbb E e^{Y_L(h)}
          &=\exp\big((c(h)-d_{t,L}(h))/2\big)+o(\beta),\\
     \mathbb E e^{R_L(h)}
          &=\exp\big(d_{t,L}(h)/2\big)+o(\beta).
 \end{aligned}}                                                     \tag{1}
$$
同样的加性误差适用于任意固定阶导数。因此全部 $n\ge3$ 阶截断磁通及物质互补场矩是 $o(\beta)$，包括任意重叠窗。$u$ 有限时有[各高阶更小尺度的明确系数](screening.md#极化与全窗极限)。若 $u\to\infty$，则 $d_{t,L}(h)=\alpha c(h)/(24\pi)+o(\alpha)$。若 $u\to0$，则
$d_{t,L}(h)\sim(e^2 L/16)\int |p|^{-1}|\widehat h_T|^2\,d^3p/(2\pi)^3$
于实非纵向窗。

证明还给出对实 Schwartz 窗和任意固定 $s>0$ 的
$$
          \mathbb E R_L(h)^2(\cosh(sR_L(h))-1)=o(\beta).            \tag{2}
$$
特别，任一固定正幅度以外的物质互补场所携带的二阶矩只占 $o(\beta)$。这排除了由概率与 $\beta$ 同阶的大涨落产生首项的可能。这里未证明将单份 $R_L$ 除以 $\sqrt\beta$ 后一律高斯。

## 方差的两个读法

固定 $L,t$，精确互补式为
$$
    \chi(s)=\mathbb E e^{isY_L(h)}
          =e^{-c(h)s^2/2}\,\mathbb E e^{s R_L(h)},\qquad
    \delta=\mathbb E R_L(h)^2=c(h)-\mathbb E Y_L(h)^2 .             \tag{3}
$$
对所有 $L$，
$$
                         \delta=d_{t,L}(h)+o(\beta).                \tag{4}
$$
确实在 $u\ge1$ 用[全动量的留数公式](../convex/residue.md#结论)，可微点与两侧真空直接积分即可，任意周期聚点由[两端的二阶比较](../current/coulomb.md#结论)夹住。更明确地，比较质量先取趋近 $t$ 的左右可微点，二阶型均可过单侧极限。在 $u\le1$，任取趋于 $u_0\in[0,1]$ 的子列，对长度 $L$ 用[有质量窗口的 (1)](screening.md#极化与全窗极限)，除以 $e^2 L$ 后得到 $\Pi_{u_0}(|p|^2)/|p|^2$ 的积分。$d$ 中同样成立，因为 $\Pi_u(|p|^2)\le |p|/16$。紧性给一致结论。特别对实窗 $\delta=O_h(\beta)$。

## 一份长波试验的二次分部积分

先令 $h=e_j\times\nabla\zeta$，$\zeta$ 为实光滑紧支，$c=c(h)>0$。沿[长波角响应的绝对误差 (2)](../convex/packet.md#结论)的有限环面、方向和记法，$t=2Be^2/a,\ a=d5^{-h_0},\ g=e\sqrt a,\ m=\sqrt{2B}g,\ r=a/L$。$h_0$ 仅为高度号。先要求 $u=m/r\ge g^{-1/8}$。用该页的 $O=(X_{h_0},v^0)$、$D_w,H_w$，在真实角变分 $\partial$ 下有
$$
          q:=\partial O=(Dw,v^0),\qquad \partial q=0 .
$$
因为所用压平表只读离散标记，真面差额的保留部分不受变分影响，见[原正积分的两次变分](../current/patch.md#两次分部积分)。由[压平表的逐点及全空间误差](../current/mask.md#逐点和全空间误差)，
$\|q-\|v^0\|^2\|_2$ 小于 $g$ 任意幂，且 $\|v^0\|^2=c+O_\zeta(r)$。这里 $r\le m g^{1/8}=o_B(\alpha)$。$O$ 的各固定阶矩由真粗面次高斯性一致控制。

对 $f(x)=e^{isx}$，在条件 Haar 积分中将 $D_w f(O)$、$q f'(O)$ 和 $O f(O)$ 依次作一次分部积分得
$$
 \begin{aligned}
     \mathbb E D_w^2 f(O)&=\mathbb E H_w f(O)+\mathbb E q^2 f''(O),\\
     \mathbb E D_w O f(O)&=\mathbb E q(f(O)+O f'(O)).
 \end{aligned}
$$
可先按正密度 $p$ 的 $\partial^2p=p(D_w^2-H_w)$ 理解第一式，角乘子的平坦边界和可积性同所引两次变分。取 $s$ 在实紧段，并展开 $\mathbb E (D_w-O)^2 f(O)$，得
$$
 \begin{aligned}
   \mathbb E (H_w-c)f(O)
       &=\mathbb E (D_w-O)^2 f(O)\\
       &\quad+\mathbb E[-O^2 f(O)+c f(O)+2c O f'(O)-c^2 f''(O)]
           +o_B(\alpha).                                          \tag{5}
 \end{aligned}
$$
这一步保留 $\partial O$ 而后用 $c$ 替换，对 $O f'$ 的误差由 $q-c$ 的二阶矩控制。

按[带权角 Hessian](../convex/packet.md#结论)，在先送每层体积、去格距，再送 $h_0$、最后送 $B_*\to\infty$，$B\in[B_*,5B_*]$ 的次序下，左侧可换为 $\alpha c\,\mathbb E f(O)/(24\pi)$，右侧第一项可删，均为 $o(\alpha)$ 的误差。其余各项只读 $O$。固定高度、长度及质量，前两次极限后其窗是[帐篷合成窗](../current/photon.md#从粗面读一个横向窗)，和 $h_L$ 二阶范数之差 $O_\zeta(r)$。由次高斯界，(5) 改为 $Y_L(h)$ 只付 $O_{\zeta,s}(r)$。若所取共同方向导致 $O$ 整体反号，反号对称给同一公式。于是
$$
        (\partial_s+cs)^2\chi(s)
           =\alpha\,\frac{c}{24\pi}\chi(s)+o(\alpha) .              \tag{6}
$$
代入 (3) 得
$$
     \mathbb E R_L(h)^2\cosh(sR_L(h))
       =\alpha\,\frac c{24\pi}\mathbb E e^{sR_L(h)}+o(\alpha).
$$
$\mathbb E e^{sR_L(h)}\to1$ 由 (4) 和次高斯界，比较 $s=0$ 得 (2)。

## 其余长度与参数顺序

当 $u<g^{-1/8}$，由 $L=u/\sqrt t\to0$，可用[整条正半轴上的物质流矩比较 (3)](crossover.md#不同质量下的正核)及[零基线短距界](connection.md#放回任意物理长度)。因此
$$
       \|R_L(h)\|_8\le C_\zeta e\sqrt L,\qquad
   \mathbb E R_L(h)^2(\cosh(sR_L(h))-1)
                             \le C_{\zeta,s} (e^2L)^2 .
$$
后一式用 Taylor 的二阶余项、Cauchy–Schwarz 及同一场的次高斯界。除以 $\beta$ 后，当 $u\le1$ 只付 $C e^2 L$，$1\le u<g^{-1/8}$ 时至多 $C\alpha g^{-1/4}=o_B(1)$。

对任意 $t$ 充分大及固定 $B_*$，可选 $h_0$ 和 $B\in[B_*,5B_*]$ 使 $t=2Be^2/a$，因为相邻 $a$ 比五。给定这些参数，前述两种长度覆盖全部 $L$，每个 $L$ 都只在送体积和去格距前固定。先送 $t\to\infty$，再送 $B_*\to\infty$，即得无参数限制的 (2)。上述估计对固定支撑上的有界光滑 $\zeta$ 族一致，因[角 Hessian 上界](../convex/packet.md)只按上确界、差分和有限阶测试范数估计，方差误差由[一致乘子界](../convex/residue.md#结论)乘二阶范数。测试族中即使 $c$ 趋零，(5)–(6) 和矩比较均未除以 $c$。$c=0$ 时 (2) 平凡。

说明一般周期候选的传递。先只在可调用带孔正分解的环面上取聚点，按[可微点唯一性](unique.md#结论)即可覆盖每个压强可微点。对固定 $s$ 的实矩母函数，(2) 及 (4) 给 $\mathbb E e^{sR_L}=1+s^2d_{t,L}/2+o(\beta)$。对每个固定的 $t,L$ 从相邻可微点取单侧极限，因 $d_{t,L},\beta$ 对正 $t$ 连续，且误差在全部大 $t$ 和 $L$ 一致，上式传到两端。对[折点处其余候选 (4)](unique.md#两份单侧律与折点)，磁通实特征函数夹在两端之间，故按 (3) 物质互补场的实矩母函数亦然。再用 (4) 及
$x^2(\cosh(sx)-1)\le C_s(\cosh(2s x)-1-2s^2x^2)$
得到 (2)，无须给每个中间态指定一列满足额外可除条件的有限格。有限组窗的这些结论也对同质量的混合成立。

## 任意 Schwartz 窗

在物质侧令 $\mathcal F_s(x)=x^2(\cosh(sx)-1)$，这是偶凸函数。对 $\sum_j a_j X_j$，若 $\sum_j|a_j|\le A<\infty$，有
$$
       \mathbb E\mathcal F_s\!\left(\sum_j a_j X_j\right)
                  \le A^{-1}\sum_j |a_j|
                         \mathbb E\mathcal F_s(A X_j).
$$
无限和以均方收敛及 Fatou 解释。对 $\widehat b_h=i p\times\widehat h/|p|^2$，有 $P_T h=\operatorname{curl}b_h$，
$|\nabla^k b_h(x)|\le C_{k,h}(1+|x|)^{-2-k}$。这可由 Newton 核的一阶导数和 $h$ 卷积，在 $|y|\le|x|/2$ 把导数放在核上，余处移到快速衰减的测试上。用实空间的中心球和二进光滑分割，写
$$
       b_h(x)=\sum_{j\ge0} 2^{-2j} b_j(x/2^j)
$$
其中 $b_j$ 支在同一紧集，全部固定阶导数一致有界。于是 $R_L(h)$ 为 $2^{-3j/2} R_{2^j L}(\operatorname{curl} b_j)$ 之和，按三分量分成上一节测试，符号无关。因 $\beta(t,2^j L)\le 2^j\beta(t,L)$，凸函数不等式右边的损失为 $\sum 2^{-j/2}<\infty$。故得任意实 Schwartz 窗的 (2)，同样适用于有限组窗的有界实组合。

## 复源与全部固定阶矩

由 (2)，对有限个实窗 $h_i$ 和任意固定 $C$，
$$
      \mathbb E\left[\Big(\sum_i |R_L(h_i)|\Big)^4
                        e^{C\sum_i|R_L(h_i)|}\right]=o(\beta).
$$
确实可用 $\mathcal F_s$ 在充分大 $s$ 的支配及同样的凸性。对复系数的组合取指数级数，奇数阶期望为零，四阶起余项由此控制。用 (4) 极化并注意 $\beta^2=o(\beta)$，给出 (1) 第二式。由 (3) 对有限组窗整延拓即得第一式。Cauchy 公式给全部固定阶的同阶导数误差，零附近取对数也成立。
