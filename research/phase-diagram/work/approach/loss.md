# 按时间间隔的累计数选择距离权

研究推导，待复核。只用[三次标记](triplet.md)、[间隔分割](interval.md)和[远端上盖](extent.md)。在实际三、四分量近临界易面图，不用任何余图单调性或完整盒外预测。下文以 $n,r,m$ 作为壳号时均取二进整数。

## 小指数的代价

在[距离加权式](interval.md)中，对 $0<\alpha\le1/2$ 可以取
$$
                     \boxed{\quad C_\alpha\le e^{C/\alpha} .\quad}  \tag{1}
$$
因此无条件有
$$
              \mathbf E D^2\le C\theta^2 S^2
                                      e^{C\sqrt{\log(2+S)}}.       \tag{2}
$$
更准确地，把 $a$ 取为 $\min(L,C_0 S\log(2+S))$。若在 $1\le r\le a$ 有
$$
           \sum_{|x|\le r}K_{0x}
                 \le C_1 S\,\min(1,(r/t)^\delta),
                \qquad 1\le t\le a,\quad\delta>0 ,
$$
则 (2) 的指数可换成 $C_{1,\delta}\sqrt{\log(2+a/t)}$。实际取 $t=\min(L,\sqrt S)$ 或其固定小倍数、$\delta=3/2$ 已足够推出 (2)，见[红外平方和](extent.md#取消空间尾部的代价)。

## 累计坏对

沿用[三个时刻](interval.md#三个时刻)的记号。对每个壳 $n\ge n_0$ 先保留时间跨度 $j-i\le4 b_n$ 的对及合格中间时刻 $\ge b_n$ 的对。剩余的坏对要么 $j-i\le4a_i(n)$，要么 $j-i\le4a_j(n)$，此处
$$
       a_i(n)=\#\{k\ne i:|v_i-v_k|<n/A\}.
$$
只按一个端点分派。记壳 $n$ 的坏对期望数为 $P_n$。在小壳取零。由于同一对只分到**唯一一个壳**，对每个二进 $N$，
$$
            \sum_{n\le N}P_n \le 16\sum_{m\le N/A} M_m .
$$
确实固定左端 $i$，所有由这个端点支付的时间间隔都不超过 $4a_i(N)$，每个间隔至多一对。右端一样。取 $A$ 为二进整数，按累计数分部即得
$$
               \sum_n n^{-\alpha}P_n
                  \le16 A^{-\alpha}\sum_m m^{-\alpha} M_m .
$$
故 $A$ 可以取为首个不少于 $64^{1/\alpha}$ 的二进整数。这避免对每份近对把所有外层权相加。

## 其余常数

其余部分只需 $C A^C$。列出依赖以说明不会改变允许选取包络的邻域指数。

* $n_0$ 取 $C A R^{100}$ 或其上取整的二进数。小壳的费用只乘 $C A^3$，从每壳优化 $b_n$ 产生的一次项求和至多多乘 $C/\alpha$。
* [三次标记 (2)](triplet.md#已有的局部量)在 $[r/(2A),4r]$ 的比较是至多 $C(1+\log A)$ 批固定倍率壳，原误差 $\sum R^{30}/l$ 在此范围至多 $C A R^{30}/r$。所有小尺度输入只用最小距离超过 $R^{100}$。两次标签交换及有限项算术均值只作固定次数。因此该页 (1) 的常数至多 $C A^C$。
* $\sum r^{-\alpha} U_r$ 的轴点部分至多为 $C A^3 S_\alpha$，按 $r/(16A)$ 换尺度即可。小半径项同阶。轴点到盒和的证明可对 $0\le\alpha\le1/2$ 取同一小平均半径比例。[$Q_n$ 求和](interval.md#求和)的几何级数因 $3/4-\alpha\ge1/4$ 也一致有界。

吸收坏对得 (1)。在 $a$ 的更远处用[尾和](extent.md)。若 $a=L$ 则没有更远处。负次矩由所列尺度条件给
$$
           \sum_x \left(\frac{a}{1+|x|}\right)^\alpha K_{0x}
                        \le C_{1,\delta} S(a/t)^\alpha ,
                       \qquad \alpha\le\min(1/2,\delta/2).
$$
取 $\alpha=\min(1/2,\delta/2,1/\sqrt{\log(2+a/t)})$ 即得所述。这里仍不能取零指数。若用一族无界跨度 $a/t$，没有去掉相应增长因子。
