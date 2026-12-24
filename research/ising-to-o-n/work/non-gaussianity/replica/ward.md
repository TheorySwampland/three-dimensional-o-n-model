# 四荷下界只需要宏观角流的一侧比较

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，采用[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。假设 $\limsup_R Rg_R>0$。按[二荷振幅](../summable/loss.md#在一段上读出二荷比)，$R g_R\to a>0$，磁场有牛顿高斯极限，取 $c_R=b_R/(\sqrt2\,g_R)$。以下 $r,s$ 表整数尺度，$z=s^1+\mathrm i s^2$，$V(p,q)=\langle z_p\bar z_q\rangle$。

取非负光滑径向密度 $f$，总质量一。可以取支于 $1\le |x|\le 2$ 的壳形，也可以取支于 $|x|\le 2$ 且径向不增的实心形。置
$$
      p_r(i)=\frac{f(i/r)}{\sum_j f(j/r)},\qquad
      h_r=\frac{p_r}{V(0,p_r)},\qquad m_r=\sum_i h_r(i)\asymp r .
$$
本页 $m_r$ 只指窗的总质量。取远窗 $W=h_s$，正整数 $k$ 固定，特别可取四。定义
$$
    A(q)=\frac{\langle z_0^k\bar z_q^k\rangle}{k!},\qquad
    \lambda(q)=\frac{\partial_q A(W)}{k A(W)},\qquad
    T(p,q)=\frac{\langle z_0^k z_p \bar z_q \bar z_W^k\rangle}
                    {k!\,A(W)} .
$$
这里 $\partial_q$ 指沿方向 $q$ 的一次微分。$A(W)>0$，允许任意小。$T$ 的反对称部分在最近邻上恰是真实角流。

## 固定图上一个相对估计

对任意非负 $p,q$，由[插入一枚同号探针](coefficient.md#一个带号方向)，有
$$
 \boxed{\quad
  \big|T(p,q)-V(p,q)-k V(p,W)\lambda(q)\big|
     \le C_k\left[(1+\lambda(q))\sqrt{S_W(p,p)}
                              +\sqrt{S_q(p,p)}\right].
        \quad}                                                       \tag{1}
$$
这个式子不需要临界性。确实在 $t\ge0$ 令
$$
         D(t)=\frac{\langle z_0^k z_p\bar z_{W+tq}^{\,k+1}\rangle}{(k+1)!}
                                  -V(p,W+tq)A(W+tq).
$$
该页 (1) 给 $|D(t)|\le\sqrt{kS_{W+tq}(p,p)}\, A(W+tq)$。按[固定正源的半正定性](../traceaxis/exchange.md#正交亏损的符号)，平方根至多是 $t=0$ 的值加 $t\sqrt{k S_q(p,p)}$。$A(W+tq)$ 是全部零点在负半轴的多项式，使用[两种荷的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)固定 $k$ 枚正标记后只留负源，按总荷只剩第 $k$ 次。故
$$
       A(W+tq)\le A(W)e^{kt\lambda(q)},\qquad
              A(q)\le A(W)\lambda(q)^k .                            \tag{2}
$$
后者是 $k$ 个根参数的几何均值不超过算术均值。取 $\sigma=(1+\lambda(q))^{-1}$，对次数至多 $k+1$ 的 $D$ 在 $[0,\sigma]$ 插值，$|D'(0)|\le C_k \sigma^{-1}\sup|D|$。除以 $A(W)$ 即得 (1)。尤其当 $\lambda(q)$ 很大时，误差只线性放大。

## 两个半径

取固定整数 $C>2$，定义
$$
       \mathcal J_k(r,s)
          =\frac{T(p_{Cr},h_r)-T(h_r,p_{Cr})}{k}.
$$
若 $r\to\infty,\ s/r\to\infty,\ c_s/c_r\to1$，则
$$
     \boxed{\quad
      \mathcal J_k(r,s)=
             \lambda(h_r)-C^{-1}\lambda(h_{Cr})
          +o(1)\big(1+\lambda(h_r)+\lambda(h_{Cr})\big).
       \quad}                                                       \tag{3}
$$
确实两份概率窗在 $W$ 上的普通响应都趋一；以它们作 $p$ 时，$S_W(p,p)\to0$ 由[磁振幅匹配的两弱端](../arrival/ratio.md#结论)及相同的二荷振幅比。实心形可先去掉 $W$ 在半径 $\epsilon s$ 以内的部分。由 $V(x,y)\lesssim(1+|x-y|)^{-1}$ 和 $W_i\lesssim s^{-2}$，这部分对任意概率窗的普通响应至多 $C_f\epsilon^2$，故其 $S$ 半范数也至多此量。用光滑截断即可回到壳形的比较。$S_{h_r}(p_{Cr},p_{Cr})$ 和 $S_{h_{Cr}}(p_r,p_r)$ 均由普通磁高斯性趋零，因为 $C$ 固定。两次使用 (1)，后一次乘 $m_r/m_{Cr}\to C^{-1}$，普通二点相消即得。这步不要求 $c_r$ 有正下界。

还有一个保持半径 $s$ 不动时的直接读法。令 $\Gamma$ 为 $k-1$ 条 $0\to W$ 指定普通桥，$q_\Gamma$ 为余下平方半径。由[共同时间表](../traceaxis/active.md#普通链的绝对时间)，不论将这份配对质量归一与否，
$$
       \lambda(F)=
         \frac{\int V_{q_\Gamma}(0,F)\,d\Pi_\Gamma}
              {\int V_{q_\Gamma}(0,W)\,d\Pi_\Gamma} .
$$
所以 (3) 检验的是有 $k-1$ 条同根臂时，剩下一条普通臂从内壳到外壳的相对损失。

## 真实通量与待证的一侧界

把 $T(\delta_x,\delta_y)$ 简写为 $T(x,y)$。对任意包含零点的有限集 $E$，有
$$
       \frac{\beta_*}{2k}
          \sum_{\substack{x\in E,\ y\notin E\\x\sim y}}
                        [T(y,x)-T(x,y)]
                   =1-\lambda(W\mathbf1_E)\in[0,1] .              \tag{4}
$$
在 $E$ 内同时作 $z_x\mapsto e^{\mathrm i\theta}z_x$，对含标记的积分求导。作用的每条出边给
$\mathrm i\beta_*(z_x\bar z_y-\bar z_x z_y)/2$，正标记给 $\mathrm i k$，负标记给 $-\mathrm i k\lambda(W\mathbf1_E)$，即得 (4)。也可将各边写成平面有向流对已知源汇的净通量。壳形且 $E$ 在壳内时，右边恰为一。

考虑下列**尚待证明**的比较。对充分大 $r$，$s\gg r$ 且 $c_s/c_r\to1$，
$$
                \limsup \mathcal J_k(r,s)\le K<\infty .             \tag{5}
$$
这里 $C>2$ 只须固定一份整数。$k=1$ 时 $\lambda(h_r)=\lambda(h_{Cr})=1$，由 (3) 得极限 $1-1/C$。若能对 $k=4$ 把 (4) 的真实流换成这一对磁窗并保留任一有限上界，便能直接控制四荷的振幅。下文取 $K\ge1-1/C$。

## 跨壳下界

取任意 $r\to\infty,\ s/r\to\infty,\ c_s/c_r\to1$。假设实心形满足 (5)，则
$$
           \liminf A(h_s)/A(h_r)\ \ge ((1-1/C)/K)^k .              \tag{6}
$$
说明如何收尾。中间任一 $r\le u\le s$ 均有 $c_s/c_u\to1$。事实上任两充分大的有序半径上，若倍率有界则由[牛顿核下的二荷轴值](../plateau/drift.md#全部充分大的半径可用)比趋一；若倍率无界则由[两尺度的一访比](../arrival/ratio.md#结论)上极限不超过一。对两个连续子段相乘即可。

由 (3)，任取固定小 $\eta>0$，存在固定的 $M_\eta>C$ 使充分晚的各个 $u=C^j r\le s/M_\eta$ 满足
$$
          \lambda(h_u)\le K+\eta+
                                      (C^{-1}+\eta)\lambda(h_{Cu}).
                                                                    \tag{7}
$$
否则可在半径比趋无穷时反选出失败子列。对最后的 $u$，$Cu$ 与 $s$ 之比在 $[1/M_\eta,1]$。因 $f$ 径向不增且 $m_r\asymp r$，有 $h_{Cu}\le C_f M_\eta^2 W$，从而 $\lambda(h_{Cu})\le C_f M_\eta^2$。从末端倒推 (7)，先送半径比趋于无穷，再送 $\eta\downarrow0$，得 $\limsup\lambda(h_r)\le K/(1-1/C)$，最后应用 (2)。

记 $\rho=\tfrac12((1-1/C)/K)^k$。对于壳形，若 $c_s/c_r\to1$ 且 $A(h_s)\le \rho A(h_r)$，则 $\lambda(h_r)\ge \rho^{-1/k}$。选 $\eta$ 使 (7) 定常值严格小于此数，$C^{-1}+\eta<1$。若 (5) 成立，则对所有充分大且 $s/r$ 趋于无穷的这种区间，必有
$$
                A(h_s)\lesssim_{\eta,k}
                  (r/s)^{\,\log_C(1/(C^{-1}+\eta))} .
                                                                    \tag{8}
$$
确实沿 (7) 逐级正推会使 $\lambda$ 超出定常值的量按 $(C^{-1}+\eta)^{-1}$ 增长。而任一上述位置的 $A(h_s)\lambda(h_u)$ 由[同号逐次比较](../reconnect/pin.md#钉点后的同号源)至多为一，因为 $V(0,h_u)=V(0,h_s)=1$，$k$ 枚负标签在固定正源 $z_0$ 下逐个抽取即可。于是到最后一个位置得到 (8)。特别若内外半径比超过 $A(h_s)^{-2}$ 的任意大倍数，取 $\eta$ 充分小即可矛盾。

## 对数尺度

回到实心形。若 (5) 成立，则存在 $c,\gamma>0$ 使
$$
                   A(h_{2^j})\ge c\,c_{2^j}^{\,\gamma} .           \tag{9}
$$
确实由 (6) 及二荷比的上极限不超过一，存在固定 $m\in\mathbb N,\ \delta>0$，当 $b\ge a+m$ 且 $a$ 充分大时，
$$
          A(h_{2^b})\le \rho A(h_{2^a})
             \quad\Longrightarrow\quad
                     c_{2^b}\le(1-\delta)c_{2^a}.
$$
从固定的大下标开始，每次取首个满足 $b\ge a+m$ 的上述折损点。无论 $b=a+m$ 或 $b>a+m$，都有 $A(h_{2^b})\ge c_{f,m,k,K} A(h_{2^a})$，前者由 $h_{2^a}\le C_{f,m}h_{2^b}$，后者由首达性质和单步同样的点态支配。未完成的一段同理有固定倍数下界。若截至 $j$ 有 $l$ 个完成区间，则 $c_{2^j}\le C(1-\delta)^l$，用到最后一段的二荷比有界。同时 $A(h_{2^j})\ge c_1 c_2^l$，即得 (9)。

例如 $k=4$ 时，如果另有 $c_{2^j}=j^{-o(1)}$，则 (9) 与[接触估计 (1)](../summable/contact.md#结论)及[体积窗亏损可和](../summable/window.md)矛盾。取尺度 $R=2^j$，在大盒用宽磁窗 $F\asymp R^{-5/2}$，使每个内盒点 $i$ 的平移窗 $\tau_i h_R$ 都受 $C\sqrt R F$ 支配。由正性，接触估计中的 $A/R$ 至少是本页 $A(h_R)$ 的固定正倍数。于是磁亏损至少是 $j^{-1/2-o(1)}$，不能可和。本页的缺口集中于 (5)。
