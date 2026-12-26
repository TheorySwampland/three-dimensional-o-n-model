# 用真实协方差计量同步的特殊共形变分

**条件定理，研究推导待复核。** 三维临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界，取一份伸缩协变的磁场子列，二点为 $\delta_{ij}|x-y|^{-2\Delta}$、无接触、$1/2<\Delta<3/2$。写
$$
          s=3/2-\Delta,\qquad
     \|f\|_{\mathcal H}^2=E|\Phi(f)|^2
                     =c_\Delta\int |k|^{-2s}|\widehat f(k)|^2\,dk .
$$
$\mathcal H$ 是实二分量窗的齐次负 Sobolev 完备化。下文先用光滑紧支窗。对速度 $v$ 的一次变分定义为在各腿上分别代入并求和，
$$
           \mathcal L_v f=-\operatorname{div}(v f)
                              +(\Delta/3)(\operatorname{div}v) f .
$$
对特征函数和矩用同一记号 $\mathcal D_v$ 表最终变分。

令 $S_n(f_1,\dots,f_n)=E\prod_j\Phi(f_j)$，$U_n$ 为相应的联合累积量。取特殊共形速度
$K_e(x)=2(e\cdot x)x-|x|^2 e$，$|e|=1$。若所有窗口支在同一半径 $r$ 的球内，则
$$
   \boxed{\begin{aligned}
       |\mathcal D_{K_e} S_n(f_1,\ldots,f_n)|
                  &\le r C^n\sqrt{n!}\prod_j\|f_j\|_{\mathcal H},\\
       |\mathcal D_{K_e} U_n(f_1,\ldots,f_n)|
                  &\le r C^n n! \prod_j\|f_j\|_{\mathcal H}.
     \end{aligned}}                                                 \tag{1}
$$
常数不依赖球的位置、各窗的振荡、彼此重叠或尺度数。即使 $n$ 根腿各自只有真实二点范数，变分仍作连续多线性型解释，不单独解释一个负阶分布的导数腿。此估计用于[弱收敛下的紧性](compact.md)。

## 实变形的二点范数

由[全有号源的亚高斯界](../smoothing/wave.md)，
$$
          E e^{\Phi(f)}\le e^{C\|f\|_{\mathcal H}^2} .              \tag{2}
$$
若沿双 Lipschitz 映射 $\Psi$ 把窗作为密度推前，所得 $\Psi_* f$ 的 $\mathcal H$ 范数至多为原范数的常数倍，只依赖双 Lipschitz 常数。事实上对偶的 $\dot H^s$ 范数平方正比于
$$
        \iint \frac{|g(x)-g(y)|^2}{|x-y|^{3+2s}}\,dx\,dy ,
$$
由平移差作 Parseval 后缩放即可。$0<s<1$ 保证积分常数正且有限，复合 $g\circ\Psi$ 再换元便得。

还要用一个局部乘子估计。固定光滑紧支 $m$，乘 $m((x-x_0)/r)$ 在 $\mathcal H$ 上有统一界。由缩放和对偶只须验证 $r=1,x_0=0$ 的正阶情形。展开上面平方差，新增项至多
$$
                  C_m\int |g(x)|^2(1+|x|)^{-3-2s}\,dx.
$$
在半径 $R$ 球上 $\int |g|^2\le C R^{2s}\|g\|_{\dot H^s}^2$，切在频率 $1/R$ 即可，高频用 Parseval，低频用带 $|k|^{2s}$ 权的 Cauchy 和球体积。对二进球求和完成证明。

## 一根轴上的联合解析性

取单位向量 $n$，速度 $v(x)=u(n\cdot x)$，$u$ 为光滑向量函数，$\|u'\|_\infty\le1$。置 $\Psi_t(x)=x+t v(x)$，可由平移去除 $u(0)$。对 $t$ 在固定小实区间内，实映射双 Lipschitz 常数一致有界。若 $\|f\|_{\mathcal H}\le1$，置
$$
                F(t,w)=E e^{i w\Phi((\Psi_t)_* f)} .
$$
对实 $w$，由[共同随机路径的有界解析延拓 (1)](clock.md#沿一根时间轴共同变形全部磁窗的有界解析延拓)，$t$ 在固定复盘 $|t|<4c$ 上有全纯延拓且模至多一。对实 $|t|\le c$，由 (2) 在 $w$ 上整，模至多 $e^{C|\operatorname{Im}w|^2}$。

这两个方向合起来给出联合全纯延拓及
$$
            |F(t,w)|\le C' e^{C'|\operatorname{Im}w|^2}
                              \qquad(|t|\le c',\ w\in\mathbb C) .    \tag{3}
$$
具体令 $a_j(w)$ 为 $F(c\cos\theta,w)$ 的第 $j$ 项 Fourier 系数。实 $w$ 时把 $\theta$ 移动固定虚量得 $|a_j(w)|\le e^{-c_0|j|}$。对复 $w$，各系数为整函数，模至多 $e^{C|\operatorname{Im}w|^2}$。在虚部 $0$ 和 $2\operatorname{Im}w$ 之间用三线不等式，得到
$|a_j(w)|\le e^{-c_0 |j|/2+2C|\operatorname{Im}w|^2}$。
故 Fourier 级数在固定复条带局部一致收敛，在 $\theta=\pi/2$ 附近以 $t$ 作变量得到 (3)。

对 $w$ 用半径 $\sqrt n$ 的 Cauchy 公式，可见
$S_n((\Psi_t)_* f,\dots,(\Psi_t)_* f)$
延至固定复盘，界为 $C^n\sqrt{n!}$。对实窗极化，先令各窗单位化，再用 $2^n$ 项符号平均，代价至多 $n^n/n!\le e^n$。所以所有 $n$ 个不同窗也有同一形式的界，右侧再乘各自 $\mathcal H$ 范数。联合累积量的全纯延拓有界于 $C^n n!$ 乘同一范数积。确实 (3) 在 $w=0$ 为一，故其对数在较小的固定双圆盘内有界，再取 Cauchy 及极化即可。特别地，所有单轴推前的时间导数都有相同界，固定第 $k$ 阶再乘 $k!(c'')^{-k}$。

## 减去相似速度

以 $x_0$ 为球心。$K_e(x)-K_e(x-x_0)$ 是相似速度，因此由平移、旋转及伸缩协变，它在 (1) 中的贡献为零。把余下的二次式按实平方极化，写成固定有限个
$$
              a\,(n\cdot(x-x_0))^2,\qquad |n|=1,\qquad |a|\le C
$$
的和。在每一项中把平方截在 $|n\cdot(x-x_0)|\le 2r$，保持球邻域的原值，得到单轴速度且 $\|u'\|_\infty\le C r$。于是 (3) 后的一阶估计给出 (1) 中全部密度推前项。场权项是各腿乘上有界于 $C r$ 的线性函数，可在球外光滑截断；由局部乘子估计，$\mathcal H$ 代价至多 $C r$。再用 (2) 和极化即可。以上也说明即使 $f$ 与某些别的窗精确抵消，都无需在绝对值核的范数中支付费用。

特别地，令 $\mathcal H(D)$ 为支在开球 $D$ 的光滑窗在 $\mathcal H$ 内的闭包。(1) 在此空间延拓。二次特殊共形变分为零，因为幂二点已共形协变。高阶变分是否为零仍有待证明。
