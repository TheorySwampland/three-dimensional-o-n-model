# 大荷单位质量与真正单荷的长时松弛

**研究推导，待复核。** 参数如[错开传播时间](shear.md#任意多列)。各个 $r>0$ 的 $S_{\mathcal X,t}(r)$ 是连续 GG 一份单侧真空的真实纯点配对。下端 $\mathcal X$ 在同一时间有 $k$ 枚同号正荷 $b$，上端取反号，横坐标列距至少 $D$。$S_{b,t}(r)$ 只用一列。把 $t$ 的侧别含在下标中。

## 总松弛量

在正谱中以传播 $r$ 后的权归一，能量的均值及方差分别为
$$
  E_{\mathcal X,t}(r)=-\partial_r\log S_{\mathcal X,t}(r),\qquad
  V_{\mathcal X,t}(r)=\partial_r^2\log S_{\mathcal X,t}(r).
$$
导数是沿分离的端面取，实际取谱时可先扣去任一固定正时间。对任意 $k_n\to\infty$，存在下端 $\mathcal X_n$，有 $k_n$ 点，位于一条直线上，列距至少 $D_n\to\infty$。可选 $r_n\to\infty$，$r_n/D_n\to0$，使在**同一份端表**上，对所有实质量 $t$ 的两种热端点同时有
$$
 \boxed{\begin{aligned}
      -\frac{\log S_{\mathcal X_n,t}(r_n)}{k_n r_n}
                 &\longrightarrow m_b(t),\\
       \frac{E_{\mathcal X_n,t}(R_n)}{k_n}
                 &\longrightarrow m_b(t)
               &&(R_n\ge r_n,\ R_n/D_n\to0),\\
       \frac1{k_n}\int_{R_n}^\infty V_{\mathcal X_n,t}(u)\,du
                 &\longrightarrow m_b(t)-b\,h_*(t).
 \end{aligned}}                                                      \tag{1}
$$
$D_n$ 在每步可任意增大。更精确地，令 $R_n=\delta D_n$，固定 $0<\delta<1/4$，则第三行的上极限至多为相同右端，下极限至少为
$$
              m_b(t)\big(1-C e^{-\pi/(4\delta)}\big)-b\,h_*(t).
                                                                    \tag{2}
$$
即使每一列的符号、单位荷、归一化都没有改变，先取长时间和先稀疏仍可能给不同结果。在[已知严格结合的弱电荷段](../mass/binding.md#结论)取 $b=1$，(1) 右端就严格正。

## 在同一批候选位置上取子集

给有限多份质量和端点 $t_j$，一份固定物理时间 $r$，$0<\eta<1$。有 $L<\infty$ 及 $D_0$，使对任意 $k$，在任意 $\lceil Lk\rceil$ 个彼此相隔至少 $D_0$ 的候选位置中，存在一份大小 $k$ 的子集 $\mathcal X$ 满足
$$
       \left(\prod_j S_{\mathcal X,t_j}(r)\right)^{1/k}
                  \ge (1-\eta)\prod_j S_{b,t_j}(r) .               \tag{3}
$$
常数可依赖所给固定数据，不读 $k$。在这里尚不要求候选位置在一条直线上。

对每个参数取一份独立真空，先在原格上用[单个点对的内部条件平均 (3)](../current/fugacity.md#一对点荷的内部条件平均)。其正变量记作 $W_{ij}$，$i$ 指位置，$j$ 指参数。选盒足以容纳该点对和固定余量，$D_0$ 保证全部盒连同作用边带互离。按整数串移位，给盒外数据后各盒独立，故任一子集 $I$ 上的
$\mathbb E\prod_{i\in I}\prod_j W_{ij}$
就是各份点阵配对的积。不同真空的格距与周期可以独立取得。各自同一份真空内候选位置用固定几何的格点平移，故单盒分布平移等同。

用所引内部平均将各 $W_{ij}$ 从上截断，令 $Y_i$ 为截断后的乘积，$0\le Y_i\le M$。可先在任意充分细各层及充分大周期做到
$$
             \mathbb E Y_i\ge
                  (1-\eta/2)\prod_j S_{b,t_j}(r)
$$
沿所需端点实现列成立。具体由各份单对有一致正极限，逐份选择截断误差，再取层和体积。设 $p=\lceil Lk\rceil$。逐次求和时每去掉一个已用指标，和至多少 $M$，故
$$
  \frac1{\binom pk}\sum_{|I|=k}\mathbb E\prod_{i\in I}Y_i
    \ \ge\ \mathbb E\left(\frac1p\sum_iY_i-\frac{(k-1)M}{p}\right)_+^k
    \ \ge\ \big(\mathbb E Y_1-M/L\big)_+^k .
$$
第一步也可写作有序无放回和，分母的下降乘积放大为 $p^k$。调大 $L$，在左边恢复原权，先对固定 $k,p$ 送体积再传给[共同点律](../current/unique.md#结论)，有限平均中至少一份即满足 (3)。以上未要求原整数串本身有一致高矩，也没有在随 $k$ 增长的盒群上使用混合速度。

## 匹配传播时间与列距

对任一固定 $t$，写
$$
                  f_{\mathcal X,t}(r)
                       =-\frac1k\log S_{\mathcal X,t}(r).
$$
这是不减的凹函数，导数是 $E_{\mathcal X,t}/k$。对任意固定 $r_0$ 充分大和全部 $D$ 充分大，$f(r_0)\ge-C_t$。由[错时不等式 (1)](shear.md#任意多列)，
$$
          f(r)\ \ge\ (r-2a)m_b(t)
               \omega\!\left(\frac{D-2a}{r+2a}\right)-C_t
                             \qquad(r\ge r_0).                     \tag{4}
$$
给有限多份 $t_j$，先选 $r$ 足够大使 $-\log S_{b,t_j}(r)/r$ 同时接近 $m_b(t_j)$，再取 $D/r$ 足够大。按间距 $D$ 在直线上放候选点，取 (3) 的子集，$\eta=1/2$ 即可。此时 $\sum_j f_{\mathcal X,t_j}(r)/r$ 至多为 $\sum_j m_b(t_j)$ 加任意小的正数。另一方面各项由 (4) 单独有匹配下界。误差可按清单长度选小，故得到各个 $j$ 的匹配。

质量 $m_b(t)$ 不增，其不连续点至多可数。取可数稠密集及全部跳点的两种单侧真空，逐次将首 $n$ 项用于上述构造，令误差趋零、$r_n\to\infty$、$D_n/r_n\to\infty$。由固定点表的[热场序](dose.md#热场的随机序)，第一行对任一其它质量和侧别按两侧夹逼成立。这里包括在一点的两份谱底相同、但其紧右侧的极限还未证等于该点的情形，清单包含单调函数所有这类不连续点。

由凹性，
$$
  \frac{E_{\mathcal X_n,t}(R)}{k_n}
   \le \frac{f_{\mathcal X_n,t}(r_n)-f_{\mathcal X_n,t}(r_0)}{r_n-r_0}
                   \le m_b(t)+o(1)\qquad(R\ge r_n).
$$
故 $f(R)/R\le m_b(t)+o(1)$ 亦在上述范围一致成立。用 $[R,2R]$ 的割线从下夹 $E(R)/k_n$，右端用 (4)，左端用刚得的上界，即有第二行及 $R=\delta D_n$ 时的指数误差。最后逐张固定表先取长时间，按[全表谱底](../current/visible.md#能带与全部端点形状)有
$$
      \int_R^\infty V_{\mathcal X_n,t}(u)\,du
                   = E_{\mathcal X_n,t}(R)-m_{k_n b}(t).
$$
用[大荷单位谱底](../current/width.md#结论)即得 (1) 最后一行和 (2)。

## 只用两列的检验

令 $\mathcal P_{b,D}$ 是两枚相隔 $D$ 的 $b$ 荷，传递距离 $r$。不选子集，有
$$
       \Delta_b=2m_b-m_{2b}
          =\lim_{\delta\downarrow0}\limsup_{D\to\infty}
                  \int_{\delta D}^\infty V_{\mathcal P_{b,D}}(u)\,du .
                                                                    \tag{5}
$$
换下极限也成立。确实在固定 $r$ 上[中性表聚类](../mass/addition.md#中性表聚类)给 $S_{\mathcal P_{b,D}}(r)\to S_b(r)^2$。对 $E(\delta D)$ 的上界先取固定两时刻的割线，再送时刻到无穷。下界仍用 (4) 和 $[\delta D,2\delta D]$ 割线。因而固定 $\delta$ 时 (5) 的上极限不超过 $\Delta_b$，下极限至少为 $\Delta_b-Cm_b e^{-\pi/(4\delta)}$。

从 (5) 可检验在 $m_1>0$ 下剩余平台宽度是否为正。对 $j\ge0$，取 $b=2^j$，设
$$
        \ell_j=\Delta_b/(2m_b)
$$
在 $m_b>0$ 时定义。则
$$
  \boxed{\quad
      h_*=m_1\prod_{j\ge0}(1-\ell_j),\qquad
      m_1-h_*=\sum_{j\ge0} 2^{-j-1}\Delta_{2^j}.
            \quad}                                                  \tag{6}
$$
遇到因子为零就停止乘积，其后所有 $\Delta$ 也为零。两式都是有限次伸缩后取大荷极限。特别，正 $m_1$ 和零 $h_*$ 要求某阶 $\ell_j=1$ 或各个 $\ell_j<1$ 而 $\sum_j\ell_j=\infty$。一个只涉及两列方差和有限传播斜率的充分条件为，有 $\alpha_j\in[0,1)$，$\sum_j\alpha_j<\infty$，使得对每个 $j$ 及 $b=2^j$，
$$
     \limsup_{\delta\downarrow0}\limsup_{D\to\infty}
          \frac{\int_{\delta D}^\infty V_{\mathcal P_{b,D}}(u)\,du}
               {2[-\partial_r\log S_b(r)]_{r=\delta D}}
                                          \le\alpha_j .
$$
若 $m_1>0$，归纳给各级质量皆正，因分母在每个已达级别趋于 $2m_b$，(6) 随即给 $h_*>0$。尚无给出此可和性的全质量估计。短时间或小于列距的估计本身不足以替代它。
