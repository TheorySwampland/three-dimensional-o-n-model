# 另一光向平移下的抛物线二阶差

**条件定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 取[非零全格距磁极限 W](../normalization.md)。记
$$
       H=P_u,\quad p=P_v,\qquad Q=P_{y^2}=\int y^2\,d\mu(y).
$$
$Q$ 是[外楔交](../action/moment.md)的抛物线生成元，$H$ 表另一光向的平移生成元。已有[精确速度](../action/speed.md)给出 $H[e^{-isQ}\xi]$ 的二次项为 $Q[\xi]$。本页给反过来的单侧判据。它只用任意一个非零光面谱片，与[一次项的自伴核心](operator.md)无关。

## 一个开盒中的检验

取任意有限张实光滑紧支剖面 $f_1,\ldots,f_m$，允许空表，沿用[光面小盒](../copy/window.md)的共同谱
$$
       z=(p,\sqrt Q,P_{f_1},\ldots,P_{f_m}).
$$
$O$ 是有界开盒，$p$ 的闭区间远离零，$\mathbf1_O(z)\ne0$。在单位向量中仅用
$$
         \xi=\mathbf1_O(z)\xi,\qquad \xi\in\operatorname{Dom}H^2 .
$$
定义
$$
       \mathcal R(\xi)= Q[H\xi]-\Re\langle H^2\xi,Q\xi\rangle .
$$
由[余弦传播](../copy/window.md#热传播)，$H\xi,H^2\xi$ 仍支在 $\overline O$。确实先用 $2(1-\cos(t\sqrt H))/t^2$ 及其平方强逼近，它们对每个坐标分别只扩大 $O(|t|)$。所以两项有限。

给定 $E>0$，令
$$
       r_O(E)=\inf_{\substack{\xi\ \text{如上}\\ E<H[\xi]<2E}}
                                \frac{\mathcal R(\xi)}{H[\xi]} .
$$
有如下结论。
* $r_O(E)$ 在一切充分大的 $E$ 上有测试。$\lim_{E\to\infty} r_O(E)$ 存在，允许 $-\infty$，与 $O$、剖面表无关，等于所有支在某个正紧 $p$ 段、某个有界 $Q$ 段的 $\operatorname{Dom}H^2$ 单位向量中该比值的下确界，记为 $r_*$。
* 若一个这样的盒中有
$$
 \boxed{\qquad
                  \limsup_{E\to\infty}r_O(E)\ge 1,
             \qquad}                                               \tag{1}
$$
则全部磁矩共形。不要求变换律在高能带上有收敛速度，也不要求另一侧二阶差上界。
* 若不共形，必有 $r_*<1$。取任意 $r_*<a<1$，在每个上述开盒及一切充分大的能量档中均能找到 $\mathcal R(\xi)<aH[\xi]$。

未在 XY 从 W 证明 (1)。所测能量是平均值 $H[\xi]$，不是支在窄能量谱带的要求。

## 光向移远及推进

用[光向复制](../copy/pair.md)把一份测试换成两份。以下带 $\Sigma$ 的生成元都取两个因子的和，$\sqrt Q$ 在求和后开方。在任意 $K\Subset O$ 的紧盒中，支于 $K$ 的两份测试且 $E<H_\Sigma[\eta]<2E$ 时，有
$$
       \mathcal R_\Sigma(\eta)\ge r_O(E) H_\Sigma[\eta] .
                                                                    \tag{2}
$$
若有此测试，原来一份的集合也非空。为核对无界矩，按[保持支撑的平滑](../copy/window.md#保持传播范围的平滑)取 $\chi\in C_c^\infty(O)$，在 $K$ 邻域为一，使用
$$
               F(\epsilon\sqrt H)\chi(z),
$$
$F$ 为偶 Schwartz 函数，Fourier 变换光滑紧支，$F(0)=1$。不需要另作伸缩平均。再左乘 $H,H^2$ 均是允许复制的有界算子词，三者在每个坐标都有 $O(\epsilon)$ 的传播，故在其任一像向量上再左乘 $Q$ 也只需用固定的有界连续截断。相应矩阵元在代表列上趋于两份张量和的矩阵元。最后送 $\epsilon\to0$，因 $\eta\in\operatorname{Dom}H_\Sigma^2$，有算子图范数收敛，且 $Q_\Sigma$ 在共同支撑上有界。能量档取开区间，充分靠后的归一测试仍落在其中，得 (2)。

在 $O$ 内取固定单位向量 $\eta$，支撑有紧余量，属于 $\operatorname{Dom}H^2$。先取非零的紧内盒投影，再用刚才的平滑即可。对全域下确界所取任意测试 $\xi$，$H[\xi]>0$，因为 $P_u=0$ 在谱锥上只余一条光射线，旋转及可分性排除其中非零动量的投影。记 $\xi_\lambda$ 为推进后的单位向量，参数使 $H$ 缩放为 $\lambda H$、$p$ 和每个 $P_f$ 缩放为 $\lambda^{-1}$ 倍，含 $Q$。这是[光面推进](../action/horizon.md)的变换律。因此有
$$
 \begin{aligned}
       H_\Sigma[\eta\otimes\xi_\lambda]
                  &=H[\eta]+\lambda H[\xi],\\
       \mathcal R_\Sigma(\eta\otimes\xi_\lambda)
                  &=\mathcal R(\eta)+\lambda\mathcal R(\xi).
 \end{aligned}                                                      \tag{3}
$$
第二行由 $Q_\Sigma$ 的两项分别展开，$H_\Sigma^2$ 的交叉项恰消去 $Q_\Sigma[H_\Sigma(\eta\otimes\xi_\lambda)]$ 的交叉项，不要求 $\eta,\xi$ 有零均值能量。因 $|P_f|\le\|f\|_\infty p$，对 $\lambda$ 充分大，张量始终支在某个 $K\Subset O$ 中。取 $\lambda=3E/(2H[\xi])$ 令 $E\to\infty$，由 (2)–(3) 即得 $\limsup r_O(E)\le\mathcal R(\xi)/H[\xi]$。反向的 $r_O(E)\ge r_*$ 按定义成立。

## 把下界用在整条平移轨道上

假定 (1)。由上节对所有所列紧支撑测试都有
$$
                       \mathcal R(\xi)\ge H[\xi].                   \tag{4}
$$
以下证明对 $\xi\in\mathcal V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q$，$q_\xi(t)=Q[e^{itH}\xi]$ 有限，且
$$
                   q_\xi(t)-t^2H[\xi]\quad\text{为凸函数}.            \tag{5}
$$

先取 $\xi=F(\epsilon\sqrt H)\zeta$，其中 $\zeta$ 支在正紧 $p$ 段及有界 $Q$ 段，$F$ 如上。令 $S=\sqrt Q$。若有界 $T$ 相对 $S$ 的传播宽度至多 $l>0$，则
$$
                     \|[S,T]\|\le c l\|T\| .
$$
把半轴分为宽 $l$ 的半开区间，$T$ 的矩阵只剩有限条对角线。$S$ 与各区间左端点的阶梯函数相差有界且范数至多 $l$，后者与每条分块对角线的交换只乘至多 $2l$，即得该式，先在有界段后延至图域。按[根号的有限传播](../modular/oscillator.md#根号的有限传播)，可用于 $T=\cos(a\sqrt H)$ 和 $l=|a|/2$。因而任意偶 Schwartz 函数 $G$ 都有
$$
       \|S G(\sqrt H)\zeta\|\le c\int_{\mathbb R}
           |\widehat G(a)|\big(\|S\zeta\|+|a|\,\|\zeta\|\big)\,da .
$$
对 $G(r)=e^{itr^2}F(\epsilon r)$ 及任意阶时间导数均适用，且在紧时间段上一致。将 $\widehat G$ 用光滑紧支截断逼近即知 $e^{itH}\xi$ 在 $S$ 图域中光滑，连同两次导数都可在该域以有界 $Q$ 支撑逼近。于是对每个逼近的向量施以 (4)，按 $S$ 图域取极限，得到
$$
 \begin{aligned}
   q_\xi''(t)/2
     &=Q[He^{itH}\xi]-
         \Re\langle S H^2e^{itH}\xi,S e^{itH}\xi\rangle\\
     &\ge H[\xi].
 \end{aligned}
$$

这些 $\xi$ 是 $\mathcal V$ 的共同形式核心。确实先取正紧 $p$ 段，去掉的真空分量可另加。在 $S$ 上作 $\chi(S/n)$ 截断，$\chi$ 光滑紧支且在零附近为一。它在 $S$ 图域中趋于恒等，在 $\sqrt H$ 图域也如此。对后者用[有界相位界](../modular/oscillator.md#根号的有限传播)，$e^{ia S/n}$ 的 $\sqrt H$ 范数至多增加 $|a|\|\xi\|/(2n)$，先截 $S$ 至有界再用下半连续性。结合 Hilbert 范数强收敛，每个固定 $a$ 有图收敛，按 Fourier 积分撤去截断。接着作 $F(\epsilon\sqrt H)$ 平滑，用上面的 $S$ 交换子界及谱演算即可。

在这些核心向量上还有
$$
           \sqrt{q_\xi(t)}
                    \le\sqrt{q_\xi(0)}+|t|\sqrt{H[\xi]} .
$$
确实前面的光滑性给一阶导数，由[抛物线速度 (2)](../modular/oscillator.md#差算子的交换子界)有 $|q_\xi'|\le2\sqrt{q_\xi(t)H[\xi]}$。先对 $Q$ 支撑有界的逼近应用，再按 $S$ 图域收敛即可。将此估计用于核心向量的差，按闭性取得整条轨道上的图收敛，证明 (5)。

## 一次压缩的非负凹差

取[抛物线的一次坐标](../coboundary/parabola.md#结论)中任意非零、在 $p,m>0$ 内光滑紧支的向量 $\xi$，将它视为磁空间向量。测量 $Q_1$ 用一次截锥，$Q_{\rm in}$ 用磁词生成的真实内截锥。由[同一阈值的谱序](../atlas/causal.md#三种半径)，
$$
    0\le (Q_1-Q_{\rm in})[e^{itH}\xi]
              \le Q_1[e^{itH}\xi]-q_\xi(t).
$$
特别 $\xi\in\mathcal V$。直接将 $\exp(it(m^2+k^2)/(4p))$ 代入一次微分式，得 $Q_1[e^{itH}\xi]$ 是二次多项式，二次项恰 $H[\xi]$。由 (5)，最右侧是全实轴上的非负凹函数，只能为常数。取 $t=d\to\infty$，除以 $d$，按[截面移到过去 (2)–(3)](../coboundary/mellin.md#将截面向过去送)得到
$$
               0\le J^-(\xi)
                   =\lim_{d\to\infty}\frac{2\pi}d
                         (Q_1-Q_{\rm in})[e^{idH}\xi]=0 .
$$
[整锥图差](../atlas/lower.md#整锥图差就是偏移的一阶矩)为零，故磁场全阶共形。所用平移只作用在一次磁空间，未预设共形的运动群或 $Q$ 在该空间上约化。
