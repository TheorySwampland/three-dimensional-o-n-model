# 直线极点上任意多枚横坐标的协方差

**有限图推导，待复核。** 在[端点幂的极点](../cascade/extreme.md#结论)上，单点平方的约束推广到任意两点，而且只用来保持一枚 $\chi$ 预测的同一份极点，同时满足任意多个标签的比较。证明只在符号立方的边上作二点混合。

## 结论

沿用所引页中的任一不可再分解的后验 $\pi$。以 $u_i$ 表未读实参数，范围 $[-r_i,r_i]$，取
$$
              z_i=u_i/r_i,\qquad
              c_i=\operatorname{Cov}_\pi(\chi,z_i)>0 .
$$
$\chi$ 为预定的连续实读数，可用[有号二点](signed.md#两种使用方式)。本页实际只用以下性质。

* 在所有未读位置，实参数联合律在区间乘积内部有全支撑，$r_i>0$。
* 允许把 $\pi$ 乘任意有限多个 $1+\lambda z_i,\ |\lambda|\le1$ 并归一。不能把 $\pi$ 非平凡地写成若干这类律的凸组合而使每份 $\chi$ 期望都是 $\pi\chi$。这里同一点可反复乘权，允许因子在端点为零。

这是所引极大分解保留的性质。取 $S$ 为 $k$ 枚不同编号，给每枚编号 $j$ 一个位置 $i_j$，位置任意重复。写
$$
          d_T=\operatorname{Cov}_\pi\left(\chi,
                                    \prod_{j\in T}z_{i_j}\right)
                    \qquad(T\subseteq S).
$$
则 $d_\varnothing=0$，$d_{\{j\}}=c_{i_j}$，且
$$
   \boxed{\qquad
      |d_S|<\sum_{\varnothing\ne T\subsetneq S}|d_T|
                  \qquad(k\ge2).
       \qquad}                                                       \tag{1}
$$
特别对任何两个位置，包括同点，
$$
     |\operatorname{Cov}_\pi(\chi,u_i u_j)|
       <r_j\operatorname{Cov}_\pi(\chi,u_i)
                         +r_i\operatorname{Cov}_\pi(\chi,u_j).
                                                                    \tag{2}
$$
符号的选择只用已有的 $c_i>0$。上述性质与结论对同一份极点同时成立，不为不同标签改变报告。

## 符号立方的边

对每个符号表 $\sigma\in\{-1,1\}^S$，令
$$
        W_\sigma=\prod_{j\in S}(1+\sigma_j z_{i_j}),\quad
        L(\sigma)=\operatorname{Cov}_\pi(\chi,W_\sigma)
                           =\sum_{T\subseteq S}d_T \sigma_T,\quad
             \sigma_T=\prod_{j\in T}\sigma_j .
$$
显然 $\sum_\sigma 2^{-k}W_\sigma=1$。若 $L(\sigma)=0$，则该项的归一律已经保留所需均值。若 $L(\sigma),L(\sigma')$ 异号且两个表只差一枚符号，取使协方差为零的非负混合，混合后的未归一权仍是允许的仿射乘积。因为其余 $k-1$ 项相同，余下一项只是把该处的符号换成 $[-1,1]$ 中的数。$k\ge2$ 时每一份这样的权都不是常数，即使位置有重复也是如此。确实剩下至少一个带端点根的因子，整个多项式在开区间乘积上严格正，在某处边界为零。由全支撑，归一后的概率不等于 $\pi$。

若可以把每个 $|L(\sigma)|$ 分配到相邻且异号的顶点，使每条边两侧拿出的数值绝对值相等，就能把原来的常数分解改为上述边混合分解。具体地，边 $\{\sigma,\sigma'\}$ 得到共同数 $v>0$ 时，使用
$$
           2^{-k}v\left(
              \frac{W_\sigma}{|L(\sigma)|}
                       +\frac{W_{\sigma'}}{|L(\sigma')|}
                         \right).
$$
再保留全部原有零项，所有权相加等于一，故将每份权的质量当作混合系数就与极点矛盾。

现反设 (1) 失败。因右边包含严格正的一次项，$d_S\ne0$。令 $\epsilon=\operatorname{sgn}d_S$。对每个非空真子集 $T$，任选一枚 $j(T)\in T$。取 $b_j\ge0$ 使
$$
          b_j\ge\sum_{T:j(T)=j}|d_T|,
                       \qquad \sum_j b_j=|d_S|.
$$
定义 $j$ 方向边上的数值
$$
          v_j(\sigma)=b_j+
               \epsilon\sum_{T:j(T)=j} d_T\,\sigma_{S\setminus T}.
$$
它非负，且与 $\sigma_j$ 无关，故确实只读一条无向边。又
$$
                L(\sigma)=\epsilon\,\sigma_S\sum_j v_j(\sigma).
$$
任一正值边的两侧符号相反，且顶点绝对值恰好等于相接的这些数之和。这就实现了所需的分配，证明 (1)。

## 线性组合与小指数

令 $a_1=1$ 及
$$
        a_k=\sum_{l=1}^{k-1}\binom{k-1}{l-1}a_l\qquad(k\ge2).
$$
按 (1) 归纳，每枚固定编号出现在 $\binom{k-1}{l-1}$ 个 $l$ 元子集中，故
$$
           |d_S|\le a_k\sum_{j\in S} c_{i_j}.
$$
置 $B=\sum_i b_i z_i$，$L=\sum_i |b_i|$，$M=\sum_i |b_i|c_i$，$b_i$ 可有号。逐项求和得到
$$
 \begin{aligned}
       |\operatorname{Cov}_\pi(\chi,B^k)|
                      &\le k a_k L^{k-1} M ,\\
       \left|\operatorname{Cov}_\pi(\chi,e^{tB})
                      - t\operatorname{Cov}_\pi(\chi,B)\right|
                      &\le |t|M\,\frac{e^{|t|L}-1}{2-e^{|t|L}},
                    \qquad |t|L<\log2 .
 \end{aligned}                                                       \tag{3}
$$
第二式利用递推的指数母函数
$\sum_{k\ge1}a_k x^{k-1}/(k-1)!=1/(2-e^x)$。
特别若 $b_i\ge0$、$L>0$，只要 $0<|t|L<\log(3/2)$，就有
$$
                  t\operatorname{Cov}_\pi(\chi,e^{tB})>0.
$$
故即使 $B$ 用许多未知位置，指数在这个范围仍沿指定预测方向变化。该剂量使用的是归一实参数上全部系数绝对值之和。它没有给出平方和单位下的比较。
