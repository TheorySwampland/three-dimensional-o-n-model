# 随机保留表上双抽样检验的集中

采用[正幂剂量比较](power.md)的三维临界自由 XY 及非零全格距磁极限假设。令 $M$ 独立保留交错符号，概率 $p=1-\exp(-\pi^2 t/(8c_a))$。给定 $M$，再按所见符号的真实边缘平均后验独立双抽样，记所得律为 $Q_M$。以下为研究推导，待复核。

## 掩膜方差

对任意预定的两份完整配置检验 $|h(x,y)|\le1$，有
$$
     \boxed{\quad
      \operatorname{Var}_M Q_M(h)
           \le C p L^{3/2}(1+t)^{2\rho}.
            \quad}                                                   \tag{1}
$$
$\rho$ 取自[重叠指数矩](lower.md#两个完整样本的密度)。特别地，对某些 $\xi,\eta>0$，
$$
      \sup_{1\le t\le L^\xi}\sup_{|h|\le1}
               \mathbb E_M |Q_M(h)-Q_{G_t}(h)|^2\le C L^{-\eta}.     \tag{2}
$$
第二式由第一式、$L^{3/2}/c_a=L^{2\Delta-3/2+o(1)}$ 和[平均掩膜比较 (1)](power.md#结论)得到。检验可随剂量和格距变化，须在抽取掩膜前给出。

对任意逐点范数至多一的 Hilbert 空间值函数 $F$，取 $h(x,y)=\langle F(x),F(y)\rangle$，得同剂量下的均方风险差集中。特别包括[删点能量](energy.md)里以独立边缘为底的平方根密度。这里不要求固定掩膜下两份完整的后验双抽样律与高斯双抽样律接近。若看到掩膜后再选检验，可以检查已读位是否在两份重抽样中处处相同。

## 证明

设 $Z$ 是给定 $M$ 时的原始真号表，$\nu$ 是给定 $M,Z$ 后的真配置律。记 $m_i=\nu R_i$。由独立保留变量的方差张量化，
$$
       \operatorname{Var}_M Q_M(h)
            \le p\sum_i\mathbb E_M
                  |Q_{M\cup\{i\}}(h)-Q_M(h)|^2 .
$$
这等于把第 $i$ 个保留变量的方差 $p(1-p)$ 乘两取值之差平方，再对其余变量平均后求和。

若 $i\notin M$，由[符号增量 (5)](power.md#三符号更新的分母)，加一位的差是
$$
     \mathbb E_{Z\mid M}
       \frac{\displaystyle\int h(x,y)
                 (R_i(x)-m_i)(R_i(y)-m_i)\,d\nu(x)d\nu(y)}
            {1-m_i^2}.
$$
因为本点未读，给定全部其它真自旋时的单点场模至多 $6\beta_\chi$，故分母有统一正下界。若 $i\in M$，差与上式分子都为零。对 $Z$ 用 Jensen 并利用平方非负去掉分母，得到
$$
 \operatorname{Var}_M Q_M(h)\le C p\,
     \mathbb E_{M,Z}\int h(x_1,x_2)h(x_3,x_4)
         \left[\sum_i\prod_{j=1}^4(R_i(x_j)-m_i)\right]d\nu^4 .
$$
展开方括号，将每个 $m_i$ 单独写为额外一次条件抽样的均值。先对整项取绝对值，再用 $|h|\le1$。每一项所余四个信号都在给定同一报告的四次独立抽样上，故
$$
      \operatorname{Var}_M Q_M(h)
          \le C p\,\mathbb E_{M,Z}\int
                  \left|\sum_i\prod_{j=1}^4 R_i(x_j)\right|d\nu^4 .
$$
按[四重叠 (5)](high.md#三轴与四副本)，右侧绝对值在独立先验下的 $n$ 阶范数至多为 $C n^2 L^{3/2}$。再用[后验副本换测度 (3)](power.md#一后验副本的低阶密度矩)，即得 (1)。独立保留与同一位置按 Poisson 次数重复读真号，均在给定所留点集后给出同一后验。
