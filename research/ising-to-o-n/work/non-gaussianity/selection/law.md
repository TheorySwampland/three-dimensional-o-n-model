# 二进增长的平移极限与单一长度的选择

**研究推导，待复核。** 取三维临界自由 XY，假设 W，允许纯接触子列。这里只用长段，另一路径见[两种长度的直接选择](../growth/budget.md)。写
$$
 x_j=\log_2 X_{2^j},\qquad y_j=x_j-x_{j-1},\qquad
 D_j=\max_{0\le i\le j}\{\gamma(j-i)+x_i-x_j\}
$$
其中 $0<\gamma<1$。$D_j$ 记录当前 $x_j-\gamma j$ 离此前最大值的差。取任意趋于无穷的三半纪录 $N$，即 $x_N-\frac32N=\max_{i\le N}(x_i-\frac32i)$。设 $x_N/N\to p_*$。在 $1\le j\le N$ 均匀取根，取 $(y_{j+t},D_{j+t})_{t\in\mathbb Z}$ 的任一极限律 $\mu$，记极限坐标为 $(Y_t,D_t)$，容许 $D_t=\infty$。

## 结论

只用[单臂比较 (3)–(4)](../ratio/arm.md#两种端点)，有
$$
      p_*-\tfrac32\le\mu(D_0=\infty)\le
                    \frac{2-p_*}{2-\gamma}.                         \tag{1}
$$
令 $\gamma\downarrow0$ 给出 $p_+\le5/3$。这里 $p_+=\limsup\log_R X_R$。再取 $\gamma=5/6$，仅用[滑动窗口长段](window.md)及[首越下界 (4)](../growth/height.md#一项筛选)，有
$$
  \boxed{\quad
  p_*=\tfrac32,\qquad \mu(D_0=\infty)=0,\qquad
      \mu(L=1)=\mu(L=2)=\tfrac12,\qquad
  L=\lim_{m\to\infty}\frac1m\sum_{t=1-m}^0 Y_t .
       \quad}                                                       \tag{2}
$$
因而在 $p_+>3/2$ 分支不需较短的单次试验。若只用长段，(2) 仍容许两种相互分离的增长速度同时出现。低速一支自身有正密度的 $5/6$ 纪录。

## 逃向无穷的部分

由[滑动红外](../../infrared/scale.md)，
$0\le x_j-x_i\le2(j-i)+C_0$。用 $[0,2+C_0]\times[0,\infty]$ 的紧拓扑，负指标任意补齐，以上极限律总可抽取且平移不变。由双边平移的逐点遍历定理，$L$ 存在且等于给定不变事件族的 $Y_0$ 条件均值。因此 $0\le L\le2,\ \mathbb E L=p_*$。递推
$$
 D_t=(D_{t-1}+\gamma-Y_t)_+
$$
在扩充区间上连续，故 $I=\{D_0=\infty\}$ 是不变事件。格点有
$$
          D_j-D_{j-1}=\gamma-y_j+(y_j-\gamma-D_{j-1})_+ .
$$
右侧有界连续。在格点取平均时因 $D_0=D_N=0$ 而为零。极限中对 $\{D_0<\infty\}$ 积分仍为零，只需将差的两项都截断在 $B$，由平稳性相消，再由差的一致有界性送 $B\to\infty$。因此
$$
             \mathbb E[\mathbf1_I L]=\gamma\mu(I).                  \tag{3}
$$
此式只给出 $I$ 上的平均，未把每个向上恢复的区段都当成慢增长。由 $L\le2$ 得 (1) 右式。

## 相对臂损失

记 $P$ 是[无限单臂一访](../../xy-threshold/arm.md)，$z_j=-\log_2(2^{3j}P(2^j e_1)/X_{2^j})$。由[单臂平方和](../../xy-threshold/dormant/residence.md#盒和与检测)和[二荷判据](../../large-charge/chargecriterion.md)，$z_N\ge x_N-\frac32N-o(N)$。

固定 $A>0$，把 $D_j\le A$ 的指标列出，包含 $0,N$。列内 $X_l/X_{2^j}\lesssim_A(l/2^j)^\gamma$，故 $g_{2^j}\asymp_A X_{2^j}/2^{3j}$，见[舍去内盒](../ratio/record.md#先用普通臂归一)的首步。对任一固定 $m$，从最小指标出发，每次取前方 $m$ 格以内最远的表内指标，无则只走到下一表内指标。相邻两步总长大于 $m$。由[单臂比较 (3)–(4)](../ratio/arm.md#两种端点)，每步 $i\to j$ 的 $z_j-z_i$ 至多 $C_A+j-i$，长度不超过 $m$ 且起点充分大时只付 $C_A$，常数不依赖 $m$。长度超过 $m$ 的步内部都不在表内。相加得
$$
     z_N-z_0\le\#\{1\le i\le N:D_i>A\}
                         +O_A(N/m)+O_{A,m}(1).
$$
依次送 $N,m,A$ 至无穷，$A$ 取分布连续点，得 (1) 左式。三半纪录存在由[严格端点](../../large-charge/strictendpoint.md)。若 $p_+>3/2$，按 $x_j-\frac32 j$ 取此前最大点就能在这种纪录上实现 $p_+$，因最大点的分子至少不减、指标至多为原指标。故 (1) 的推论对 $p_+$ 也成立。

## 固定长度的随机相位

以下固定 $\gamma=5/6$。记 $H=\{D_0<\infty,\ L>1\}$，它也是不变事件。证明
$$
                      \tfrac12\mathbb E[\mathbf1_H L]\le p_*-1 .    \tag{4}
$$
给定任意小 $\varepsilon>0$，可取 $1<p\le9/8$ 及 $A$ 足够大，使下列事件漏掉的 $H$ 质量不超过 $\varepsilon$，
$$
         D_0<A,\qquad \sum_{t=1-l}^0 Y_t>p l-A\quad(l\ge1).
$$
这是由 $L$ 的定义，先让 $p$ 趋近一，再增大 $A$。固定小 $\tau>0$，在[滑动长段 (2)](window.md)中用这组常数，取足够大的固定 $k$。将上式截到 $l\le h$ 得开集 $E_h$。$k$ 格增量 $S_k=\sum_{t=1-k}^0Y_t$ 介于 $0$ 和 $2k+C_0$，故
$$
 \begin{aligned}
 \liminf_N \frac1{Nk}\sum_{j=h+k}^N
       (x_j-x_{j-k})\mathbf1_{E_h(j)}
       &\ge\frac1k\mathbb E[S_k\mathbf1_{E_h}]\\
       &\ge\mathbb E[L\mathbf1_H]-(2+C_0/k)\varepsilon .
 \end{aligned}
$$
$E_h(j)$ 表示在原列以 $j$ 为根检验。第一步用非负下半连续，第二步用 $H$ 的不变性。取 $h=h_N\to\infty$ 足够慢仍有相同下极限。每个通过的 $j$ 都满足 (1) 型[长段窗口](window.md)，常数只依赖 $p,A$。

在 $k$ 个余数类中取使通过指标的 $k$ 格增量和最大的一个。所选区间 $(j-k,j]$ 互不交叠，总增量至少是所有通过指标增量和的 $1/k$。只用这些区间作筛选。由[高度首越](../growth/height.md#一项筛选)，全部筛选的负二进对数保留率至多 $x_N-N+O(\delta N/k+1)$。由[长段保留率](window.md)，该量至少是所选总增量的一半减 $\tau N+o(N)$，丢弃首尾固定个段不影响结果。送 $N$ 至无穷，随后令 $k$ 任意大、$\tau,\varepsilon$ 任意小，即得 (4)。整个论证没有在同一条路径上使用越来越大的单步倍率。

## 剩余的两种速度

令 $B=I^c\setminus H$。由 (3)、(4) 有
$$
     (1-\gamma)\mu(I)+
       \mathbb E[\mathbf1_H(1-L/2)]+
       \mathbb E[\mathbf1_B(1-L)]\le0.
$$
三项非负，故 $\mu(I)=0$，$H$ 上 $L=2$，$B$ 上 $L=1$。由 (1) 及三半纪录有 $p_*=3/2$，于是两支各占一半。最后在 $B$ 上截断 $D$ 再取差，有
$$
   \mathbb E[\mathbf1_B(Y_0-\gamma-D_{-1})_+]=(1-\gamma)/2.
$$
被积量为正就有 $D_0=0$，且该严格不等式只需看两处坐标。因此低速支中还有固定正比例以正余量刷新 $5/6$ 纪录。
