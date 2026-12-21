# 起点快离会把未来时间压到已经削弱的点

三维临界自由 XY，取[磁链闭合](../branch/identity.md)的磁高斯与二荷合格子列，$3/2<\rho<2$。$G$ 是以 $g_R$ 定标的连续磁二点，球面半径用欧氏距离。取 $g\ge0$ 为支在 $4<|x|_2<8$ 的光滑概率密度。起点概率密度 $f$ 光滑且支在 $|x|_2<1/2$。从左端向右端读[普通桥](active.md#截止到任一前缀)，到首次离开 $Q_R$ 时停止，记为 $\sigma$，尚未读此次到达的时间。对任一球 $D$ 记
$$
   T_D=(R^3 b_R)^{-1}\sum_{x/R\in D}T_x ,
$$
用上标 $-,+$ 表示在 $\sigma$ 前、后的部分。先送自由盒至全格，再取 $R$ 极限。以下所有对上极限的估计都允许桥律在盒极限中不唯一。

## 小窗及结论

把起点窗和观测球缩到小比例 $\delta$，取
$$
 f^\delta(x)=\delta^{-3}f(x/\delta),\quad
 D=B_\delta(0),\quad h^\delta(x)=\delta^{-3}h(x/\delta)
$$
其中 $h\ge0$ 是支在 $2<|x|_2<3$ 的光滑概率密度。先固定小窗形状。下文取一列 $\delta\downarrow0$，使
$$
             G(s)\le C(\delta/s)^{\rho'}G(\delta)
                 \quad (0<s\le\delta),\qquad \rho<\rho'<2 .         \tag{1}
$$
总能如此取。因 $G(s)\lesssim s^{-\rho}$ 于小距离，$s^{\rho'}G(s)\to0$。在 $(0,1/n]$ 取最大点即得。由 $G$ 的 [Yukawa 质量谱](../branch/chain.md#规范)，$G(s)\gtrsim1/s$ 于小距离，且 $\delta\le s\le 10\delta$ 时 $G(s)\asymp G(\delta)$，后者用 (1) 在 $\delta/2$ 的值及轴向对数凸性。记
$$
        L=G(\delta),\qquad m=\delta^3 L,\qquad k=h^\delta/L .
$$
以下权上格点时统一取 $k_i=k(i/R)/(R^3\sqrt{g_R})$，其它窗同理。$A_x$ 用[活动端公式](active.md)在 $\sigma$ 时刻的剩余图读取。令
$$
        U_\sigma(t)=\{x:x/R\in D,\ A_x(k)<t\},\qquad 0<t\le1 .
$$
记 $\widehat T_U^+$ 为 $\sigma$ 后在这个**格点集**中的实际时间除以 $R^3 b_R$。这个集合只用已经披露的资料。

有常数 $c,C>0$，与小窗倍率无关，使
$$
 \begin{aligned}
   \limsup_R \Pi_{f^\delta,g}(T_D\le\epsilon m)
                         &\le C\epsilon,\\
   \limsup_R\int (T_D^+-\widehat T_{U_\sigma(t)}^+)\,d\Pi_{f^\delta,g}
                         &\le C m\,t^{-1} L^{-1/2},\\
   \limsup_R \int |U_\sigma(c)|/R^3\,d\Pi_{f^\delta,g}&=0 .
 \end{aligned}                                                       \tag{2}
$$
其中第一式用任意 $0<\epsilon<1$。因此
$$
 \boxed{\quad
  \limsup_R\Pi_{f^\delta,g}
       \{T_D^-\le\epsilon m,\ \widehat T_{U_\sigma(t)}^+\le\epsilon m\}
          \le C\epsilon+\frac{C}{\epsilon t\sqrt L}.
   \quad}                                                            \tag{3}
$$
特别地先取 $t=L^{-1/8}$、$\epsilon=L^{-1/8}$，再令 $\delta$ 沿 (1) 趋零，右侧趋零。小窗至远窗的总质量一直在两个正常数之间。若链在起点附近第一次出大盒以前只花了可忽略时间，返回后便须在近端响应已经损失几乎全部的点上停留。这里还需要体积小与后段时间小之间的比较。在 W 无纯接触的上纪录可用[后续的体积界](volume.md)。

## 小球时间的统一低尾

写 $C_D$ 为连续核 $G$ 限制在 $D$ 上的积分算子。由[时间矩公式 (7)](../branch/chain.md#实际时间的幂)及[磁链 (2)](../branch/identity.md)，有
$$
 \lim_R\int e^{-\lambda T_D}\,d\Pi_{f^\delta,g}
       =\left\langle f^\delta,(I+\alpha\lambda C_D)^{-1}
                                      (Gg)|_D\right\rangle_{L^2(D)} .
                                                                    \tag{4}
$$
球指标可由[时空占据 (1)](../branch/order.md#时空占据测度)使用。因 $f^\delta$ 支在 $D$，零阶也是右侧的配对。先用几何级数在原点邻域核对，再由正谱和左侧有限正测度的 Laplace 变换延拓。指数矩在原点附近存在，理由同[时间矩的谱表示](laplace.md#负谱不可能被磁端看见)。

有尺度一致的逆能量界
$$
 \left\|C_D^{-1/2} f^\delta\right\|_2^2\lesssim\delta^{-3}/m,\qquad
 \left\|C_D^{-1/2}(Gg)|_D\right\|_2^2\lesssim\delta^3/m .
$$
事实上由 (1) 与 $G(\delta)=\int e^{-\delta s}\,d\mu(s)/\delta$，对充分大的固定 $K$，质量 $s>K/\delta$ 的贡献至多 $2^{-1}G(\delta)$。只须提取 $e^{-K/2}$ 后用 $\delta/2$ 处的上界。故全空间 Fourier 核满足
$$
              \widehat G(p)\gtrsim m/(1+\delta^2|p|_2^2).
$$
对 $D$ 上的读数 $v$ 取全空间光滑紧支延拓 $V$。由全空间 Cauchy–Schwarz，$C_D^{-1/2}v$ 存在且其平方范数至多
$C m^{-1}(\|V\|_2^2+\delta^2\|\nabla V\|_2^2)$。对 $f^\delta$ 直接使用；对 $Gg$ 用在 $2D$ 外为零的固定形状截断，因与 $g$ 相隔，原函数及梯度一致有界。以上界成立。

由 $\|C_D(I+\alpha\lambda C_D)^{-1}\|\le1/(\alpha\lambda)$，(4) 至多 $C/(\lambda m)$。取 $\lambda=1/(\epsilon m)$ 即得 (2) 第一行。这里不要求先有带确定速度的桥极限。

## 切换成近终点

在 $\sigma$ 时用[活动端估计 (3)](active.md#截止到任一前缀)。取近端 $k$、远端 $g$，只在 $x/R\in D$ 且 $A_x(k)\ge t$ 时应用。要求的两个上界 $A_x(g),B_x(k,g)\lesssim1$ 可在每个固定 $\delta$、充分大的 $R$ 使用，常数不随 $\delta$ 变动。事实上 Ginibre 允许去掉全部削弱。前者只用磁二点，后者因三个位置相隔，归一化的极限是
$$
                    \alpha(Gk)(x/R)(Gg)(x/R)\lesssim1 .
$$
在每个固定的分离紧集上一致收敛由[分离解析图](../../embedding/association/harmonic-array.md)得到。这里及下文 $(Gk)(x)\asymp1$ 于 $D$，用 (1) 后的固定倍率比较。

对 $\ell_x$，由[换终点 (2)](active.md#截止到任一前缀)及[六面预测](../mirror/window.md#穿过窗口与绕开窗口)，有
$$
       \limsup_R R^{-3}\sum_{x/R\in D}\int\ell_x\,d\nu\lesssim\delta^3 .
$$
因为近端至近端必须先到大盒外，每一对格点端的未归一触面质量至多 $C g_R$。对 $k$ 这一项，同理有
$$
         \limsup_R\Pi_{f^\delta,k}(\sigma<\infty)\lesssim1/L .
$$
另一方面
$$
          \limsup_R\int T_D^2\,d\Pi_{f^\delta,k}\lesssim m^2.
$$
由[二标记式](../branch/order.md#时空占据测度)，只需计算
$$
            2\alpha^2\int_{D^2}(Gf^\delta)(x)G(x-y)(Gk)(y)\,dx\,dy .
$$
两端因子依次至多 $CL,C$，中间的行和至多 $C m$，来自 (1) 的可积性。故 Cauchy–Schwarz 给出
$$
       \limsup_R R^{-3}\sum_{x/R\in D}\int D_x(k)\,d\nu
                                      \lesssim m/\sqrt L .
$$
利用 $\delta^3=m/L$，两项代入活动端估计，得到 (2) 第二行。保留近端的 $1/L$ 正是为使 (3) 产生小量。

## 例外点数

未读路径时 $A_x(k)\ge2c$ 于 $x/R\in D$，可先选定 $c$，再对每个 $\delta$ 取充分大的 $R$。在 $f^\delta,g$ 混合的普通桥下，读到 $\sigma$ 的 $A_x(k)$ 总损失按 $R^{-3}$ 求和的期望趋零。这是[外加二点损失](../speed/prefix.md#同时覆盖全部前缀的损失)的第一行，或直接用[混合多链边缘](../branch/erasure.md#份额和剩余真空)。只须在一个固定大窗放两条链，第一条完成后第二条未归一质量的损失即四阶亏损，再由正性和支配把两对腿分别缩到所需窗。每个固定 $\delta$ 的支配常数有限。单调性把完成时的界带回任一前缀。故得 (2) 第三行。

(3) 由 (2) 及 Markov 不等式直接得到。对这个推论只用了无序时间极限，另有[首个指数标记](../branch/first.md)的空间位置公式。
