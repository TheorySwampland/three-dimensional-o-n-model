# 从一张镜面到完整外壳的任意幂比较

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。假设[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界，不预设共形性。下述 (1) 已有[六条短方臂的证明 (11)](../screen/crossbox.md#任意幂的传递)，不需任何报告。本页保留另加[匹配单环](../smoothing/report.md#匹配检验)的证明，以便同时处理真空上的任意有界外测。取任意有界读数 $Z$，支在 $Q_r$，$r\ge1$，以及任一格轴 $y$。记
$$
       m_n(Z)=E^{\rm free}_{Q_{4n}}
                 \left|E[Z\mid\partial Q_n]\right|,\qquad
       t_h(Z)=\left(E[ Z\,\theta_{y=h}\overline Z]\right)^{1/2}.
$$
内核用 $Q_n$ 的近邻条件律，右端的反射在**全格**自由态计算。对每个固定 $\alpha>0$，有常数 $C_\alpha$ 使
$$
  \boxed{\quad
        m_L(Z)\le C_\alpha\left[
           (r/L)^\alpha m_r(Z)
          +\max_{2r\le h\le L}(h/L)^\alpha t_h(Z)\right],
                            \qquad L\ge 2r .
  \quad}                                                            \tag{1}
$$
上界对 $Z,r,L$ 一致。特别地，若固定格块的真空单轴反射范数为 $O(h^{-p})$ 或 $o(h^{-p})$，自由盒一阶预测和[任意向量间整板范数](sandwich.md)分别也是 $O(L^{-p})$ 或 $o(L^{-p})$。取 $\alpha>p$ 即可。

用于[一圈](fixed.md#两个测试)，在标准柱曲率界下，只须
$$
             E[X(0)X(h e_3)]\le C h^{-6},\qquad X=J,F_{12},          \tag{2}
$$
就有 (P)、(H) 的三次幂，测量方向为各自横轴。于是给定非零全格距共形磁场和 $B>0$ 时，**只加单轴反射取等 (R)** 即得[一圈全部多槽分离核与共同初级律](time.md#逐槽的共形律)及[所有重叠磁窗单应力 Ward 等式](bilateral.md#恢复接触)。这不再要求额外的一圈算子界或一圈周期检验。在[匹配条件推出的共形判据](../smoothing/average.md)中，$B>0$ 也已由[平坦报告](matched.md)给出。标准柱曲率、匹配检验、全格距共形律和 (R) 均未在 XY 无条件证明。

## 所用的一个双切环

固定整数 $A\ge128$。在自由立方环
$$
                      D_s=Q_{4As}\setminus Q_{\lfloor s/2\rfloor}
$$
上记 $U_s,V_s$ 分别为 $Q_{2s}\setminus Q_s$ 和 $Q_{2As}\setminus Q_{As}$ 的全部自旋，律记为 $\mathbb Q_s$。在 $Q_{2As}\setminus Q_s$ 内取一张有限表 $Y$，各项为线性磁信号加独立连续噪声。先固定表参数 $j$，再令 $s\to\infty$。每个信号的原自旋系数绝对值至多
$$
              C_j (s^3 X_s)^{-1/2},
                 \qquad X_s=\sum_{Q_s}E[s_x\cdot s_0].
$$
允许再给与自旋无关的随机位置与标记，固定参数时表长一致紧，噪声取同一固定概率密度。假设
$$
       \lim_{j\to\infty}\limsup_{s\to\infty} b_{s,j}=0,\qquad
       b_{s,j}=E_{\mathbb Q_s}
        \left\|\mathcal L(U_s,V_s\mid Y)
                   -\mathcal L(U_s\mid Y)\otimes\mathcal L(V_s\mid Y)
        \right\|_{\rm TV}.                                          \tag{3}
$$
总变差按事件差的上确界，位置表及宽度等标记包括在 $Y$ 内。这里不必给报告误差指定速率。上述条件包括固定球壳比的[双切自由环 (2)](../smoothing/report.md#匹配检验)及其[齐次 Poisson 版本](../separated/palm.md#从单环取得此版本)。有全格距磁场极限时，在固定 $s$ 与窗宽比下用[磁单位比较](../normalization.md)即得上述系数界。

## 若一条缩放列在镜面上消失

设 $n\to\infty$ 并有一列 $Z_n$，满足[六面自由盒的两项前提](door.md)，即支撑半径 $o(n)$，每个固定小比例半径处的 $m_{\lfloor\lambda n\rfloor}(Z_n)$ 有界、$t_{\lfloor\lambda n\rfloor}(Z_n)\to0$。则
$$
                         m_n(Z_n)\longrightarrow0 .                 \tag{4}
$$
令 $s=\lfloor 2n/(3A)\rfloor$，故 $As<n<2As$。记 $\pi$ 为 $Q_{4As}$ 的完整自由盒律。取 $\ell=\lfloor\lambda n\rfloor$，$\lambda$ 足够小，使 $4\ell<s/4$，且 $\ell$ 包含整个支撑。$U_s$ 是真角壳，定义有号密度
$$
          f(U_s)=E_\pi[Z_n\mid U_s]\,
                         \frac{d\pi_{U_s}}{d(\mathbb Q_s)_{U_s}} .
$$
有限格点边缘均严格正。它满足
$$
        \|f\|_\infty\le C m_\ell(Z_n)\le C_\lambda,\qquad
        E_{\mathbb Q_s}[f\,H]=E_\pi[Z_n H]                           \tag{5}
$$
对任一只读 $Q_s$ 外自旋和相应独立噪声的有界 $H$ 成立。确实用半径 $\ell$ 的预测换掉 $Z_n$，再在 $\pi$ 中同时切去 $Q_{4\ell}$ 和 $Q_{\lfloor s/2\rfloor}$ 的出边。按[固定比例删边比较](../../ising-ii/annulus/twist.md#任意记录与删边集合)，$\partial Q_\ell,U_s$ 的联合边缘被常数乘两个独立边缘支配，正是 $m_\ell$ 所用自由盒和 $\mathbb Q_s$ 所用自由环。得到第一式。第二式只用 $U_s$ 隔开内部，删去内盒并未改变外侧条件核。

固定 $j$。对任一给定的有限位置表，用 $W$ 表噪声前的信号向量。由 (5) 及[自由盒零响应 (1)](door.md)，对每个 $\xi$，
$$
                E_{\mathbb Q_s}[f e^{\mathrm i \xi\cdot W}]
                       =E_\pi[Z_n e^{\mathrm i \xi\cdot W}]
                                 \longrightarrow0 .                 \tag{6}
$$
右边恰是**未挖内洞的有限自由盒**，所以不需要把自由环的稀有事件直接和全格比较。信号的普通二阶矩由全格同色二点及两尺度比较一致控制。故有号信号律总变差有界且一致紧，由 Fourier 唯一性弱趋零。加上固定密度噪声后总变差趋零。具体地，把积密度在一阶范数中逼近为紧支连续函数，在固定信号和输出紧集上用平移等度连续性，小尾由原紧性控制。对固定长度的位置表以上结论一致，否则直接取反例表列。若表长随机，先截到固定长度再放开即得
$$
                   E_{\mathbb Q_s}|E_{\mathbb Q_s}[f\mid Y]|
                                                \longrightarrow0 .
$$

现在对于 $|H(V_s)|\le1$，
$$
       |E_\pi[Z_n H]|\le E_{\mathbb Q_s}|E_{\mathbb Q_s}[f\mid Y]|
                                  +2 C_\lambda b_{s,j}.              \tag{7}
$$
先送 $n$ 再送 $j$，右侧趋零。因 $\partial Q_n\subset V_s$，可用该层预测的符号作 $H$。最后从 $Q_{4n}$ 切去 $Q_{4As}$ 的出边，在 $\partial Q_n$ 上付固定常数，得到 (4)。检验 (3) 的末项实际上只需控制 $V_s$ 上这一枚符号与 $f$ 的平均条件协方差。

## 取首次最大值

先注意 $m_l(Z)\le C m_h(Z)$ 对 $r\le h\le l$，因为给定 $\partial Q_l$ 可先取 $\partial Q_h$ 上的内核预测，再在 $Q_{4l}$ 中切出 $Q_{4h}$。现反设 (1) 没有统一常数。沿反例列取
$$
              n=\min\arg\max_{r\le h\le L} h^\alpha m_h(Z).
$$
则 $n/r\to\infty$，且 $n^\alpha m_n(Z)$ 除以
$r^\alpha m_r(Z)+\max_{2r\le h\le L} h^\alpha t_h(Z)$ 趋于无穷。对 $Z_n=Z/m_n(Z)$，支撑半径为 $o(n)$，并且每个固定 $0<\lambda<1$ 有
$$
       m_{\lfloor\lambda n\rfloor}(Z_n)\le (2/\lambda)^\alpha,
                 \qquad t_{\lfloor\lambda n\rfloor}(Z_n)\to0.
$$
于是 (4) 与 $m_n(Z_n)=1$ 矛盾，证明 (1)。若 $m_r(Z)=0$，最初的比较已给左侧为零。$\alpha$ 是任意事先选定的固定数，结论未给 $C_\alpha$ 关于次数的增长界。

## 两项附带结果

* 若仅给出 (2)、标准柱曲率和非零全格距磁场极限，尚未给出 (R)，也有
  $$
         m_L(V_M)+\|B_L(V_M)\|\le C(M/L)^{5/2}
                                   \qquad(L\ge C_0 M).              \tag{8}
  $$
  这里 $V_M$ 为[一圈带一枚径向磁壳](dress.md)，允许最内球。取 $r=C_1 M$。按刚证的 (P)，在自由 $Q_{4r}$ 中以半径 $\lfloor M/32\rfloor$ 的预测换去一圈，切出其四倍盒。壳磁腿的和除磁单位后在外图的一阶范数由 Wick 至多为 $C M^3$，正与 (P) 的 $M^{-3}$ 抵消，故 $m_r(V_M)\le C$。有界 $M$ 用普通上确界。(H) 已有，故[扣掉中心的镜奇五次界](subtract.md)及[壳的真空向量](edge.md#两个不同法向的资料)给 $t_h(V_M)\le C (M/h)^{5/2}$。用 (1) 取 $\alpha>5/2$，再用[整板界](sandwich.md)即得 (8)。全格对称可使实际板的方向与最初检测的轴不同。
* 若只取曲率，不设 (2)，则对[两张奇镜面](subtract.md)所述对称类中的任意半径 $r$ 有界读数，(1) 也给 $m_L(Z)\le C(r/L)^{5/2}\|Z\|_\infty$。取 $\alpha>5/2$，$h$ 与 $r$ 可比的段用平凡界，余下用该文 (1)。这一步不把 $5/2$ 自动提升到三。
