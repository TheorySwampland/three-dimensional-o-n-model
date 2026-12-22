# 每个桥编号都可独立读取至多分量数减一次时间

**研究推导，待复核。** 采用[经验时间矩](../polar/moment.md)的 W、可积二荷纪录和同窗多桥。固定 $3\le N<\infty$，可保留沿第一轴的纵场 $tX_f$，$t\ge0$，$G(f,f)=1$。取任意 $k$ 条编号普通桥及其共同末图，先取热力学和格距极限。$L_i$ 为第 $i$ 条桥在**同一**光滑紧支非负窗 $v$ 上的定标时间，$\mathbb E_{k,t}$ 表任一聚点的期望。记
$$
       a_r=r!\alpha^r\langle f,G(vG)^r f\rangle,\qquad
       B(u)=\sum_{r\ge0}a_r u^r/r!.
$$
这里不要求牛顿核，不需要实剂量的指数矩。

## 每个编号分别限制次数

对任意 $0\le r_i\le N-1$ 有
$$
             \boxed{\qquad
               \mathbb E_{k,t}\prod_{i=1}^k L_i^{r_i}
                                      =\prod_{i=1}^k a_{r_i}.
             \qquad}                                                \tag{1}
$$
总次数可以是 $k(N-1)$，不用拿全部桥共同分配 $N-1$ 枚标签。特别在三分量下，可对任意多个不同编号独立选择零、一、二次。这里 $k$ 是固定数目，不以无穷桥的边缘代替少桥。

取 $N$ 个互异实数 $\theta_1=0,\theta_2,\ldots,\theta_N$，使总和为零。可先取任意互异正数 $\theta_2,\ldots,\theta_{N-1}$，最后一项取它们和的负数。记 $T=\operatorname{diag}\theta$。在末图上取带原纵场的张量 $\widetilde D_T(v)$。令 $\sigma$ 为任意从桥编号到颜色的映射。按[同窗多桥的逐项恒等式](../polar/batch.md#逐项恒等式)及[全色磁链](../polar/all.md#恢复全部含磁腿的词)，有形式级数等式
$$
   \mathbb E_{k,t}\!\left[e^{u\widetilde D_T(v)}
                           \prod_i e^{u\theta_{\sigma(i)}L_i}\right]
                  = M_v(uT)\prod_i B(u\theta_{\sigma(i)}),          \tag{2}
$$
其中 $M_v$ 是原图零场的纯张量矩母级数，**不随 $\sigma$ 改变**。具体地，各横色 $j$ 有 $m_j$ 条桥时在原图同轴插 $2m_j$ 根 $f$ 腿，除以 $(2m_j-1)!!$；第一色的 $m_1$ 条用对纵源平方的一半求 $m_1$ 次导数，最后除原来的场配分。有限图各轴内的开链可交换，指定编号的分色完全保留。第一轴特征值零，求导后极限磁场因子恰好消去，各横色的任一对磁端只能沿本色缩并，得到 (2)。固定阶积分的上界直接用[经验时间矩页的统一矩 (4)](../polar/moment.md#统一的有限矩)，对角无迹 $T$ 可在横色内分解为两轴平方差之和。纵场若为零，求导即在零点取系数。

逐个编号选择实数 $c_{ij}$，使
$$
          \sum_{j=1}^N c_{ij}\theta_j^s
                       =r_i!\,\mathbf1_{\{s=r_i\}}
                                   \qquad(0\le s<N).
$$
这是互异节点上的 Vandermonde 方程。将 (2) 按 $\prod_i c_{i,\sigma(i)}$ 对所有 $\sigma$ 求和。每条桥的显式因子分别变成
$$
      \sum_j c_{ij} e^{u\theta_j L_i}
                           =u^{r_i}L_i^{r_i}+O(u^N),\qquad
      \sum_j c_{ij} B(u\theta_j)=u^{r_i}a_{r_i}+O(u^N).
$$
只取总次数 $\sum_i r_i$，两份真空因子都只贡献常数一。这证明 (1)。

## 经验矩的联合中心极限

取 $P$ 为次至多 $N-1$ 的实多项式，$a(P)$ 表用 $a_r$ 代换 $x^r$，也允许对 $P^2$ 作同样代换。记 $Y_i=P(L_i)-a(P)$。对全部固定 $1\le p<\infty$，
$$
      \Big\|k^{-1/2}\sum_i Y_i\Big\|_p\le C_{P,p},\qquad
      k^{-1/2}\sum_i Y_i
                      \ \Longrightarrow\
                    \mathcal N(0,a(P^2)-a(P)^2) .                    \tag{3}
$$
包括全部固定阶矩收敛，允许每个 $k$ 更换固定的 $t$ 及聚点。故前 $N-1$ 个经验矩有联合高斯涨落，协方差为 $a_{l+r}-a_la_r$。即使 $2\deg P\ge N$ 也成立。以任何固定 $n\le N-1$ 取 $P(x)=x^n$，即去掉[一般经验矩估计 (4)](empirical.md#经验时间矩的速率)中的对数。

确实对任意非空的互异编号集，$\mathbb E\prod_{i\in I}Y_i=0$。按[集合分拆容斥](empirical.md#经验时间矩的速率)用 $W=1$， $2m\ge p$，单个 $Y_i$ 的 $2m$ 阶矩一致有界，直接得到 (3) 的范数界。以下求极限也只用固定阶。令 $Z_k=k^{-1/2}\sum_i Y_i$，形式上
$$
  1=\mathbb E_{k,t}\prod_i(1+sY_i/\sqrt k)
    =\mathbb E_{k,t}\exp\!\left(s Z_k+
            \sum_{r\ge2}\frac{(-1)^{r-1}s^r}{r}\,
                                  k^{-r/2}\sum_i Y_i^r\right).
$$
任意固定的 $r\ge3$ 项在所有有限阶范数下趋零。$r=2$ 项由[原经验矩 (5)](../polar/moment.md#经验时间矩)趋于 $-s^2(a(P^2)-a(P)^2)/2$，这里只对经验律用了更高阶的定性收敛。$Z_k$ 在各固定阶一致有界，逐阶比较可知其矩母级数的每个系数趋于对应高斯的系数，故得 (3)。不需要这些多项式读数自身有指数矩。

同一论证也适用于逐个 $P_i$ 的混合乘积式 (1)，用时测试张量的系数表在全部桥之间必须一致。尚未将不同桥上的任意不同窗、各条单独的任意高阶时间同时恢复。
