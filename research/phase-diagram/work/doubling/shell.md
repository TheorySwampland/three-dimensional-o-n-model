# 零场记录上降低冻结逆温的两种截断

研究推导，待复核。三维最近邻，$N\ge2$，原逆温 $\theta>0$，$\pi$ 为零场偶周期立方盒局部极限。仅在平移不变类中使用[球面分类](../../../ising-to-o-n/work/continuity/sphere.md)。记
$$
         G(x)=\pi(S_0\cdot S_x),\qquad X_R=\sum_{x\in Q_R}G(x).
$$
在 $\pi$ 下按[逐列分部](column.md)取 $a=1,2$ 且 $a<N$ 的隐子空间，$r_i$ 为隐半径。以 $0<\delta<\theta$，在该表上取边强 $(\theta-\delta) r_i r_j$ 的自由单位符号或圆周全格二点 $G^r_\delta(i,j)$。写
$$
           \mathcal K_\delta(x)=\frac1a\pi[r_0 r_x G^r_\delta(0,x)],
       \qquad \Xi_\delta=\sum_x \mathcal K_\delta(x).
$$
这是单轴归一的磁化率，记录没有按重抽的配分改权。

## 结论

取 $\theta\in\mathcal D_N$。对每个上述 $a$，有
$$
   \boxed{\begin{aligned}
            \Xi_\delta &\gtrsim
                      \delta^{-1/2}\log(1/\delta)^{3/8},\\
            \limsup_{\delta\downarrow0}\frac{\log\Xi_\delta}{\log(1/\delta)}
                      &\ \ge\ \sqrt3-1 .
          \end{aligned}}                                              \tag{1}
$$
若 $N-a\le2$，或原温度已有序，另有
$$
 \begin{aligned}
        \Xi_\delta&\ge 1/(6\delta) &&(N-a\le2),\\
        \Xi_\delta&\gtrsim m_*(\theta)/\delta &&(m_*(\theta)>0).
 \end{aligned}                                                        \tag{2}
$$
这里不要求 $\Xi_\delta$ 有限。若 $m_*(\theta)=0$，更精确地写
$$
        p=\limsup_{R\to\infty}\frac{\log X_R}{\log R}\in[1,2].
$$
则 (1) 第二行的右端可换成
$$
        \boxed{\quad
          \max\left\{\frac{2p}{3+p},\
                     \min\left(1,\frac{p(4-2p)}{3-p}\right)\right\}.
                    \quad}                                           \tag{3}
$$
$p=2$ 时只需第一项。$X_R\gtrsim R$ 用[切面下界](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，$X_R\lesssim R^2$ 用[无磁化时的红外界](../../../ising-to-o-n/work/continuity/endpoint.md)。原二点不可和由[周期切面判据](../../../ising-to-o-n/work/continuity/cut.md#切面)与 $\theta\in\mathcal D_N$ 得到。

## 截断测试

对任意有限盒 $F$ 及任意含它的立方盒 $D$，在包含 $D$ 及其邻域的更大偶周期上应用[逐列分部 (1)](column.md#任意一列都可单独取测试)。原边强 $J$ 为 $\theta$，比较边强 $B$ 只在 $D$ 内边取 $\theta-\delta$，其余为零。令 $K^B$ 为对应隐轴二点，取 $j\in F$，以可见轴的
$$
                     T=\sum_{k\in F} x_k
$$
作测试 $A=\phi(T)$，其中 $\phi$ 是非减奇函数，$0\le\phi'\le1$。给定所有坐标绝对值后，$X$ 符号为零场铁磁 Ising，故 $x_i\phi(T)$ 在此条件下期望非负。这允许舍去 (1) 中的负项。令 $\partial D$ 为内点边界。先固定两个盒，送周期边长到无穷，得到
$$
    \pi[x_j\phi(T)]\le
           \pi\sum_{k\in F}K^B_{kj}
           +6\|\phi\|_\infty\left(
                \delta\sum_{i\in D}\mathcal K_\delta(i-j)
                  +\theta\sum_{i\in\partial D}\mathcal K_\delta(i-j)\right).
                                                                     \tag{4}
$$
这里每个 $K^B$ 在 $D$ 内只读有限记录，若 $i\notin D$ 则 $K^B_{ij}=0$。上界用了自由隐图随增大区域而不减。因此没有将整个大周期上重抽的行和直接换成全格行和。

可设 $\Xi_\delta<\infty$，故对固定 $F$ 送 $D$ 到无穷时末项消失。记 $V_F=\pi T^2$，将 $\phi$ 取为在 $\pm 3\sqrt{V_F}$ 处截断的恒等函数，可由光滑函数逼近。由[同轴四阶矩](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较) $\pi T^4\le3V_F^2$，故 $\pi[T\phi(T)]\ge2V_F/3$。对 (4) 求和即得
$$
            V_F\le C|F|\Xi_\delta(1+\delta\sqrt{V_F}).
$$
取 $F=Q_L$。由二点非负及[轴值平均](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，有 $V_F\asymp L^3 X_L$。确实每个位移在 $Q_L$ 内都有至少 $(L+1)^3$ 个有序点对，反向用 $X_{2L}\lesssim X_L$ 即可。于是
$$
         \boxed{\qquad
        \Xi_\delta \gtrsim
                   \frac{X_L}{1+\delta\sqrt{L^3 X_L}}\qquad (L\ge1).
              \qquad}                                                \tag{5}
$$
当 $N-a\le2$，还可直接用[逐项比较 (4)](column.md#没有外场时的核)。固定 $j,k$ 先送周期，再送 $D$ 到无穷，边界和仍由 $\Xi_\delta<\infty$ 控制。写 $K(x)=G(x)/N$，$A$ 是格邻接阵，得
$$
                        K\le\mathcal K_\delta+\delta\mathcal K_\delta A K .
$$
若 $6\delta\Xi_\delta<1$，迭代后余项由 $K\le1$ 一致趋零，主项可和，矛盾。这证明 (2) 第一行。第二行在 (5) 用 $X_L\gtrsim m_*(\theta)^2L^3$ 再送 $L$ 到无穷即可，因右边随 $X_L$ 不减。

当 $N\ge3$，由[全尺度下界 (2)](../disorder/gap.md)有 $X_L\gtrsim L\sqrt{\log L}$。在 (5) 取 $L$ 为 $\delta^{-1/2}\log(1/\delta)^{-1/8}$ 的整数部分，得到 (1) 第一行。$N=2$ 已由 (2) 覆盖。又当 $m_*=0$，沿达到 $p$ 的子列取 $\delta=(L^3 X_L)^{-1/2}$，给出 (3) 中的第一项。

## 截断隐图

这次取 $D=Q_R,\ R\ge 8L,\ F=Q_L$，保留外边界代价，测试 $\phi(T)=T$。有
$$
 \boxed{\quad
   X_L\lesssim\Xi_\delta+
       \delta\left(X_L^2+
            L^3\sum_{s=2^j L,\ L\le s\le R}\frac{X_s^2}{s^3}\right)
            +\frac{L^3 X_R^2}{R^4}.
        \quad}                                                       \tag{6}
$$
下文给 $N\ge3$ 的证明，这也是 (3) 尚需的情形。

在有限周期上，$j,k\in F$，先用给定绝对值后的 $X$ 符号二点非负及 $K^B\le K^J$，再用[三标记比较 (2)](../thermal/contact.md#结论)，得到
$$
 \begin{aligned}
  0\le\mu[K^B_{ij}x_l x_k]
     &\le\mu[Y_jY_i x_l x_k]\\
     &\le \tfrac2{N^2}\big(
         G_{\rm per}(j-i)G_{\rm per}(l-k)
              +G_{\rm per}(j-l)G_{\rm per}(i-k)\big).
 \end{aligned}                                                       \tag{7}
$$
具体地，只在 $k$ 加正场，在所引式令标记 $a=j$，另两点依次取 $i,l$。其中 $U,V$ 非负，$R_{il}\le1$，故 $U\le2(m_lK_{ji}+m_iK_{jl})$。两侧除场强后送至零即为 (7)。选取标记的位置使右边两个乘积都把 $j,k$ 各连向 $i,l$ 中的一处。此处 $G_{\rm per}$ 为原有限周期的点积。

现在固定 $L,R$，对逐列分部中保留的 $J-B$ 项逐项用 (7)，再送周期边长到无穷。内部边 $il$ 的系数是 $\delta$，跨边是 $\theta$，且 $i$ 总在 $D$ 内。每条边对 $j,k\in F$ 求和再除以 $|F|$ 后，两个乘积之和至多为
$$
             C |F|^{-1}\left(\sum_{j\in F} G(j-i)\right)
                         \left(\sum_{k\in F} G(k-l)\right).
$$
若 $|i|_\infty\le 4L$，两括号都至多 $C X_L$。其余位置按二进环带 $|i|_\infty\asymp s$ 求和，每括号至多 $C L^3 X_s/s^3$，仍用轴值平均。每带有 $O(s^3)$ 条边，最外面的跨边单独只计 $O(R^2)$ 条。这就给出 (6)。

## 两个幂的衔接

设 $1\le p<2$，沿 $L$ 的一个子列有 $X_L=L^{p+o(1)}$，且 $X_s\le s^{p+o(1)}$ 对一切 $s\ge L$ 一致。记
$$
     q_*=\frac{3-p}{4-2p},\qquad
     q>q_*,\qquad R=\lceil L^q\rceil ,
$$
于是 $q>1$，(6) 的末项为 $o(X_L)$。括号内的量至多
$$
           L^{\max\{2p,\,3+q(2p-3)\}+o(1)} .
$$
取 $\delta=L^{-b}$，其中 $b>\max\{p,\,3-p+q(2p-3)\}$，则 (6) 给 $\Xi_\delta\gtrsim X_L$。先让 $b$ 降到门槛，再令 $q\downarrow q_*$，用 $3-p+q_*(2p-3)=q_*$，即得 (3) 第二项。两个下界在 $p=\sqrt3$ 处相交，取较大者至少为 $\sqrt3-1$。

这里用原模型的零场盒涨落控制同一张表上重抽图的响应。没有假定实际温度变化时振幅表的随机序，也没有把 $\Xi_\delta$ 换成原模型在 $\theta-\delta$ 的磁化率。
