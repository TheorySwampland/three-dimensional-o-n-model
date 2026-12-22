# 多条同端桥可逐条提取有限次时间

**研究推导，待复核。** 取[经验核](empirical.md)的 W、可积纪录和牛顿平台。以下有限阶计算可先在任意固定实纵场 $X_b$ 进行，不限场窗符号。零场用 $d=N$ 根颜色，有纵场用 $d=N-1$ 根横色。端窗 $l$ 非负光滑紧支，读 $k$ 条同端 $l,l$ 普通桥，未归一的联合测度记为 $\Pi_k$。取实光滑紧支 $v$，第 $j$ 条桥的实际占用积分为 $L_j(v)$。

## 每条都能用全部 $d$ 个特征值

任意 $k$，给定 $0\le r_j\le d-1$，有
$$
    \boxed{\quad
       \lim_R\int\prod_{j=1}^k L_j(v)^{r_j}\,d\Pi_k
        =\prod_{j=1}^k r_j!\,\alpha^{r_j}
                               \langle l,G(vG)^{r_j}l\rangle .
      \quad}                                                         \tag{1}
$$
可在格距后让场窗变化，右边始终相同。这里只用所有桥共用的 $v$；取幂次数可以不同，总阶不受 $d$ 限制。

取 $d$ 个互异实数 $\lambda_i$，和为零。令 $T$ 在可用颜色上是以这些数为特征值的对角阵，纵轴若有则取零。任意为每条路选一个编号 $i_j$，令 $n_i=\#\{j:i_j=i\}$。根据[带源配对](../polar/matrix.md)，按形式变量 $u$ 逐阶有
$$
 \frac{\langle \prod_i Y_i(l)^{2n_i} e^{u D_T(v)}\rangle_b}
                    {\prod_i(2n_i-1)!!}
   =\int M_q(u)\prod_{j=1}^k e^{u\lambda_{i_j} L_j(v)}\,d\Pi_k ,
                  \qquad M_q(u)=\langle e^{uD_T(v)}\rangle_{q,b}.
                                                                    \tag{2}
$$
所有同色磁端的空间窗相同，只有同色内部的配对。每个配对都给右边同一个式子，$q$ 同时扣除全部路的时间，且 $M_q$ 不记各路所给的色号。$(-1)!!=1$。

对每条路选实系数 $c_{j,i}$ 使 $\sum_i c_{j,i}\lambda_i^s$ 在 $0\le s<r_j$ 为零，在 $s=r_j$ 为一。将 (2) 乘 $\prod_j c_{j,i_j}$ 再对每个 $i_j$ 独立求和。取总次数 $\sum_j r_j$，每条路必须恰好读 $r_j$ 枚时间，不留余图标记。另一边按[全色磁链](../polar/all.md#恢复全部含磁腿的词)取格距极限，给出
$$
        M(u)\prod_{j=1}^k\sum_{s\ge0}
          u^s\lambda_{i_j}^s\alpha^s
                         \langle l,G(vG)^s l\rangle
$$
的相应系数。$M$ 为真空矩级数，使用相同的系数选择后也只取常数。比较即得 (1)。只在固定总阶取限，不要求纯张量有指数矩。

## 留侧经验核的上界

采用[单侧的纵场](sweep.md)，$l$ 受控。现在 $d=N-1$，$v\ge0$ 支于对侧 $U$，$\Lambda$ 是[经验均值](empirical.md#无条件的经验界)中 $l=w$ 的极限。对任一在 $[0,\infty)$ 非负、$P(0)=1$、次数至多 $N-2$ 的实多项式，令 $\mathbb B_{ll}$ 表未归一的[参考桥](../polar/jordan.md#参考段及其相互奇异)。则
$$
        \boxed{\qquad \Lambda\le\int P(L(v))\,d\mathbb B_{ll}
                                            \quad\text{几乎处处}. \qquad} \tag{3}
$$
确实 $k$ 条都留侧时 $\prod_j P(L_j(v))=1$，其它路径表也非负。用 (1) 后取 $k$ 次根即证。和经验核的 (3) 一样，(3) 的右边还可在给定任意固定额外桥的末图上作 $A^q(l,l)$ 的上界，按正部积分趋零解释。

例如 $N\ge4$ 时取 $P(x)=(1-cx)^2$ 并优化 $c$。设 $l$ 非零，$p_l=G*l$。得到
$$
  \Lambda\le G(l,l)-
          \frac{\left(\int v p_l^2\right)^2}
               {2\langle v p_l,G(v p_l)\rangle}.
$$
取 $v p_l$ 在 $U$ 内逼近 $l$ 的面扫掠电荷 $\sigma_l$ 于能量范数即可，$\sigma_l$ 的势在 $U$ 等于 $p_l$。具体可将光滑紧支近似向 $U$ 内平移，再除以正的 $p_l$。故
$$
           \boxed{\quad
              \Lambda\le G_D(l,l)+\tfrac12 G(l,\theta l).
                  \quad}                                             \tag{4}
$$
这里的估计在随机经验核上成立，超过原图一次、二次占用给出的概率界。一般 $N=3$ 有场时，(1) 的直接使用只有一次，不主张此时已有 (4)。
