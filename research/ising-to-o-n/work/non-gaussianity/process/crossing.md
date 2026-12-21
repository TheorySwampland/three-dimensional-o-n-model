# 真实首次出界把时间核分成哪两段

**研究推导，待复核。** 用[真实筛选后的时间律](after.md)的三维临界自由 XY、W、无纯接触及普通上纪录。令 $D$ 为有界开集，边界零测，$f$ 为支在 $D$ 内的非负光滑紧支磁窗，$g$ 为支在 $\mathbb R^3\setminus\overline D$ 的同类磁窗，两者非零。在普通格点桥上取**原步列**首次离开 $RD$ 的到达步，记此前的定标实际时间为 $S$，全程时间为 $T$。仍以 $R^3 b_R$ 作时间单位，先取自由盒，再取格距极限。

另外允许终点在 $D$ 内，定义限制到从未离开 $RD$ 的路径的终点密度 $k_\lambda$，即对测试 $h$，
$$
         \langle k_\lambda,h\rangle
           =\lim_R\int_{\{\text{未出界}\}} e^{-\lambda T}\,d\Pi_{f,h}
                             \qquad(\lambda\ge0).
$$
在这一行及以下共同取聚点。可先把停止指示、时间和端点位置加入紧性选择，未出界时只用有界球内时间。$k_\lambda$ 由 $Gf$ 支配，支在 $\overline D$。$G$ 是连续磁卷积核。写
$$
        \mathcal L=(\alpha G)^{-1},\qquad Q_\mu=(\mathcal L+\mu)^{-1}.
$$

## 任意两种强度

在 $\lambda\ge0,\ \mu>0$ 有
$$
 \boxed{\qquad
    \mathbb M_{fg}\!\left[e^{-\lambda S-\mu(T-S)}\right]
         =\alpha^{-1}\langle f,Q_\mu g\rangle
                    +(\mu-\lambda)\langle k_\lambda,Q_\mu g\rangle .
       \qquad}                                                      \tag{1}
$$
右侧只需同一出界规则下**不出界**的终点核，以及原磁二点。$k_\lambda$ 的具体值没有预先指定，尤其未把它设为对极限时钟作首次出界所剩的核。

先在一个足够大的开球 $U$ 内计时，包含 $\overline D$ 和两窗，记 $C=G_U$。$T$ 暂指球内时间，$S$ 不变。对任意光滑紧支于 $U$ 的终点窗 $h$，取出界事件，停止时加权 $e^{-\lambda S}$。出界时 $S<T$ 几乎处处。确实离 $\partial D$ 有固定正距且两端分开的样本，末端反读由[起点无快离](../clock/start.md)留有正的后段时间。先在终点窗的紧支上这样做，再由端点绝对连续性及边界零测去掉例外。由[后段公式 (1)](after.md#给出真实停止记录以后的完整时间律)，有支配于 $Gf$ 的函数 $H_\lambda$，使
$$
  \mathbb M_{fh}\!\left[\mathbf1_{\{\text{出界}\}}
                 e^{-\lambda S-\mu(T-S)}\right]
                    =\langle H_\lambda,(I+\alpha\mu C)^{-1}h\rangle .
$$
这只需将该文的时间尾积分，或直接用其 (2)。允许停止时的有界非负权，按分层积分或加独立筛选即可。

取 $\mu=\lambda$，再加回未出界部分，由[原时钟总时间](../branch/time.md#半群与位置)的 Laplace 变换，
$$
                 H_\lambda=Cf-(I+\alpha\lambda C)k_\lambda .
                                                                    \tag{2}
$$
$\lambda=0$ 同样成立。此处两侧关于 $h$ 都为有界线性泛函，故可以在 $L^2(U)$ 中乘回算子。代回一般 $\mu$ 式，取 $h=g$，有 $\langle k_\lambda,g\rangle=0$。将
$C(I+\alpha\mu C)^{-1}$ 写成球上相应 $Q_\mu^U/\alpha$，便得到 (1) 的球内版本。

最后扩大 $U$。两端固定紧支时，整个桥离开 $RU$ 的概率可由[六面预测](../mirror/window.md#穿过窗口与绕开窗口)一致压小，故左边收敛。右边 $f,k_\lambda$ 都在有界区域，其中 $k_\lambda$ 与 $U$ 无关。由[全空间变换](../branch/short.md#全空间的变换)，球内 $Q_\mu^U$ 对非负紧支光滑窗的配对趋于全空间值；由算子范数不超过 $1/\mu$，也可用 $k_\lambda$ 作测试。即得 (1)。

## 出界以后立即结束的系数

令 $J(v,g)=-\langle v,\mathcal L g\rangle$，其中 $v$ 只须二次可积且支在 $\overline D$。对上述出界时间，
$$
 \boxed{\quad
    \lim_{t\downarrow0}\frac1t\,
       \mathbb M_{fg}\!\left[e^{-\lambda S}\mathbf1_{\{T-S\le t\}}\right]
                  =J(k_\lambda,g),\qquad
    \lim_{\lambda\to\infty}\alpha\lambda J(k_\lambda,g)=J(f,g).
       \quad}                                                       \tag{3}
$$
若磁谱非单质量，则右侧的 $J(f,g)>0$。这是对真实出界时钟的线性低尾，整条桥的低尾则是[二次](../branch/short.md#结论)。

事实上 $\mathcal L$ 为正 Fourier 乘子，至多二次增长，$g$ 在其定义域内。在 (1) 的右侧用
$$
                  Q_\mu g=\mu^{-1}g-\mu^{-2}\mathcal Lg+o(\mu^{-2})
                          \quad\text{于 }L^2
$$
及支撑分离，得左侧的 Laplace 变换为 $J(k_\lambda,g)/\mu+o(1/\mu)$。可直接取缩放测度证明第一式。令 $\nu$ 为所讨论的 $T-S$ 加权分布，则 $r^{-1}\nu(r\,dv)$ 对每个 $s>0$ 的 Laplace 变换趋于 $J(k_\lambda,g)/s$。乘以 $e^{-v}$ 后为总质量收敛的有限测度，在 $e^{-v}\in[0,1]$ 上各矩均收敛，故在 $[0,1]$ 时间区间恢复原测度即得。此法允许系数为零。

为证第二式，先有 $0\le k_\lambda\le C(I+\alpha\lambda C)^{-1}f$ 于固定大球内，由未出界事件包含在全体桥中。故 $\alpha\lambda k_\lambda$ 在 $L^2$ 中一致有界。对有界紧支 $h$，$\langle H_\lambda,h\rangle\to0$，因为从 $f$ 的内部紧支到实际出界须用正时间。用[起点无快离](../clock/start.md)于相隔的端点，重合附近按二点可积性去掉即可。由 (2) 及 $C$ 的单射性，每个 $\alpha\lambda k_\lambda$ 的弱聚点都只能是 $f$。配对 $-\mathcal L g$ 即证。

最后，对 $\mathcal L$ 的[逆核正谱](../spectrum/rank.md#逆核的正质量)表示允许常数质量项，分离支撑使该项及局部梯度项消失。若 $G$ 非单质量，逆核含非零正测度，因而 $J(v,g)>0$ 对每个非负非零的上述 $v$ 都成立。由第二式，充分大的 $\lambda$ 时 $k_\lambda$ 非零；由单调性对每个较小的 $\lambda$ 也非零。故 (3) 的第一式处处有正系数。即使 $g$ 距整个出界面有固定正距，[末端无快离](../clock/start.md)也只排除零点原子，不排除此线性项。
