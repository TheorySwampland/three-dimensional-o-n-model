# 在后验响应上再接任意格点磁腿

**研究推导，待复核。** 采用[有号空间窗](window.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。仍记 $\mathcal D$ 为总精度至多 $TI$ 的实验，$T$ 固定。取确定实窗 $|f_i|\le C v_i$ 和实单位色 $e$，$F=f\otimes e,\ M_f=F^{\mathsf T}Y$，令
$$
      r=K F,\qquad H_f=M_f+r^{\mathsf T}(\Lambda Y-b),
                \qquad Q_f=F^{\mathsf T}K F+r^{\mathsf T}\Lambda r .
$$
以全格点、全颜色的有序指标上普通计数定义张量二范数。

## 混合项

对每个固定 $1\le p<\infty$，整数 $k,j\ge1$，有 $a>0$ 一致满足
$$
 \boxed{\begin{aligned}
    \left\|\operatorname{Cov}(H_f,Y\mid\mathcal D)-r\right\|_{L^p(\ell^2)}
                      &\le C\eta^{1+a},\\
    \left\|\operatorname{cum}\big(H_f^{[k]},Y^{[j]}\mid\mathcal D\big)
                     \right\|_{L^p(\mathrm{HS})}
                      &\le C\eta^{k+a}
                               \qquad (k+j\ge3).
 \end{aligned}}                                                     \tag{1}
$$
方括号表示重复枚数，$Y^{[j]}$ 留着 $j$ 个自由的位置和颜色。前 $k$ 枚可用不同的确定窗，只须同色。故后 $j$ 枚所接的单位张量允许由报告自适应选择。当报告只有部分格点或部分颜色时，仍可在**整盒**选择。

若 $W=\sqrt T Y+\xi$ 为完整报告，写 $g=(I+TK)f$，则 $H_f$ 在条件于 $W$ 后和 $M_g$ 只差常数。因此 (1) 中可直接用任意 $|g_i|\le C v_i$ 的 $M_g$，第一行的 $r$ 换成 $K(I+TK)^{-1} g$ 所在的色列，按[有号窗 (2)](window.md#结论)选择 $f$。

## 再给一份独立噪声

用形式变量 $s$ 定义
$$
 \begin{aligned}
    C_f(s)&=\mathbb E e^{s M_f-s^2 F^{\mathsf T}K F/2},\\
    A_j(s)&=\mathbb E\left[
       e^{s H_f-s^2 Q_f/2}(Y-sr)^{\otimes j}\mid\mathcal D\right].
 \end{aligned}
$$
对固定 $k,p$，存在 $a>0$、$h>0$ 使
$$
    \boxed{\qquad
       \left\|\left(\sum_{j\ge0}\frac{h^j}{j!}
          \left\|\left.\partial_s^k\right|_0
                 \big(A_j(s)-C_f(s)A_j(0)\big)\right\|_{\rm HS}^2
                \right)^{1/2}\right\|_p
                                \le C\eta^{k+a}.
       \qquad}                                                      \tag{2}
$$
$k\ge1$。证明把[双份报告](../fock/joint.md#双份报告)和[观测平移公式](observe.md#为什么要平移观测信号)合用。

在 $\mathcal D$ 后给出 $W'=Y+\xi'$，用独立标准高斯。令 $\mathcal D'=(\mathcal D,W')$，$H'_f,Q'_f$ 按新实验取值。由[有号窗 (1)](window.md#结论)及实场累积量上界，
$$
           Z_k=\left.\partial_s^k\right|_0
                  \left(\mathbb E[e^{sH'_f-s^2Q'_f/2}
                              \mid\mathcal D']-C_f(s)\right),
                       \qquad \|Z_k\|_{2p}\le C\eta^{k+a}.
$$
确实 $\log C_f$ 的低于四阶的正次项为零，其余固定阶 $l$ 的系数为 $O_l(\eta^l)$，由[有号实读数 (1)](../continuation/response/ising.md#单层与实场)。对指数级数的有限阶展开用 Hölder 即得，可按 $k,p$ 将 $a$ 缩小一次。

用 $\mathcal H_j$ 表标准高斯的 Hermite 张量。有逐项恒等式
$$
     \mathbb E[Z_k\,\mathcal H_j(W')\mid\mathcal D]
         =\left.\partial_s^k\right|_0
                   \big(A_j(s)-C_f(s)A_j(0)\big).
                                                                    \tag{3}
$$
因为 $H'_f-H_f=-r^{\mathsf T}\xi'$，$Q'_f-Q_f=\|r\|^2$，故对 $\xi'$ 的指数改权将 $W'$ 的条件均值由 $Y$ 改成 $Y-sr$。高斯 Hermite 的条件矩恰为这个均值的张量幂。这里可以先把 $\mathcal D'$ 的条件期望撤去，再对 $\xi'$ 积分。

给定 $\mathcal D$ 取任意可选单位 $j$ 阶张量 $B$。在纯噪声下 $W'$ 独立于 $\mathcal D$，故对任意固定 $q\ge2$，高斯超收缩给
$$
    \|\langle B,\mathcal H_j(W')\rangle\|_{L^q(\mathrm{noise})}
                                     \le(q-1)^{j/2}\sqrt{j!}.
$$
由[报告似然正矩](../fock/renyi.md#尺度和结论)在总精度 $T+1$ 作 Hölder，在真实律的 $2p$ 阶范数至多 $C_p^{j+1}\sqrt{j!}$。选 $B$ 为 (3) 右端的方向，配合 $Z_k$ 的界，得到 (3) 的张量二范数在 $p$ 阶均值中至多
$C_{k,p}^{j+1}\eta^{k+a}\sqrt{j!}$。故取 $h$ 小足够得 (2)。同一论证将 $Z_k$ 换成一，给出 $\|A_j(0)\|_{L^p(\mathrm{HS})}\le C_p^{j+1}\sqrt{j!}$。

## 取对数及加入实场

引入任意实向量 $z$，
$$
       A(s,z)=
       \mathbb E\left[e^{s H_f-s^2 Q_f/2+
                            z^{\mathsf T}(Y-sr)}\mid\mathcal D\right].
$$
$A_j(s)$ 是其 $j$ 阶 $z$ 原点导数。先只取有限次 $s,z$ 的形式系数。$A(0,0)=1$，而
$$
      \log A(s,z)-\log C_f(s)-\log A(0,z)
         =\log\left(1+\frac{A(s,z)-C_f(s)A(0,z)}{C_f(s)A(0,z)}\right).
$$
由 (2) 与 $A_j(0)$ 的界，右边每个 $s$ 次数为 $k\ge1$、$z$ 次数为固定 $j$ 的系数，张量二范数在 $p$ 阶均值中都是 $O_{k,j,p}(\eta^{k+a})$。这是因为分子每个正 $s$ 次数都有额外幂次，$1/C_f$ 的 $l$ 阶系数为 $O_l(\eta^l)$。取有限多项乘积时对称张量积的范数不超过各自范数乘积。读出左边混合导数，双一次项还须加回 $r$，即为 (1)。对 $f$ 作极化可分开前 $k$ 枚等色腿。

还有一个统一版本。对任意固定 $L<\infty$，在后验上另乘 $e^{z^{\mathsf T}Y}$ 并归一，$\|z\|\le L$，$z$ 可看完 $\mathcal D$ 才选择。则 (1) 在这些新后验上仍成立，$L^p$ 范数按原来的报告律，球内上确界可放在该范数内。并且
$$
 \boxed{\quad
    \left.\partial_s^k\right|_0
       \log\mathbb E_{z}\!\left[
              e^{s(H_f-r^{\mathsf T}z)-s^2Q_f/2}\mid\mathcal D\right]
       = \left.\partial_s^k\right|_0\log C_f(s)
                         +O_{L^p}(\eta^{k+a}) .
      \quad}                                                       \tag{4}
$$
这里 $H_f,Q_f$ 保持原方案定义。确实由 (2) 及 Cauchy 可把分子和 $A(0,z)$ 在上述球上求和，也可先对 $z$ 再求任意固定次导数。每个余项比 $j!$ 只多 $C^j\sqrt{j!}$ 和关于 $j$ 的固定次多项式因子。又
$$
            A(0,z)^{-1}\le e^{L\|\mathbb E[Y\mid\mathcal D]\|}.
$$
右侧有所有固定阶矩。取 $B$ 为条件均值的单位方向，零时任取方向，则 $B^{\mathsf T}W'$ 在纯噪声下是标准高斯，真实律按正矩换测度仍有任意固定线性指数矩，且给定 $\mathcal D$ 的均值就是 $\|\mathbb E[Y\mid\mathcal D]\|$。故仍能在上面的对数公式中取原点 $s$ 导数、球内各 $z$ 处的固定阶导数，证明所述版本。
