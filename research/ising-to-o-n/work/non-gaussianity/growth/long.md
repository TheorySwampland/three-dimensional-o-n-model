# 长段的首次入步保留率

**研究推导，待复核。** 三维临界自由 XY，取 W，允许纯接触列。给定 $p=1+\eta>1$ 如[区间选择](budget.md)，固定充分小的 $\tau>0$，$a=1-\tau/2$。在[混合高度](height.md)的每个长段 $(u,v]$ 用 $k=v-u,\ s=2^v,\ r=2^u$。令 $\mathcal R$ 为本段子胞全部更新以后与更新以前的总质量之比。给定 $\eta,\tau$，可取 $\delta$ 充分小，$J$ 足够大，再固定 $k$ 充分大，使当 $s$ 和此前已选区间数均充分大时，
$$
    \boxed{\qquad
                 \mathcal R\le 2^{\tau k}\sqrt{X_r/X_s}.
    \qquad}                                                          \tag{1}
$$
按 $\log_2$ 读就是[所需代价 (3)](budget.md#两种长度)。允许所有更早的长短段及其间的空档。

## 一段中的时间单位

在每个长段的二进子层用
$$
             r_j=2^{-j}s,\qquad
             W(d)=m_s X_d/X_s,\qquad m_s=s^3 b_s .
$$
这里 $W(d)$ 是时间单位，单独的 W 仍是 Wick 条件。用[较宽的入盒事件](../height/transfer.md#较宽的入盒事件) $D_j(b)$、$C_j=C+Q_{r_j}$，在[权重后的局部实验](stop.md#统一的几何和输入)上记其有终点限制的质量为 $\mathsf P_j$，很小的 $j$ 用局部总质量。按 (2) 型固定倍数平均值比较 $\mathsf P_j\lesssim1$。$D_k(b)$ 放宽了真实子胞筛选，所以
$$
                             \mathcal R\le 2^{-a k}+\mathsf P_k .     \tag{2}
$$

选 $0<\xi<\tau/10$，用[长段锥势 (1)](cone.md)中的 $V,c$ 与 $Y_d$。在[高度梯度 (2)](height.md#每个区间内的局部形状)中令 $\delta$ 相对于 $c$ 充分小，选 $J$ 使该式成立，短段的振幅及长度已固定。取任意 $0<\epsilon<\xi^2/2$。由[小胞整体换端 (3)–(4)](../returnmark/transfer.md#给定新桥后数旧终点)，在 $C_* r_j\le d\le s$，
$$
    \int_{\{b\in C_j\}}\mathbf1_{D_j(b)}
                  \frac{T_{Y_d}}{W(d)}\,d\mathbb M_i
                \lesssim k^2 2^{\epsilon k}\frac{r_j}{d}\,\mathsf P_h .
                                                                      \tag{3}
$$
$h$ 为使 $r_h\ge C_3 d$ 的最大子层编号，无则取零，$r_h\asymp d$。此时 $D_h$ 已确定，$h+1$ 波的条件法向密度为 $O_\delta(k^2)$。实际用于近标记求和的小胞只须其内部二点与全格逐点有下比较。根据该文，先得平滑单位 $m(d)=d^3\max_{l\le d}(l/d)^\rho b_l$，再用 $s$ 的二荷合格性、$\rho$ 充分接近三及[单列向外传递](../spectrum/transfer.md#只在起点作假设)，在固定 $k$ 的所有这些子层上得 $m(d)\lesssim 2^{\epsilon k}W(d)$。因此不需要在 $d$ 上要求 $g_d\asymp X_d/d^3$ 或二荷的实际振幅下界。

## 自粗到细

对 $s$ 及此前区间数均趋于无穷的任一列，取共同聚点
$$
             b_j^*=\lim\sqrt{X_{r_j}/X_s},\qquad
                      p_j^*=\lim\mathsf P_j\quad(0\le j\le k).
$$
这里 $b_j^*$ 只用于本段的普通磁化率比。$b_j^*\gtrsim2^{-j}$，$b_h^*/b_j^*\lesssim2^{j-h}$ 于 $h\le j$，由[滑动红外](../../infrared/scale.md)。取 $l_0=\lceil \xi k\rceil$，使 $2^{l_0}\ge C_*$ 且 $l_0$ 超过所有固定的最小编号。

当 $j>l_0+3$ 时，令 $T(v)=V\sum_{2^{l_0}r_j\le d\le s} T_{Y_d}/W(d)$，只对二进 $d$ 求和。由
$\mathbf1_{D_j}\le e^{-T(v)}+\mathbf1_{D_j}T(v)$，第一项用[长段锥势](cone.md)，第二项用 (3)。$h\le j-l_0$ 且每个 $h$ 只收固定个 $d$，所以
$$
        p_j^*\le C_\xi 2^{\xi j+l_0} b_j^*
              + C k^2 2^{\epsilon k}
                   \sum_{0\le h\le j-l_0}2^{h-j}p_h^* .             \tag{4}
$$
在最小的 $j\le l_0+3$ 直接用第一项即可。所有常数独立于 $k$，因为 $s$ 是单位二进序列中的 $p$ 纪录。

令 $Y_j=2C_\xi 2^{\xi j+l_0} b_j^*$。若 $p_h^*\le Y_h$ 对以前的指标成立，则 (4) 第二项至多为
$$
                 C' k^2 2^{\epsilon k-\xi l_0}Y_j\le Y_j/2
$$
于 $k$ 充分大。于是逐项成立，特别 $p_k^*\le Y_k$。另有 $2^{-a k}\lesssim 2^{\tau k/2} b_k^*$。增大 $k$ 的固定门槛，(2) 的上极限严格小于 (1) 右侧的极限。否则从违例列取聚点就会矛盾。完成 (1)。
