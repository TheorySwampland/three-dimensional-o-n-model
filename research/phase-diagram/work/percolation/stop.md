# 在可见符号簇第一次碰壁时停止测试

研究推导，待复核。用[逐列分部](../doubling/column.md)的记号，$N\ge2$，原有限图零场，隐块维数 $a=1,2$ 且 $a<N$，其一轴为 $Y$，可见轴为 $X$。本页把有限盒截断的跨边项改成左边对可见簇的限制。这个限制涉及整簇，不能用[留盒开迹](bridge.md)的反射估计直接支付。

## 任意递减的簇权

给定可见坐标，对每条边 $il$ 独立置开，概率为
$$
       p_{il}=1-\exp\{-2J_{il}(x_i x_l)_+\}.
$$
记 $C_k$ 为 $k$ 的开簇，$u_i=|x_i|$。给定所有坐标绝对值及开边后，每个簇上的 $X$ 符号独立等概率。用 $\mathbb E$ 表示联合期望。取确定 $f_k\ge0$ 和任意包含 $k$ 的集合上的函数 $b_k\in[0,1]$，要求 $b_k$ 随集合增大而不增。记
$$
    A=\sum_k f_k x_k \mathbb E[b_k(C_k)\mid x],\qquad
    T_l=\sum_k f_k u_l u_k\mathbf1_{\{l\in C_k\}} b_k(C_k).
$$
对任意比较图 $0\le B\le J$ 及任意 $j$，
$$
 \boxed{\qquad
  \mathbb E T_j+\mathbb E\sum_i K^B_{ij}(D_i+d_i T_i)
   =\mathbb E\sum_i K^B_{ij}
            \left(f_i b_i(C_i)+\sum_l(J-B)_{il}T_l\right),
 \qquad}                                                            \tag{1}
$$
其中 $D_i\ge0$。具体地，在 $x_i x_l>0$ 时强制 $il$ 分别闭、开而其它边不动，记相应簇为 $C_k^-,C_k^+$，则
$$
 D_i=\sum_{l:x_i x_l>0}2J_{il}|x_l|e^{-2J_{il}x_i x_l}
                       \sum_k f_k u_k (b_k(C_k^-)-b_k(C_k^+)).
$$

事实上 $A$ 对 $x$ 为 Lipschitz 函数。在任一无零点的符号区内微分，边概率微分时若簇有变化，$k$ 已连到其中一端，$x_k,x_l$ 必同号，故
$\partial_{x_i} A=\mathbb E[f_i b_i(C_i)-D_i\mid x]$。在[逐列分部 (1)](../doubling/column.md#任意一列都可单独取测试)中用光滑逼近即可，边界坐标的零集为零测集，有限图上各导数有界。又对任何只读绝对值的量 $H$，由簇号独立有 $\mathbb E[H x_i A]=\mathbb E[H T_i]$。代入即证。

## 盒截断

用[两种截断](../doubling/shell.md)的全格记号，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$，$G$ 是全点积，$X_L=\sum_{x\in Q_L}G(x)$。取 $F=Q_L,\ R\ge8L$，$f=\mathbf1_F,\ b_k=\mathbf1_{\{C_k\subset Q_R\}}$。令
$$
  Z_L(R)=\frac1{|F|}\mathbb E\sum_{C\subset Q_R} m_{C,F}^2,\qquad
                      m_{C,F}=\sum_{k\in C\cap F}u_k.
$$
这里对全格参考态按上节置边，每个开簇计一次。记 $\Xi_\delta$ 为原记录上隐块按 $\beta-\delta$ 重抽的自由全格单轴磁化率。则对 $0<\delta<\beta$，
$$
 \boxed{\quad
  Z_L(R)\ \le\ \Xi_\delta+
       C\delta\left(X_L^2+
                L^3\sum_{s=2^j L,\ L\le s\le 2R}\frac{X_s^2}{s^3}\right).
         \quad}                                                       \tag{2}
$$

先在充分大的周期上取 $B$ 只在 $Q_{R+1}$ 内边为 $\beta-\delta$，其它地方为零。在 (1) 右边的第二项，$T_l>0$ 必有 $l\in Q_R$，所以 $il$ 上的系数恰为 $\delta$。舍去左边的附加项，将 $j\in F$ 求和并除以 $|F|$。左边及右边第一项均可在固定 $L,R$ 送周期到无穷，因是否留盒只读盒内和跨边，右边第一项用 $b_i\le1$ 及增图至全格支付。右边第二项先以 $K^J_{ij}$ 代 $K^B_{ij}$，再以 $1$ 代 $b_k$，所得 $\mathbb E[K^J_{ij}x_l x_k]$ 正是[环带估计 (7)](../doubling/shell.md#截断隐图)的四点。$N=2$ 时也可直接按[两块的格条件](../doubling/column.md#没有外场时的核)用两个二点乘积。送周期到无穷，同该环带估计求和即得 (2)。这里不需要把某一整张周期重抽图行和换成全格自由行和。

## 一个足够的单臂条件

若存在固定 $A\ge8,\ c>0$ 使充分大 $L$ 都有
$$
                        Z_L(\lceil AL\rceil)\ge c X_L,               \tag{3}
$$
则 $\Xi_\delta\gtrsim 1/\delta$。确实 $X_L$ 无界而 $X_{2L}\lesssim X_L$，取二进 $L$ 为首次达到 $\epsilon/\delta$ 的尺度，(2) 中括号为 $O_A(X_L^2)$，取足够小的固定 $\epsilon>0$ 即可。

一种保证 (3) 的条件是对上述可见轴有
$$
           \mathbb E[u_0\mathbf1_{\{C_0\not\subset Q_r\}}]
                          \le C\sqrt{X_r/r^3}.                       \tag{4}
$$
事实上，记 $S_F=\sum_{k\in F}x_k$。由[零磁化下的条件识别](../resample/mass.md#无磁化发散点)，条件号图为自由图，可用自由 FK 表示。于是
$$
   \mathbb E\sum_C m_{C,F}^2=\pi S_F^2\asymp L^3 X_L,\qquad
   \mathbb E\sum_C m_{C,F}^4\le\pi S_F^4\le3(\pi S_F^2)^2 .
$$
第二行所用四阶界见[同轴矩比较](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较)。由 (4)，触壁簇在 $F$ 内的总质量期望至多 $C L^3\sqrt{X_{R-L}/(R-L)^3}$。对触壁簇之和用一、四阶矩的 Hölder 插值，触壁的二阶矩总损失除以 $\pi S_F^2$ 后至多
$$
 C\left(\frac{L^3 X_{R-L}}{X_L(R-L)^3}\right)^{1/3}
                         \le C'(L/R)^{1/3},
$$
末步用[滑动红外界](../doubling/critical.md#每个尺度区间保留一定比例的尺度)。故取足够大 $A$ 即得 (3)。目前未证明 (4)，(2) 本身不依赖它。

## 无条件的上极限

另由[留盒开迹 (1)](bridge.md#结论)在 $L\asymp\delta^{-2/3}$ 有 $\Xi_\delta\gtrsim X_L$，常数取小。记 $p=\limsup\log X_L/\log L$，结合[两种截断 (3)](../doubling/shell.md#结论)，
$$
 \limsup_{\delta\downarrow0}\frac{\log\Xi_\delta}{\log(1/\delta)}
  \ge\max\left\{\frac{2p}{3},\
                     \min\left(1,\frac{p(4-2p)}{3-p}\right)\right\}\ge1.
$$
这里 $1\le p\le2$，第二项在 $1\le p\le3/2$ 等于一。这一结论没有用到簇条件，尚未给出相应的下极限。
