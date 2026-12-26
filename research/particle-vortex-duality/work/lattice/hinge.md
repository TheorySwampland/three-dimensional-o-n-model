# 观察尺度上的谱与实际相界

**条件推导，待复核。** 用[齐次匹配的二点结论](uniform.md#输入与结论)，固定标量电荷参数 $e>0$，每份 GG 先去格距再观测长度 $L$，$t_L$ 为这一份实际质量平方增量。XY 的格距是 $1/R$，$R m_{\rm ax}\to\mu\in[0,\infty)$。使用[真升温的磁投影取等](../radial/purity.md#热磁场在原格质量尺度上可见)所需条件。临界时取 $\mu=0$。这里分清两个谱底，先在物理 GG 的 $t_L$ 固定时取任意远距，或先把测量单位放到 $L$ 再取远距。

## 两份正谱

记 $S_{t_L}(r)$ 为物理单位腿轴二点，$J=*F/(2\pi)$，$c_e=e/(2\pi)$。定义
$$
 \begin{aligned}
       B_L(r)&=s_L^{-2} S_{t_L}(Lr)
                         =\int e^{-rE}d\alpha_L(E),\\
       d\beta_L&=L c_e^2 (M\mapsto LM)_* d\rho_{t_L},\\
       C_L(r)&= L^4\langle J_0(0)J_0(Lr e_0)\rangle_{t_L}
              =\frac1{2\pi r^3}\int(1+rM)e^{-rM}d\beta_L(M).
 \end{aligned}
$$
$\alpha_L$ 取[点谱](../gauge/escape.md#两个不同的右极限)，$\rho_t$ 为[动能归一磁通的质量谱](../gauge/spectrum.md#从法向读数取零横动量)。$C_L$ 的法向符号为正。

令 $\alpha,\beta$ 为 XY 的同一轴二点能量谱与磁通对应的质量谱。匹配给
$$
 \begin{gathered}
      e^{-aE}d\alpha_L\Rightarrow e^{-aE}d\alpha\quad(a>0),
           \qquad
      (1+M^2)^{-1}d\beta_L\Rightarrow (1+M^2)^{-1}d\beta ,\\
      \inf\operatorname{supp}\alpha=\mu,\qquad
      \inf\operatorname{supp}\beta=2\mu .                            \tag{1}
 \end{gathered}
$$
第一项在每个固定 $a$ 由轴值收敛、$a/2$ 控制尾及 Laplace 唯一性；第二项按[真空谱紧性](dominance.md#真空谱)，完整方差的极限确定 Stieltjes 乘子。位于无穷的权会给 $|p|^2\Pi(p)$ 项，已由全频一次上界排除。两谱底依次用[热态可见质量](../radial/purity.md#热磁场在原格质量尺度上可见)及[单流实际阈值](../thermal/edge.md)。

特别在临界，$d\alpha=E^{2\Delta-1}dE/\Gamma(2\Delta)$，$d\beta=\pi C_J\,dM$，$C_J=(16\pi^2 B_J)^{-1}$。于是对任意 $u>0$，
$$
        L c_e^2\rho_{t_L}([0,u/L])\to\pi C_J u .
$$

任一情形都有
$$
     L c_e^2 w(t_L)\to0,\qquad
     \liminf_L \frac{\chi(t_L)}L
           \ \ge\ \int M^{-2}\,d\beta(M)
      \begin{cases}
         =\infty,&\mu=0,\\
         \asymp \mu^{-1},&\mu>0 .
      \end{cases}                                                   \tag{2}
$$
这里 $w(t)=\rho_t(\{0\})$，$\chi(t)=c_e^2\int M^{-2}d\rho_t$。分别用零处无原子、截断单调极限及[自旋侧全频率界 (1)](../thermal/symbol.md#结论)。当 $\mu>0$，$\chi(t_L)/L$ 收敛到该积分当且仅当
$\lim_{\eta\downarrow0}\limsup_L\int_{[0,\eta)}M^{-2}d\beta_L=0$。因此 $t_L$ 的聚点均在[两个有限的质量边界](../current/coulomb.md#两个有限的质量边界)之间。

## 允许有限多低质量的条件

用 $m_b(t)$ 表非零磁荷 $b$ 在连续点词空间中的实际谱底，$m_J(t)$ 表单磁通的实际谱底。令
$$
     d_J(t)=\sup_{\substack{D\subset(0,\infty)\\ |D|<\infty}}
                   \inf(\operatorname{supp}\rho_t\setminus D).
$$
由 (1) 和[删有限集的因果上界](../mass/flux.md#结论)，

$$
        Lm_J(t_L)\le Ld_J(t_L)\le 2L\inf_{b\ne0}m_b(t_L)
                 \le 2L m_1(t_L),\qquad
                    \limsup_L Lm_1(t_L)\le\mu.                      \tag{3}
$$
末式因 $L m_1$ 是 $\alpha_L$ 的支撑下沿，$\alpha$ 在 $\mu$ 的任意右邻域含端点都有正质量。特别 $\mu=0$ 时 (3) 全部趋零，且由[谱加法](../mass/addition.md#结论)有 $\sup_{b\ne0}L m_b(t_L)/|b|\to0$。

当 $\mu>0$，若对每个 $0<\eta<2\mu$，所有充分大 $L$ 满足
$$
      \operatorname{supp}\rho_{t_L}
                    \cap[0,(2\mu-\eta)/L]\ \text{是有限个正数},    \tag{4}
$$
则
$$
      Lm_1(t_L)\to\mu,\qquad
      L\inf_{b\ne0}m_b(t_L)\to\mu,\qquad Ld_J(t_L)\to2\mu.
$$
(4) 允许空集，个数不必一致。此时若还要 $Lm_J(t_L)\to2\mu$，须令每个这样的交集最终为空。后一加强也自动给 (2) 中正质量的取等。只知道 $w(t_L)\to0$ 或每一枚低质量的谱权趋零都不够。

如果反过来在[连续恒源压强](../current/width.md#结论)上给出
$$
        G(t_L,(\mu-\eta)e_0/L)=0
                           \quad(0<\eta<\mu,\ L\text{ 充分大}),       \tag{5}
$$
则 $\sup_{b\ne0}|L m_b(t_L)/|b|-\mu|\to0$。确实下界由 $Lh_*(t_L)$，上界由 $Lm_1(t_L)$。反之这个一致结论也给 (5)，但仅有各固定磁荷的逐个取等还不能推出 (5)。

## 一个完全由轴二点检验的余量

分别令 $A_L=B_L$ 或 $C_L$，目标 $\gamma=\mu$ 或 $2\mu$，实际 $g_L=L m_1(t_L)$ 或 $L m_J(t_L)$。这两种量都是正能量测度的 Laplace 变换，后一种可将 $(1+rM)e^{-rM}/(2\pi r^3)$ 写成
$\int_M^\infty e^{-rE}(E^2-M^2)dE/(4\pi)$。令
$$
  H_L(r)=\frac1r\log\frac{A_L(r)}{A_L(2r)},\qquad
  Q_L(r)=\log\frac{A_L(r)^2 A_L(4r)}{A_L(2r)^3}.
$$
由对数凸性 $H_L(r)\downarrow g_L$，$Q_L(r)\ge0$。故
$$
 \boxed{\quad
      g_L\to\gamma\quad\Longleftrightarrow\quad
       \lim_{N\to\infty}\limsup_L
             \sum_{j\ge N}2^{-j-1}Q_L(2^j)=0 .
       \quad}                                                       \tag{6}
$$
确实和式恰为 $H_L(2^N)-g_L$，而固定 $N$ 后先送 $L$，$H_L(2^N)$ 趋于目标理论在 $2^N$ 的同一读数，再送 $N$ 得 $\gamma$。例如只需在所有足够大的二倍档有 $Q_L(r)\le C r^{1-\delta}$，任意固定 $\delta>0$ 即可。核中的每腿常数在这个检验自动抵消。

## 端点位置

采用[一枚有质量二点标尺](thermometer.md#可以把临界基线移到下端)得到的 $t_\circ$，要求临界及一份正质量的二、四点匹配和流二点结论。于是
$$
        t_\circ\in [t_{\rm fin},t_{\rm C}]
                          \cap[t_{1,0},t_{1,\rm ord}].
$$
这里后两端是[单位磁荷零隙和有序阈值](../gauge/escape.md#两个不同的右极限)。因为 $t_\circ-$ 的实际 $m_1$ 为零，平台也为零。每个固定 $t<t_\circ$ 都有 $S_t(L)/s_L^2\to0$ 且在临界定标下磁通方差趋零。光凭这些消失不判定 $m_1(t)>0$。但在正质量的 $\mathfrak t_L(1)$ 上若有 (4) 或 $A_L=B_L$ 的 (6)，则 $t_{1,0}=t_\circ$。确实 $m_1(\mathfrak t_L(1))>0$ 最终成立，而这些实质量趋于 $t_\circ$。因此 $t<t_\circ$ 上 $m_1$ 严格正。若有 (5)，同样得 $h_*$ 的零阈值等于 $t_\circ$。

如在 $t_L=\mathfrak t_L(1)$ 的一条全部长度列上有 $L m_1(t_L)\to\mu$，在每个 $x>0$ 的 (4) 型标尺 $\mathfrak t_L(x)$ 上也自动有 $L m_1\to x\mu$。用[标尺的夹逼](thermometer.md#次序的刚性)和 $m_1$ 的质量序，在 $L/(x\pm\eta)$ 读前提即可，不必重新检查长距的和式。若再有[标尺正则变化 (8)](thermometer.md#何时可用线性剂量)，则
$$
         m_1(t_\circ-hu_L)\sim\frac{\mu}{L}h^{1/y}
                   \qquad(h>0).
$$
两侧任取，$h$ 在正紧段一致。这里未证明存在满足这些条件的 GG 参数。
