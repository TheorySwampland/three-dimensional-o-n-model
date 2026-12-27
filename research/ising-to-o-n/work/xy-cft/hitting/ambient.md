# 共同正场中的小盒差和不动场的钉扎系数

**研究推导，待复核。** 取[原格小盒差](contrast.md)的三维最近邻自由 XY、$A_s=(E_0X_0X_{s e_1})^{1/2}$、$k$、$R$、$D=\lfloor\delta R\rfloor$、$l$、$c_{l,D}$ 和 $p_i=\operatorname{round}(R y_i)$。这里 $k$ 固定，$|y_i|_\infty\le 2$。盒和壁都用最大模，$l/D$ 充分小，$l$ 充分大。取 $L\ge 100R$，增加第一色非负背景 $B$，支在 $Q_L$ 以外。所有 $2^k$ 次试验都使用同一份 $B$。

## 按相对尺度估计共同背景

写 $m_B(J)$ 为只在 $B$ 上增加编号 $i\in J$ 的小盒正场时原点的第一色均值。小盒强度统一为 $l^{-2}$。有
$$
 \boxed{\begin{aligned}
 &\sum_{J\subseteq[k]}(-1)^{k-|J|}m_B(J)\\
 &\quad=A_R\left(c_{l,D}\frac{A_R}{A_l}\right)^k
       \left(
       \operatorname{cum}_0\left(\frac{X_0}{A_R},
                    \frac{X_{p_1}}{A_R},\ldots,\frac{X_{p_k}}{A_R}\right)
             +O_{k,\delta}\big((l/R)^\sigma+(R/L)^\sigma\big)
       \right).
 \end{aligned}}                                                     \tag{1}
$$
$\sigma>0$ 可依赖固定 $k$。这里远处背景的误差同样带着小盒系数的 $k$ 次方。这一点在各试验的远场不同时[只能另作估计](contrast.md#加上远处任意正场)。

先设 $B$ 有限。以 $W_B$ 表 $\exp X(B)$ 除以自己的零场期望。令 $G_B=E_0[W_B\mid Q_{4R}]$，条件给全部真角。由[全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)和[混合压强 (2)](../risk/background.md)，
$$
      0\le G_B\le
           \exp\left(2\log(2)\,T(Q_{4R},\partial Q_L)\right)
                     \le 1+C(R/L)^{1/2}.
$$
第一步先把 $Q_{4R}$ 的条件角取全正，再把正场换成同向硬钉。按[曲率单调性](../../lee/phase/rayleigh.md)可把外端扩大到整张 $Q_L$ 外部连同边界，硬接后只剩内侧边界有用。末步由[小接线的严格幂 (1)](../smoothing/pin.md)及[标准柱界](../cofinal/bound.md)。因 $E_0 G_B=1$，
$$
                          \|G_B-1\|_2\le C(R/L)^{1/4}.             \tag{2}
$$

用[多盒与归一分母](contrast.md#多盒与归一分母)的 $D_i=V_i-1$、$Z_0=X_0/A_R$ 和 $q=c_{l,D}A_R/A_l$。给定各中心的半宽 $D$ 真壁，将 $D_i$ 换成给自己壁的预测。由[各盒的首荷估计 (2)](contrast.md#每盒只留一个系数)，该预测的每个固定阶范数都是 $O_{k,\delta}(q)$，$Z_0$ 对应的预测一致有界。各壁全在 $Q_{4R}$ 内，背景在壁外。因此在
$$
             E_B\prod_{i\in J}D_i,\qquad
             E_B\left[Z_0\prod_{i\in J}D_i\right]
$$
中先投各自的壁，再把 $G_B$ 换成一，按 (2) 及 Hölder，两项误差均至多 $C_{k,\delta}q^{|J|}(R/L)^{1/4}$。此处 $G_B$ 只乘在投影后的积上。未将它与各内盒读数直接相乘再要求内盒条件独立。

于是[零背景的两份矩替换 (3)](contrast.md#多盒与归一分母)仍成立，左端改为 $E_B$，右端仍取零场矩，误差括号内另加 $(R/L)^{1/4}$。用同一文的有理函数，分子分母期望均换成 $E_B$，由 Markov 性在 $t=\mathbf1_J$ 时仍恰为 $m_B(J)/A_R$。分母各次系数的上界未变，恰好一次读每盒的系数用上述替换，即得 (1)。无穷支撑的 $B$ 由有限源递增及 Ginibre 传递。

另记两项后面要用的上界。对任意非负第一色源 $F$ 及距盒中心为 $d$ 的点 $x$，
$$
 \begin{aligned}
     0\le m_{B+F}(x)-m_B(x)&\le m_F(x),\\
     m_F(x)&\le C A_d^2/A_l
                \qquad(\operatorname{supp}F\subset Q_l,\ d\ge 4l).
 \end{aligned}                                                       \tag{3}
$$
第一式是[正场次可加](../../lee/response.md#正场与分离源)，$B$ 在此可任意非负。第二式先把 $F$ 放大成整盒共同的强场，在 $d/l$ 充分大时用[强度可增大的小盒差 (1)](contrast.md#结论)的一盒情形。事实上那里的上界只用 $V$ 有界及[完整外部预测 (3)](../aperture/kernel.md#完整外部预测)，故包括所有 $l\ge1$。$d/l$ 有界时直接由 $x$ 邻域的全正真壁上界。

## 同一个不动场的固有系数

取任一[伸缩不动磁聚点](../comparison/fixed.md#从直臂到共形不动场) $P$，磁维数为 $h$，第一色单位距离二点一。用[固定盒的钉扎极限 (2)](pin.md#结论)定义 $\mathcal M_P(r,x)$，即把 $Q_r$ 中第一色场加到无穷的外部点 $x$ 磁化。则存在 $c\le M_P\le C$ 使
$$
         \mathcal M_P(r,x)
             =r^h |x|^{-2h}
                \left(M_P+O\big((r/|x|)^\sigma\big)\right)
                     \qquad (|x|\gg r).                            \tag{4}
$$
右端 $|x|$ 是欧氏长度。虽然立方体只保留立方对称，首项不依赖方位。

先看 $m(r)=r^{-h}\mathcal M_P(r,e_1)$。沿格距 $1/R$ 的一条实现列，取 $l=\lfloor rR\rfloor$，$D=\lfloor\delta R\rfloor$，$\delta$ 小且固定。按[一盒首项 (1)](contrast.md#结论)，对 $1\le a\le2$ 以及任意单位向量 $e$，固定充分小的 $r$ 后有
$$
     \limsup_{R\to\infty}
       \left|r^{-h}a^{2h}\mathcal M_P(r,a e)-c_{l,D}\right|
                        \le C_\delta r^\sigma .                     \tag{5}
$$
确实 $A_R/A_l\to r^h$，分离两点极限为 $a^{-2h}$，且 $R^3A_R/l^2\to\infty$。这里允许 $l/R\to r$ 和 $D/R\to\delta$ 的任意舍入，取整改变一格也可直接在首项证明中保留真实 $l,D$。等距 $a$ 变化时使用**同一个** $c_{l,D}$。

由伸缩 $a^{2h}r^{-h}\mathcal M_P(r,ae_1)=m(r/a)$。故 $|m(r)-m(r/a)|\le C r^\sigma$。沿二进尺度求和，把任一中间比例纳入 $a\in[1,2]$，即得 $m(r)\to M_P$，误差为 $O(r^\sigma)$，上下界由小盒系数的界传递。再用 (5) 即得 (4)。同时，在上述任意实现列上，
$$
             \limsup_{R\to\infty}|c_{l,D}-M_P|
                              \le C_\delta r^\sigma .               \tag{6}
$$
没有在固定比例 $r$ 下断言原格 $c_{l,D}$ 自己收敛。

## 任意有限远钉下的交错和

在 $P$ 中，先把若干个互离的轴向立方体钉成第一色正向，所有这些盒均在 $Q_L$ 外。另在 $R y_i$ 各放半宽 $l$ 的小盒，$l\ll R\ll L$。这里 $l,R,L$ 是物理长度，位置间隔仍用同一份 $\delta$。令 $\mathcal M_P(J)$ 为带这些远钉及 $J$ 中小盒钉扎时的原点磁化。记 $K_P(Y)$ 为第一色在 $0,y_1,\ldots,y_k$ 的连通矩。则
$$
 \boxed{\quad
       \sum_{J\subseteq[k]}(-1)^{k-|J|}\mathcal M_P(J)
            =R^{-h}(l/R)^{kh}
             \left(M_P^k K_P(Y)
                     +O_{k,\delta}\big((l/R)^\sigma+(R/L)^\sigma\big)\right).
       \quad}                                                       \tag{7}
$$
误差常数与远钉数和它们之间的距离无关。确实把所有长度乘以同一格距倒数 $N$，在每盒取格点半宽的负二次幂作场强。固定这些物理长度，沿实现列送 $N$ 到无穷。各均值除以 $A_N$ 的极限是[多盒钉扎的极限](pin.md#同时给多盒加场)。零场连通矩在 $RN$ 尺度上因伸缩不动性有同样的极限。对小盒系数用 (6) 及 $r=l/R$，$A_{\lfloor RN\rfloor}/A_N\to R^{-h}$。由此 (1) 给出 (7)。先固定远钉有限几何，才取格距极限，不要求任何趋于零的物理隙上的一致格距近似。
