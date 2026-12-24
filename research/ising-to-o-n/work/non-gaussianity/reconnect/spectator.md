# 两种反端的稀少桥表和新增的一条指定桥

**研究推导，待复核。** 在有限零场铁磁单位球面图，固定整数 $N\ge3$，用 $z=s^1+\mathrm i s^2$ 及[普通桥的实际时间](../traceaxis/active.md#普通链的绝对时间)。给定的窗均非负。写
$$
      V(F,G)=\langle z_F\bar z_G\rangle,\qquad
      \sigma(F,G)=\left(V(F,G)^2
                       -\tfrac12\langle z_F^2\bar z_G^2\rangle\right)^{1/2}.
$$
$\sigma(F,G)$ 固定任一非负窗后对另一窗是半范数，由[四腿正性](../summable/average.md#两对变量的正性)。以下延伸[双臂一访](relative.md)的两次交错，和[余图横色矩](../summable/marked.md)的区别在于新增桥的两根腿可以相隔很远，只需三组异窗亏损。

## 原来只有一种反端

给 $k\ge1$ 个起窗 $f_j$，写
$$
        H=\prod_{j=1}^k z_{f_j},\qquad
        A(W)=\frac1{k!}\langle H\bar z_W^k\rangle>0,\qquad
        \lambda_P=\partial_P\log A(W).
$$
读完 $k$ 条 $f_j\to W$ 的指定桥，按总质量 $A(W)$ 归一，记 $\mathbb E_*$。若 $q$ 是剩余平方半径表，则 $V_q$ 用余图的真实半径。取任意另外两枚窗 $P,U$，有
$$
 \boxed{\quad
    |\mathbb E_* V_q(P,U)-V(P,U)|
      \le C_k\big[\sigma(P,U)+\lambda_P\sigma(W,U)
                                       +\lambda_U\sigma(W,P)\big].
           \quad}                                                   \tag{1}
$$
右侧不含 $A(W)^{-1}$ 的额外损失，也不需要对任一窗的自配作估计。$\lambda_P$ 是全体 $k$ 根的对数导数。$P=U$ 时仍可用[全部横色系数](../summable/marked.md#任意多枚旧标记)，$U=W$ 时可直接用[一枚额外同号腿](../replica/coefficient.md#一个带号方向)。

## 两种反端以及任意多条新增桥

取 $0\le j\le k$。在 $f_1,\ldots,f_k$ 和 $j$ 枚 $P$、$k-j$ 枚 $U$ 间，取各个编号双射的指定桥表，按算术平均合并未归一测度。再另加 $n$ 条有编号的 $P\to U$ 桥，不把这些桥的端和原有 $k$ 条混配。只除一次真空配分，记总质量为 $M_{j,n}$，特别
$$
      M_{j,0}=\frac1{k!}\langle H\bar z_P^j\bar z_U^{k-j}\rangle ,
          \qquad
      m_n=\frac1{n!}\langle z_P^n\bar z_U^n\rangle,\quad m_0=1 .
$$
对每个整数 $n\ge1$ 有
$$
   \boxed{\quad
       |M_{j,n}-M_{j,0}m_n|
                  \le C_k n\,\sigma(P,U)\,M_{j,0}m_{n-1}.
        \quad}                                                      \tag{2}
$$
若 $j=0,k$ 可将左侧的差取成 $M_{j,0}m_n-M_{j,n}\ge0$。这里的 $C_k$ 可取 $C^k$，不依赖 $n$。此外
$$
         V(P,U)-\sqrt{n-1}\,\sigma(P,U)
             \le \frac{m_n}{m_{n-1}}\le V(P,U)                       \tag{3}
$$
于分母非零时成立。因此在 $V(P,U)>0,\ n\,\sigma(P,U)\ll V(P,U)$ 下，(2) 是以 $M_{j,0}m_n$ 为单位的相对估计。

## 一份不必先抽系数的式子

令 $F,G$ 为非负窗。写
$$
 A(F+G)=\sum_{j=0}^k\binom{k}j M_{j,0}(F,G),\qquad
 B_n(F,G)=\sum_{j=0}^k\binom{k}j M_{j,n}(F,G),
$$
其中 $M_{j,n}(F,G),m_n(F,G)$ 的定义将上节的 $P,U$ 换成 $F,G$。则
$$
  \boxed{\quad
     0\le A(F+G)m_n(F,G)-B_n(F,G)
           \le n\sqrt{k}\,\sigma(F,G)\,A(F+G)m_{n-1}(F,G).
        \quad}                                                      \tag{4}
$$

先假定图连通且各窗非零。以 $H_l$ 表 $H$ 的前 $l$ 枚之积，用
$$
     \omega=e_1+\mathrm i e_3,\quad \omega'=e_1-\mathrm i e_3,\quad
     Z=\omega\cdot s_F+\omega'\cdot s_G,\quad
     D_l(v)=\langle H_l e^{vZ}\rangle .
$$
按平面总荷和[锥方向的偏导交错](../summable/marked.md#一根实参数上的交错)，在同一份实稳定逼近上，$D_l$ 从 $v^l$ 开始，除去 $v^l$ 和首系数后写作 $\prod_i(1+\lambda_{l,i}v^2)$。这些参数非负、降序，缺位补零，满足
$$
       \lambda_{0,i+k}\le\lambda_{k,i}\le\lambda_{0,i}.
$$
确实每加一枚固定腿只把原点重数加一，逼近上这一点由 $z$ 方向自乘为零及首项收敛保证。取实稳定变量时把 $v$ 换为 $-\mathrm i v$，最后换回。记 $e_n$ 为初等对称函数。逐项替换各参数，有
$$
    0\le e_n(\lambda_0)-e_n(\lambda_k)
        \le e_{n-1}(\lambda_0)\sum_i(\lambda_{0,i}-\lambda_{k,i})
        \le e_{n-1}(\lambda_0)\sqrt{k\sum_i\lambda_{0,i}^2}.
$$
第一行参数的平方和在去掉逼近后是 $\sigma(F,G)^2$，而 $e_n(\lambda_0)$ 趋于 $m_n(F,G)/n!$，同[双臂一访 (2)](relative.md#任意有限图上的相对误差)。

核对最后一行各项。每根固定腿必须接向一枚 $F$ 或 $G$，颜色权均为 $1/2$。其它磁腿在各自同种内不能互接，$F$ 接 $G$ 的颜色权为一。因此有
$$
          [v^{k+2n}]D_k(v)=\frac{2^{-k}}{n!}B_n(F,G).
$$
若 $j$ 根原标签接 $F$，两类窗标签分别有 $j+n,k-j+n$ 枚。先在各自的标签中选出 $n$ 枚互接，有 $n!$ 种接法，其余 $k$ 枚和原表作 $k!$ 种双射。除以 $(j+n)!(k-j+n)!$ 即余 $\binom{k}j/n!$。取 $n=0$ 得首系数 $2^{-k} A(F+G)$。这就给出 (4)，连续性允许撤去正性及连通假设。

式 (3) 直接在首行看。对每个大小为 $n-1$ 的取指标项，添一枚新指标所得权重比的总和介于 $\sum_i\lambda_{0,i}-\sqrt{(n-1)\sum_i\lambda_{0,i}^2}$ 和 $\sum_i\lambda_{0,i}$ 之间。每个 $n$ 指标项被算了 $n$ 次。求和并传极限得证。

## 抽取两种反端的份数

在 (4) 中用 $F=xP,G=yU$，$x,y>0$，再除掉 $(xy)^n$。于是
$$
 \begin{aligned}
    D(x,y)&=\sum_{l=0}^k \binom kl
              (M_{l,0}m_n-M_{l,n})x^l y^{k-l},\\
    0&\le D(x,y)\le n\sqrt{k}\,\sigma(P,U)m_{n-1} A(xP+yU).
 \end{aligned}                                                      \tag{5}
$$
取一个变量为零就给 $j=0,k$ 的结论。一般情形先取所有 $M_{l,0}>0$。由于 $A(xP+yU)$ 是[固定标签后两源的实稳定式](../replica/ward.md#固定图上一个相对估计)，关于 $x$ 在 $y=1$ 时只有负实根。故 $M_{l,0}$ 对 $l$ 对数凹，即初等对称多项式的 Newton 不等式。于是可取 $r>0$ 满足
$$
                    M_{l,0}r^l\le M_{j,0}r^j
                                \qquad(0\le l\le k),
$$
例如内指标可取 $r=M_{j-1,0}/M_{j,0}$。在 $x=rt,\ y=1-t,\ 0\le t\le1$ 时，(5) 的最后一项除掉 $A$ 的系数记为 $L$，则
$$
                    0\le D(rt,1-t)\le L M_{j,0}r^j .
$$
由 $[0,1]$ 上次数 $k$ 的 Chebyshev 展开，左边关于 $t$ 的每个幂系数模至多是右边的 $C^k$ 倍。确实 $T_l(2t-1)$ 的系数绝对和由三项递推至多是 $C^l$。再用
$t^l=t^l(t+1-t)^{k-l}$，改回 $\binom{k}l t^l(1-t)^{k-l}$ 基底的系数至多再乘 $k+1$。取第 $j$ 项并除去 $r^j$ 即 (2)。零值由非零窗、连通图逼近即可。

## 三种异窗的指定接法

下面单用 (4) 的 $n=1$。写
$$
       \mathcal D(F,G)=A(F+G)V(F,G)-B_1(F,G).
$$
它关于 $F,G$ 合计 $k+2$ 次，有
$$
                0\le\mathcal D(F,G)
                       \le\sqrt k\,\sigma(F,G) A(F+G).             \tag{6}
$$
对给定 $W,P,U$，$\mathcal D$ 有三种直接相关的配对差。第一种
$$
                 D_0=A(W)\big(V(P,U)-\mathbb E_* V_q(P,U)\big)
$$
让原来的 $k$ 条桥全到 $W$，另加 $P\to U$。另外两种写成
$$
 \begin{aligned}
       D_1 &= \left.\partial_t\right|_{t=0}
          \left[A(W+tP)V(W,U)-B_1^{W+tP}(W,U)\right],\\
       D_2 &= \left.\partial_t\right|_{t=0}
          \left[A(W+tU)V(W,P)-B_1^{W+tU}(W,P)\right].
 \end{aligned}
$$
这里 $B_1^{L}(F,G)$ 专指旧表全到 $L$ 时另加 $F\to G$ 的共同质量，所以 $B_1(F,G)=B_1^{F+G}(F,G)$。上式的微分只把**旧表**中的一枚 $W$ 改成 $P$ 或 $U$，对所有 $k$ 个选择求和。

对如下三个非负窗对，$y,z\ge0$，分别取 (6) 中的 $yz$ 系数，
$$
 \begin{array}{c|c}
    (F,G) & [yz]\,\mathcal D(F,G)\\ \hline
    (W+yP,zU)&D_0+D_1\\
    (W+zU,yP)&D_0+D_2\\
    (W,yP+zU)&D_1+D_2 .
 \end{array}
$$
这只是按新增桥是否有一枚端在 $W$ 分类。三行中两项相加减第三项可单独恢复 $2D_0$。抽系数时未对 $\mathcal D$ 作逐项符号假设。

取 $a,b>0$，$a\lambda_P,b\lambda_U\le1$，在 $[0,a]\times[0,b]$ 上有
$$
          A(F+G)=A(W+yP+zU)
                         \le A(W)\exp(y\lambda_P+z\lambda_U).
$$
由[旧表的实根式](../replica/ward.md#固定图上一个相对估计)，只要沿 $yP+zU$ 一个非负方向取对数凹即可。又三行都满足
$$
           \sigma(F,G)\le b\,\sigma(W,U)+a\,\sigma(W,P)
                                                   +ab\,\sigma(P,U).
$$
在上述矩形中对 (6) 作固定次数插值，$yz$ 系数模至多为右端上界的 $C_k/(ab)$ 倍。因此
$$
      |D_0|\le C_k A(W)
         \big[\sigma(P,U)+a^{-1}\sigma(W,U)+b^{-1}\sigma(W,P)\big].
$$
取 $a^{-1}=\lambda_P,\ b^{-1}=\lambda_U$，零值用极限，证明 (1)。

## 同一点的多条实际时间

令 $\Pi_l$ 是 $l$ 条指定 $P\to U$ 臂的未归一测度。任取格点 $i$ 和正整数 $h,n$，置
$$
                     L_h=\prod_{a=1}^h T_i^a .
$$
则
$$
      \boxed{\quad
         \left|\int L_h\,d\Pi_{h+n}
                         -m_n\int L_h\,d\Pi_h\right|
             \le C^h n\,\sigma(P,U)m_{n-1}\int L_h\,d\Pi_h .
             \quad}                                                 \tag{7}
$$
事实上在前 $h$ 根各切一次实际时间，得到 $h$ 条 $i\to P$ 和 $h$ 条 $i\to U$，后 $n$ 根不动。切口均在不同的编号臂，故在同点也直接按[实际切口](../traceaxis/active.md#普通链的绝对时间)拆分各次停留的 Lebesgue 元。合并余量不变。各起窗都是 $\delta_i$，在原表内部取双射平均与固定双射质量相同。于是
$$
        \int L_h\,d\Pi_{h+n}=M_{h,n},
        \qquad
        \int L_h\,d\Pi_h=\frac{\langle z_i^{2h}
                                     \bar z_P^h\bar z_U^h\rangle}{(2h)!}
$$
均取 $k=2h$。代入 (2) 即得。这里的误差是相对原共同时间乘积的，即使该共同时间的积分远小于单独各臂时间积分的乘积仍适用。

(1)、(2)、(7) 都是固定次数的全图读数，可在固定窗与点后传到周期热力学极限。特别 (1) 比较的是平均条件质量与原质量的差。还未将绝对值移到旧表的平均内部。
