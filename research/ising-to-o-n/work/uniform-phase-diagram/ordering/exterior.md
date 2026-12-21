# 有限外壳与整个外区的热响应

固定三维最近邻单位球面铁磁，整数 $2\le N<\infty$，有序点 $\alpha$ 和任意 $\theta>\alpha$。在[原点单侧源](source.md)中仍把 $e^R z_0$ 加到指数。下面计算在距原点 $A R$ 以外变温的净亏损。先只改到距离 $B R$，再与一次改动整个外区比较。证明不需要两端温度之间一直有序。

对任意 $\beta>0$，用[点荷代价与单轴积分](charge.md#由一条格轴作有限性检验)记
$$
      C_\beta=\mathcal A_\beta(\delta_0),\qquad
      \gamma_\beta=\frac{4}{27 C_\beta^2},\qquad
      \gamma_\beta=0\ \text{若 } C_\beta=\infty .
$$
$C_\beta$ 用体通量在全空间优化，取它时不需要知道 $m_*(\beta)$。以下是研究推导，待复核。

## 热响应与结论

$0<A<B\le\infty$。以格边中点的最大范数选 $A R$ 至 $B R$ 间的边集 $E$。在均匀场 $hX$ 的偶环面上，先把全部格边设为 $\alpha$，只将 $E$ 里的边一起变至 $\theta$。$B=\infty$ 时 $E$ 取内盒以外所有边。用 $K_E$ 表示这些边上的格边副本数，$\mathbb E_R,\mathbb E$ 分别表示有、无附加单侧源的两张实际正权图。取
$$
    D(A,B)=\lim_{R\to\infty}R^{-3}
       \lim_{h\downarrow0}\lim_{n\to\infty}
        \int_\alpha^\theta (\mathbb E K_E-\mathbb E_R K_E)
                                                  \frac{d\beta}{\beta},
                                                                    \tag{1}
$$
$n$ 为偶环面边长。正号对应加源后出现热亏损。另定义 $\widetilde D(A)$，用 $E$ 为整个外区，但在变外区时，内盒已经取定 $\theta$。这些极限都存在。

有
$$
 \boxed{\begin{aligned}
    \lim_{A\to\infty}\sup_{A<B<\infty}|D(A,B)|
                        &=\gamma_\alpha\,\mathbf1_{\{C_\theta=\infty\}},\\
    \lim_{A\to\infty}D(A,\infty)
                        &=\gamma_\alpha\,\mathbf1_{\{m_*(\theta)=0\}},\\
    \lim_{A\to\infty}\widetilde D(A)
                        &=\gamma_\theta\,\mathbf1_{\{m_*(\theta)=0\}} .
 \end{aligned}}                                                     \tag{2}
$$
还有下列定量结论。

* 对任意 $\theta$，所有 $A<B<\infty$ 均有 $D(A,B)\ge-O_\alpha(A^{-\eta})$，其中 $\eta>0$ 为绝对常数，$A\ge4$。若 $C_\theta=\infty$，则每个固定 $A$ 都有 $D(A,B)\to\gamma_\alpha$ 随 $B\to\infty$ 成立。
* 若 $C_\theta<\infty$，则
$$
     \sup_{A<B<\infty}|D(A,B)|
            \le K_\alpha\left(A^{-\eta}
            +\int_0^{1/(24 A^2)} e_\theta(t)t^{-5/2}\,dt\right).
                                                                    \tag{3}
$$
    此处 $e_\theta$ 是[单轴体电荷能量](../../continuity/density-energy.md)，常数 $K_\alpha$ 只依赖 $N,\alpha$。若 $\theta$ 仍有序，则包括 $B=\infty$ 和 $\widetilde D(A)$ 在内，各项绝对值均为 $O_{\alpha,\theta}(A^{-\eta})$。这给有序两端的真正外区上界。

尤其若 $C_\theta<\infty$ 而无序，则先在任意有限外壳内变温，按 (1) 取极限后的亏损对所有外壳宽度一致趋零。把内盒留在 $\alpha$ 且一开始就改整个外区，亏损却恰为 $\gamma_\alpha$。在 $C_\theta=\infty$ 的另一种情形，有限外壳本身就能承担全部亏损。这也给出一个还需排除的情形划分。第一行不能单独判为有序。

## 由点荷得到源的体极限

以下将固定宏观逆温分布记为 $b(x)$，只用以最大范数为半径、以原点为中心、有限个常值区间的情形。在格距 $1/R$ 下按 $b$ 放置耦合，先取体极限再撤场，所得态记为 $\nu_b^{(R)}$。若外部背景有序，则
$$
 \boxed{\quad
      \lim_{R\to\infty}R^{-3}\log\nu_b^{(R)}(\exp(e^R z_0))
          =\Gamma(b):=\sup_{u\ge0}\{u-\mathcal A_b(u\delta_0)\}.
          \quad}                                                   \tag{4}
$$
若外部背景无序，则左侧对每个 $R$ 为零，由共同旋转保持即可。后一情形不主张与右侧相等。

证明 (4) 时，展开实非负项 $e^{Rq}\nu_b^{(R)}(z_0^q)/q!$，对每一列 $q/R^2\to u$ 用[点荷变分](action.md#模型与结论)，阶乘对数除以 $R^3$ 趋零。$q$ 超过 $M R^2$ 的尾和在 $M$ 足够大时为指数小，因为[单点复移](point.md#合并及反向复移)只用全图边强的统一上界。有限范围内的求和与最大项只差多项式倍。齐次情形用 $J(x)\mapsto J(x/\sqrt u)$，散度由 $\delta_0$ 变为 $u\delta_0$，得到 $\mathcal A_\beta(u\delta_0)=u^{3/2} C_\beta$ 对 $u>0$ 成立，$u=0$ 取零。因而 $\Gamma(\beta)=\gamma_\beta$。

写 $b(r)$ 为半径 $r$ 的逆温。按[径向比较](charge.md#由一条格轴作有限性检验)，有
$$
   L_b(u)\le \mathcal A_b(u\delta_0)\le16 L_b(u),\qquad
   L_b(u)=\int_0^\infty 24 r^2 e_{b(r)}\left(\frac{u}{24r^2}\right)dr.
                                                                    \tag{5}
$$
用 $1\le u/(24r^2)\le2$ 的部分及 $e_\beta$ 在此区间的正下界即可知，(4) 只须取 $0\le u\le M$，$M$ 仅依赖所用逆温上界。若 $b$ 在 $D_1$ 内恒为 $\alpha$，则 $M$ 甚至可独立于其它位置的逆温选取，因为 (5) 中从零到一的积分已随 $u$ 超线性增长。若 $b$ 在某一段 $[A,B]$ 上等于 $\theta$，由倍增和凸性，
$$
       L_b(u)\ge c_M u^2
                 \int_A^B 24 r^2 e_\theta(1/(24r^2))\,dr
                              \qquad(0\le u\le M).
$$
$C_\theta=\infty$ 时，固定 $A$ 再送 $B\to\infty$，使 $\Gamma(b)$ 趋于零。取 $A=0$ 也成立。

## 把原流接到径向尾部

要得 (3) 需要比较两份很接近的体作用，(5) 本身有常数倍差距。以下证明把任一有限单点代价的最优流在远面改接到径向流，额外费用随半径趋零。写
$$
       T_\beta(r)=\int_r^\infty 24 t^2 e_\beta(1/(24t^2))\,dt .
$$
这里固定 $C_\beta<\infty$。先只在 $D_A=(-A,A)^3$ 内要求散度为 $u\delta_0$，不指定面流，所得下确界为 $F_\beta(u,A)$。它有一份最优流 $J$，由[局部弱紧与下半连续性](action.md#局部条件与配分上界)即得。对 $0<r<A$ 置
$$
                E(r)=\int_{D_A\setminus D_r}\tau_\beta(J) .
$$

给定 $\partial D_s$ 上总量 $u$ 的实外流密度 $a$，能在 $D_{2s}\setminus D_s$ 内接到外面均匀的 $u/(96s^2)$，保持中间无散度，费用至多
$$
                          C s\int_{\partial D_s} e_\beta(a)\,dS .      \tag{6}
$$
常数绝对。把 $D_{2s}$ 分成每边四格，每格边长 $s$，去掉中间八格。给各小块的外表上述两份数据，内表换符号。由 Jensen 和外表值绝对值不超过内表平均绝对值，外表的面积积分也由右侧中的内表积分控制。各块净量沿邻接图的一棵树配平，每张公共面均匀分摊，只需在固定个面之间取平均乘绝对常数。分别作[连续接合](action.md#调整远面并接回)中的线性插值和前缀积分，费用由该文 (11) 的同一 Jensen 估计控制。所用的是[三向比较与倍增](cell.md#结论)，因此不需要常数依赖 $\beta$。跨面的法向值相配，故拼接不增加分布散度。

对 $4r\le A$，在 $r<s<2r$ 选一张真实截面，使 $a=J\cdot n$ 有正确总量及面流公式，且
$$
               s\int_{\partial D_s} e_\beta(a)\,dS
                                 \le 4(E(r)-E(2r)).
$$
这是按半径积分和 $e_\beta(a)\le\tau_\beta(J)$。沿 (6) 换掉 $s$ 以外部分，再接上 $u R_0(x)=u x/(24\|x\|_\infty^3)$ 直到 $D_A$ 的边缘。由最优性，对 $0\le u\le M$ 有
$$
        E(2r)\le E(s)\le C(E(r)-E(2r))+C_M T_\beta(r) .
$$
令 $0<\lambda=C/(1+C)<1$，得到
$$
       E(2^k)\le C_M\left(\lambda^k C_\beta
                       +\sum_{j=0}^{k-1}\lambda^{k-1-j}T_\beta(2^j)
                        \right)                                     \tag{7}
$$
当 $4\cdot 2^k\le A$，用 $E(1)\le M^{3/2} C_\beta$ 起步。右侧在 $k\to\infty$ 时趋零。若 $\beta$ 有序，$T_\beta(r)=O_\beta(1/r)$ 由[二次系数](../../continuity/pressure-stiffness.md#结论)得到，所以 (7) 是 $O_{\beta,M}(2^{-\eta k})$，可取任一绝对 $0<\eta<\min\{1,-\log_2\lambda\}$。

## 任意外部的比较

取 $4\cdot2^k\le A<8\cdot2^k$，(7) 右侧加上 $C_M T_\beta(2^k)$ 再乘足够大的绝对常数，记作 $d_{\beta,M}(A)$。对内盒 $D_A$ 等于 $\beta$ 的任意上述径向分布 $b$，有
$$
\begin{aligned}
  0&\le u^{3/2} C_\beta-F_\beta(u,A)\le d_{\beta,M}(A),\\
  0&\le \mathcal A_b(u\delta_0)-F_\beta(u,A)\\
   &\hspace{10mm}\le d_{\beta,M}(A)+C_M\int_A^\infty
                                    24t^2 e_{b(t)}(1/(24t^2))\,dt .
\end{aligned}                                                       \tag{8}
$$
首个下界和第二个下界直接限制试验流即可。反向在 $r=2^k$ 作同一次改接，$2s\le A$，从 $2s$ 起使用均匀径向流。内盒以内的额外代价至多 $d_{\beta,M}(A)$。齐次情形还包括其外尾，第二种情形外尾用 (5) 的试验流积分。这给出 (8)。

在 (4) 对 $u$ 取上确界，故
$$
   -d_{\beta,M}(A)\le \gamma_\beta-\Gamma(b)
       \le d_{\beta,M}(A)+C_M\int_A^\infty
                                     24t^2 e_{b(t)}(1/(24t^2))\,dt .
                                                                    \tag{9}
$$
这是对变分值的估计，先不把无序背景的实际源代入右端。

## 热响应

先在有限图积分，(1) 内部的积分恰为变温前减变温后的附加源对数配分比，理由同[原点的温度积分](source.md#外部任意远也成立的等式)。固定 $R,A,B$ 的两个末端各为一次齐次图加有限改动，故按 (4) 取极限即可，若末端外部无序则直接用共同旋转。以下分三项。

* 对有限壳 $A<B<\infty$，(1) 等于 $\gamma_\alpha-\Gamma(b)$，$b$ 只在该壳为 $\theta$，其它位置为 $\alpha$。由 (9) 有统一的负侧误差界。若 $C_\theta<\infty$，再在上侧用 $T_\alpha(A)+T_\theta(A)$ 即得 (3)，其中 $T_\theta$ 直接换元。若 $C_\theta=\infty$，由 (5) 后的下界让 $B\to\infty$，(1) 就趋于 $\gamma_\alpha$。
* 对 $D(A,\infty)$，内盒仍为 $\alpha$，外部是 $\theta$。若 $\theta$ 有序，用 (9) 与 $T_\theta(A)=O_\theta(1/A)$。若无序，则每个 $A$ 都精确有 $D(A,\infty)=\gamma_\alpha$。
* 对 $\widetilde D(A)$，先取内盒 $\theta$、外部 $\alpha$ 的 $\Gamma(b)$，再减去 $\theta$ 的齐次源增长率。初值在 $C_\theta<\infty$ 时由 (9) 趋于 $\gamma_\theta$，在 $C_\theta=\infty$ 时由 (5) 趋于零。齐次末值仅在有序时为 $\gamma_\theta$，无序时取零。这证明 (2)。

因此排除从 $\alpha$ 到 $\theta$ 的重入，可以分别攻两条上界。先要求 (2) 第一行左侧严格小于 $\gamma_\alpha$，此项也可改用[单轴积分](charge.md#由一条格轴作有限性检验)。在通过这一步后，只须使第三行左侧严格小于 $\gamma_\theta$，或证明第二行与第一行取值相同。第一步仍可能在有质量或临界的目标温度失败，第二步仍缺将所有有限壳上的估计传给真正无限外部的论证。
