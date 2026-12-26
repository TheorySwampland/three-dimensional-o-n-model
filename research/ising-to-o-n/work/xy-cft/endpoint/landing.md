# 截在任意内半径的首越预算与高斯轨道

**条件推导，研究稿待复核。** 三维最近邻零场自由 XY 固定 $\beta_\chi$。采用[首越带](band.md)的 $X_R,a_R,g_R$、端点 $w=-D_0 R e_1,w'=D_0 R e_1$ 和余图 $q$。只在前缀上比较一项行和，允许损失任意小的区间幂次。该比较尚未证明。

## 首越处的比较

取二进 $R>r$，$L=R/r$，$g_{2R}\ge\kappa a_R$，$\kappa>0$ 固定。对数区间中使用两类高度中的任一种。

* [多层短段](band.md#可用区间和高度)所选的各段只在段首作一波，允许全段不作波而取 $F(x)=x_1$。
* 任意不交的等长[高斯长段](../../non-gaussianity/growth/height.md#按尺度加入波)，长度 $k$ 为固定充分大整数，每段连续 $k$ 波，每波振幅 $\delta/k$，$\delta>0$ 充分小固定。允许段间有任意空档。

这里区间与波的选择指事先固定所用长度，实际波形按原文独立取样，$F$ 为末高度。令 $t$ 在 $[-R/4,R/4]$ 均匀，独立于全部波及普通桥。由 $w$ 向 $w'$ 走到首次 $F\ge t$ 的步。当时位置为 $y$，尚未使用该次停留。取 $E=\{y\in Q_{D_1 R/2}\}$，$D_0,D_1$ 如[整段首越](../../non-gaussianity/height/record.md#由首越得到底层质量)。考虑下面的下界，对每个 $\epsilon>0$ 有
$$
 \boxed{\quad
    \frac1{a_R}\mathbb E_{F,t}\!
     \int_E \frac{a_R U_r^q(y)}{X_r H^q_{yw'}}\,d\mu_{ww'}
                     \gtrsim_\epsilon L^{-\epsilon}.
     \quad}                                                        \tag{1}
$$
$\mu_{ww'}$ 是总质量为盒中二点的未归一普通桥，$H^q,U^q$ 见[真实余图行](bridge.md#两项待证的格点比较)。左侧可取充分大有限自由盒中的下极限。只要求 $r,L$ 都充分大时成立，常数与门槛允许依赖 $\kappa,D_0,D_1$ 及固定波参数，$k$ 亦可先固定。借[六面截断](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)，$E$ 的未归一质量与 $a_R$ 可比。因此 (1) 仅要求平均比较，未要求所有余图有逐点下界。

## 任意长区间的两端

取同一份[实际入步筛选](../../non-gaussianity/growth/height.md#一项筛选)，在选定段乘权，空档不乘。$P_{\rm in},P_{\rm out}$ 分别为端点集上的初始、最终总质量，均含波平均。令 $U\ge1$ 是末高度的统一 Lipschitz 上界。于是
$$
        P_{\rm in}\lesssim X_R,\qquad
        P_{\rm out}\gtrsim_\epsilon
                       L^{1-\epsilon} X_r/U .                        \tag{2}
$$
第一式直接用盒和。为证第二式，以[停止换端 (1)](bridge.md#两项待证的格点比较)把 (1) 的被积量改成首越后在 $Q_r(y)$ 任意一点 $b$ 结束的总质量除以 $X_r$。高度扰动不超过 $R/8$，单步至多 $U$，两种波都可要求 $U\le L^{1/2}$，故 $b$ 在终点集内。含 $b$ 的每个段末子胞 $D$ 边长 $d\ge r$，$\tau_D$ 为进入放大盒的首步，故 $\tau_D$ 不晚于这次首越。$\tau_D$ 以前的每个有关位置 $z$ 满足 $F(z)\le F(y)$。在当前段首胞用[局部高度差 (2)–(3)](../../non-gaussianity/growth/height.md#每个区间内的局部形状)，把 $F$ 换成本段末高度，再把 $y$ 换成 $c_D$，损失至多 $C d L_C$。因此新路径通过全部筛选，首越以后任意绕行均允许。给定一条新路径，$t$ 距 $F(b)$ 至多 $C U r$，而同一 $t$ 的首越截点唯一。这就得到 (2)。

首先，(1) 的短段部分已经推出某个 $\alpha>0$ 下的
$$
               X_s/X_R\lesssim(s/R)^{1+\alpha}
                                  \qquad (1\le s\le R).             \tag{3}
$$
否则用[两端选取 (2)](band.md#选择两端)和该页 $N$ 个短段。在 $X_R/X_r\ge L^{1/2}$ 时，$U\le L^\eta$，$2^{-c_0N}\lesssim L^{-64\eta}$，故
$$
         U P_{\rm out}/(L X_r)\lesssim L^{-62\eta}.
$$
另一情形无波，同一比值至多 $C L^{-1/2}$。均与 (2) 矛盾。此处只需 $g_{2R}\gtrsim a_R$ 的那一批实际右端。

## 高斯不变概率的增长率

以二进指标平移[盒单位磁场表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)，取所有趋于无穷的平移所成聚点集 $\Omega$。表中保留场律、全部矩以及
$$
      x_j=\log_2 X_{2^j},\qquad u_j=x_{j+1}-x_j
$$
中的增量 $u_j$。可再附加任意固定个有界实数坐标及其所有位移。$\Omega$ 是紧度量空间，平移 $T$ 可逆，格距放大二倍对应同一场的盒换元。令 $\nu$ 为支在 $\Omega$ 上的任一遍历不变概率，$\lambda=\int u_0\,d\nu$。若 $\nu$ 几乎处处的磁场是高斯，在 (1) 下必有
$$
                         \boxed{\lambda=2.}                          \tag{4}
$$

由 (3) 和滑动红外，$1+\alpha\le\lambda\le2$，所有半径都有 $g_{2R}\gtrsim a_R$。选 $0<\alpha'<\min(\alpha,1/4)$，全部原格根的普通历史量 $\max_{i\le j}((1+\alpha')(j-i)-(x_j-x_i))$ 一致有界。于是[仅用普通历史的高斯长段估计 (3)](../virial/record.md#长段只需一个历史量)在 $\nu$ 几乎每份表可用。具体地，所用格点列只需实现这份极限，过去的统一常数来自 (3)。两次向内返回按点态遍历取，二点在短距满足 $G(t)\lesssim t^{-2+\alpha'}$，高斯性给固定倍率的 Wick 收敛。所引长段估计的局部补偿及追溯恢复只用这些条件，未使用整段外端为前缀纪录。由[从极限表回到有限段](../../non-gaussianity/selection/shift.md#从极限表回到有限段)，给定 $\tau>0$ 和任意小 $\vartheta>0$，可用固定小振幅、任意充分大固定长度 $k$，并取漏掉 $\nu$ 质量至多 $\vartheta$ 的开集 $O$，使
$$
      -\log_2\mathcal R\ge (x_j-x_{j-k})/2-\tau k                    \tag{5}
$$
在根 $j$ 落入 $O$ 的段上成立。原格根指标和此前入盒段数均须超过固定门槛。这里可先取各典型表的开邻域，再取有限个作并并用共同门槛。$\mathcal R$ 是本段保留率。

在 $\nu$ 取一份典型表，令 $S_k=\sum_{i=-k}^{-1}u_i$。对 $u_0$ 和 $S_k\mathbf1_O$ 同用点态遍历。将该表上的长度 $n\to\infty$ 区间由原格点长度 $n$、起点 $l_n\to\infty$ 的区间逼近，逐个 $n$ 选取，得到
$$
 \begin{aligned}
     (x_{l_n+n}-x_{l_n})/n&\longrightarrow\lambda,\\
     \liminf_n \frac1{nk}
           \sum_{\substack{l_n+k\le j\le l_n+n\\T^j\omega_{\rm lat}\in O}}
                         (x_j-x_{j-k})
        &\ge k^{-1}\int_O S_k\,d\nu
           \ge\lambda-(2+C/k)\vartheta .
 \end{aligned}                                                      \tag{6}
$$
这里 $O$ 取表空间中的开集，$\omega_{\rm lat}$ 为原始格点表。只需把有限多个已经属于 $O$ 的位置保住，新增位置的增量非负。

取 (6) 中总增量最大的模 $k$ 余数类，只做其中入选的段。它们不重叠。以 $R=2^{l_n+n}$、$r=2^{l_n}$ 用 (2)，$U\le\exp(C\delta n/k)$。把 (5) 相加，首尾固定门槛只损失 $O_k(1)$，两边除以 $n$ 得
$$
       \tfrac12\big(\lambda-(2+C/k)\vartheta\big)-\tau
                \le\lambda-1+\epsilon+C'\delta/k .
$$
送 $k\to\infty$，再令 $\tau,\vartheta,\epsilon$ 趋零，得到 (4)。这里只确定不变概率上的平均增长。单独一份高斯聚点尚未由此排除。
