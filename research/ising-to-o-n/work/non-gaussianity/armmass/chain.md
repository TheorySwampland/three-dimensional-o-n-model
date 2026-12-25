# 逐个终点选删圈时刻时的一条线链

**有限图反例。** 考察[两张角图上的普通响应平方 (2)](../slow/domination.md#同一份端窗)的一种变形。设 $G_t$ 是同一初始 XY 图上的[实际删圈](../traceaxis/active.md#时间衰减)之后的磁核，$t_i$ 是终点 $i$ 自己的确定时刻，取值数为 $n$。写
$$
  P_i=G_0(i,F),\qquad W=G_0(w,F),\qquad
       \nu_i=F_iG_0(w,i)/W,\qquad \rho_i=G_{t_i}(i,F)/P_i.
$$
只在 $P_i>0$ 的位置使用。下列固定幂的统一上界一般不成立，即使只比较期望，
$$
  \left(\sum_i F_i\,\mathbb E G_{t_i}(w,i)/W\right)^2
  \le C [\log(2+n)]^C
   \left[\sum_{ij}\nu_i\frac{F_j\,\mathbb E G_{\max(t_i,t_j)}(i,j)}{P_i}
             +\sum_i\nu_i\,\mathbb E\rho_i^2\right].                \tag{1}
$$
把两项中后者改成 $\sum_i\nu_i\,\mathbb E\rho_i$ 也不成立。这里反例允许 $F$ 的高度比随 $n$ 指数增长。

取 $0,\ldots,n$ 的单位半径线链，边强 $J>0$ 固定，记
$$
 I_k(J)=\frac1{2\pi}\int_0^{2\pi} e^{J\cos\theta}\cos(k\theta)\,d\theta,
            \qquad \alpha= I_1(J)/I_0(J)\in(0,1) .
$$
取 $w=0$ 处的单位点源，$F_0=0,\ F_i=\alpha^{-i}$ 于 $1\le i\le n$。由各边角差相互独立，$G_0(i,j)=\alpha^{|i-j|}$。故
$$
 W=n,\qquad \nu_i=1/n,\qquad
       P_i=\alpha^{-i}\left[n-i+1+\sum_{1\le j<i}\alpha^{2(i-j)}\right].
$$
按 $n,n-1,\ldots,1$ 的顺序，先在顶点 $i$ 的时刻 $t_i$ 读出当前核，再在该点单独施加剂量 $M$ 的势。即在 $t_i$ 以前，已对所有 $j>i$ 施加相同的剂量 $M$，对其余点尚未加势。

由删圈等式 $\mathbb E G_{t_i}(x,y)=\int e^{-M T(\{i+1,\dots,n\})}\,d\mu_{xy}$。固定 $n$ 先令 $M\to\infty$，剩余的只有从未访问 $i$ 以外右段的普通桥。对 $0$ 到 $i$，与只取截短线链 $0,\ldots,i$ 计算相比，一条这样的桥在全图上的质量额外乘
$$
             \frac{I_0(J\sqrt{1-T_i})}{I_0(J)}\ge \frac1{I_0(J)}
$$
（$i=n$ 时没有这项）。确实[实际时间密度](../traceaxis/active.md#普通链的绝对时间)的余图配分比在树上逐边相乘，新增部分中只有边 $i,i+1$ 的耦合改变。故 $\mathbb E G_{t_i}(w,i)\ge\alpha^i/I_0(J)$，(1) 左端有固定正下界。对 $i\ne j$，时刻 $\max(t_i,t_j)$ 已对两者中靠右的点施加剂量，其停留时间几乎必然为正，因此 $\mathbb E G_{\max(t_i,t_j)}(i,j)\to0$。
再用 $G_t\le G_0$ 逐项成立，得
$$
       \limsup_{M\to\infty}\mathbb E\rho_i
                \le \frac{1}{(1-\alpha^2)(n-i+1)},\qquad
       \frac{F_i\,\mathbb E G_{t_i}(i,i)}{P_i}\le\frac1{n-i+1}.
$$
于是 (1) 右边为 $O((\log(2+n))^{C+1}/n)$，与左边矛盾。此处只排除了任意权的版本，未涉及各终点的两点响应可比或空间分布受限时的结论。
