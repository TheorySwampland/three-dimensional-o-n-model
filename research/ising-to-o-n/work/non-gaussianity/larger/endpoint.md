# 用一个同点二荷和终窗的交换控制弱端二访

**有限图推导，待复核。** 固定任意有限整数 $N\ge2$。取有限零场铁磁球面图，各点允许不同的确定半径。沿用[一访更新](../arrival/subset.md#结论)的 $G(i,j)=\langle z_i\bar z_j\rangle,\ P_i(k)=G(i,k),\ \|k\|^2=G(k,k)$ 与
$$
 \begin{gathered}
    B_i(w,p)=\tfrac12\langle \bar z_i^2 z_w z_p\rangle,\qquad
    B_v(w,p)=\sum_i v_i B_i(w,p),\\
    K_{ij}=\langle\bar z_i^2 z_j^2\rangle,\quad
    Q_v=\sum_i v_i z_i^2,\qquad K(v)=\langle|Q_v|^2\rangle,\qquad
    C_{ij}(w,p)=\langle z_w\bar z_p\bar z_i^2 z_j^2\rangle.
 \end{gathered}
$$
所有窗和速率均非负。本文直接在初图估计，不需要删圈后的逐点比较。

## 一次交换

对所有 $i,j,w,p$ 有
$$
   \boxed{\begin{aligned}
    P_i(p) C_{ij}(w,p)\ \lesssim\
       & B_j(i,p)B_i(w,p)+G(w,i)C_{ij}(p,p)\\
       &+K_{ij}\,[G(w,i)\|p\|^2+G(w,p)P_i(p)] .
   \end{aligned}}                                                  \tag{1}
$$
常数为绝对常数。用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)，两表分别取 $C_{ij}(w,p)$ 的六枚标签、$z_p\bar z_i$，固定共同背景一枚 $\bar z_i$。指定第一表的 $z_w$。交换只余三项。

* 另一枚 $\bar z_i$ 与 $z_w$ 一同移到第二表，给 $4 B_j(i,p) B_i(w,p)$。
* 第二表的 $z_p$ 与 $z_w$ 互换，给 $C_{ij}(p,p)G(w,i)$。
* 第一表的 $\bar z_p$ 与 $z_w$ 一同移到第二表，给 $K_{ij}\langle z_w z_p\bar z_p\bar z_i\rangle$。对末项四腿再与空表交换，即有 (1)。

可先对单点标签使用平方后的交换，再将各标签按非负窗加权。共同背景始终只是一枚指定单点标签。所有下标均可重合。

按[真实时间切口](../traceaxis/active.md#普通链的绝对时间)及正配对，任意速率 $u$ 都满足
$$
     \int T^\gamma(u)^2\,d\mu_{w,p}(\gamma)
                       \le C\sum_{ij}u_i u_j C_{ij}(w,p).          \tag{2}
$$
只须在右边保留 $w$ 连到 $i$、$i$ 连到 $j$、$j$ 连到 $p$ 的三段指定桥，再乘回两种切口次序。同点也按两次停留的真实时间积分。

## 只用承受二荷的一个六腿矩

设 $\|F\|=1$，$b_i=B_i(F,F)$，$g_i=v_i b_i/P_i(F)$，零分母处取零。假设
$$
             K(v)+\langle |Q_v|^2 |z_g|^2\rangle\le C_0 .         \tag{3}
$$
给定 $\eta>0$、任意格点集 $D$。存在 $D_0\subset D$ 使 $\|g\mathbf1_{D\setminus D_0}\|\le\eta$，且可作如下统一比较。

任取 $a>0$ 与 $S\subset D_0$。若 $p=g\mathbf1_S,\ u=v\mathbf1_S$ 满足
$$
                   v_i B_i(p,p)\ge a p_i P_i(g)\quad(i\in S),
                                                                    \tag{4}
$$
则有 $c>0$ 仅依赖 $C_0,\eta,a,N$，使所有非负端 $w$ 同时有
$$
     \boxed{\qquad\mu_{w,p}\{T^\gamma(u)\ge c\}\ge c G(w,p).\qquad} \tag{5}
$$
这一步不要求任何磁窗高斯，亦不用普通二点的加权平方和。

取充分大的 $M$，在 $D$ 中保留 $g_i>0$ 且同时满足
$$
 \begin{aligned}
        P_i(g)&\ge P_i(F)/M,& B_i(F,g)&\le M b_i,\\
        B_v(i,g)&\le M P_i(F),&
        \sum_j v_j\big[K_{ij}+C_{ij}(g,g)\big]&\le M b_i
 \end{aligned}                                                     \tag{6}
$$
的位置为 $D_0$。确实由[映射估计](../arrival/subset.md#映射和一个小重叠估计)，$\|g\|, B_v(F,g),B_v(g,g)$ 一致有界。第一项不满足的集合 $I$ 有
$\|g_I\|^2\le G(g_I,g)\le G(g,F)/M$，这里 $g_I=g\mathbf1_I$。后三项中任一项不满足的集合 $I$ 分别满足
$$
      G(g_I,F)=\sum_{i\in I}v_i b_i
          \le M^{-1}\max\{B_v(F,g), B_v(g,g), C_0\}.
$$
用所引映射估计 (3)、(4) 得 $\|g_I\|^{4/3}\lesssim\sqrt{K(v)}G(g_I,F)^{1/3}$，故可将总损失控制在 $\eta$。

固定满足 (4) 的 $S$。对 $i\in S$，[一访矩阵在核上的符号](../traceaxis/active.md#一访的矩阵)给
$$
    2 M b_i P_i(p)\ge 2B_i(F,p)P_i(p)
            \ge B_i(p,p)P_i(F)\ge a b_i P_i(g).
$$
故 $P_i(p)\ge a P_i(F)/(2M^2)$。将 (1) 除以 $P_i(p)$，乘以 $u_i u_j$ 求和，依次用 (6) 与 $p\le g$，由 (2) 得
$$
 \begin{aligned}
     \int T^\gamma(u)^2\,d\mu_{w,p}
       &\lesssim_{C_0,M,a}
         B_u(w,p)+\sum_{i\in S}v_iG(w,i)\frac{b_i}{P_i(F)}
                                        +K(u)G(w,p)\\
       &\lesssim_{C_0,M,a} B_u(w,p)+G(w,p).
 \end{aligned}
$$
其中第一项按 $j$ 求和得 $B_u(i,p)\le B_v(i,g)$，第二项中和式本身等于 $G(w,p)$。另一方面，由 (4) 及同一个核上符号，
$$
      \int T^\gamma(u)\,d\mu_{w,p}=B_u(w,p)
                         \ge(a/2)G(w,p).
$$
在 $T^\gamma(u)\ge a/4$ 的部分保留至少一半一阶矩，再用 Cauchy 即得 (5)。

若已有[预留分母](../arrival/damped.md#在逐点下界中预留分母)的选窗结论，则先作 (6) 再对 $D_0$ 选窗，每步只用一半误差，即得同一终窗与计时位置上的概率下界。(3) 可由 $Q_v$ 一致的 $2+\delta$ 次矩代替，$\delta>0$ 任意固定，因 $\|g\|$ 有界，磁窗各阶矩有界。单用初图 $K(v)$ 未在此得到 (3)，也尚需在此条件下建立 (4)。
