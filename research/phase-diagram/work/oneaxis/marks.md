# 中心异常要求稀疏仿射权也有反向响应

**研究推导，待复核。** 取[远处加场](perforate.md)的普通自由盒或零场铁磁局部极限 $\mu$，保留固定的局部偏差条件 (1)。先选择允许的删点表 $a$，例如在 $Q_L\setminus Q_{\lfloor L^\zeta\rfloor}$ 为一，其余为零，$0<\zeta<71/135$。下文把整个实场替换成约 $L^{3/2}\log^{3/2} L$ 个单点仿射因子，参数共同改变。后验抽取的标记只作存在性证明，最后可以固定在一张确定表上。

## 稀疏检验

用[原记号](perforate.md#图与场)，令
$$
       h_*=A(\log L/L)^{3/2},\qquad t_*=1/2 .
$$
对一张非负整数表 $k=(k_j)_{j\in Q_L}$ 及 $0\le t\le t_*$，置
$$
     W_{k,t}=\prod_j(1+tY_j)^{k_j},\quad
     Z_k(t)=\mu W_{k,t},\qquad
     d\mu_{k,t}=W_{k,t}\,d\mu/Z_k(t),\quad
     m_i(k,t)=\mu_{k,t}Y_i .
$$
令 $\gamma$ 为[删点表反向斜率](perforate.md#每一份保留表上的反向斜率)所允许的指数，取 $0<\theta<7/135$ 及 $\delta>0$ 使 $\delta(3/2-\gamma)<3\theta/2$。任取固定 $0<\epsilon<1/4$。有确定的 $k$ 满足以下要求，常数与 $L$ 无关。

* $a_j=0$ 处无标记。$\sum k_j\le C L^{3/2}\log^{3/2}L$。任一半径 $L^{1/4-\epsilon}$ 的格球内至多有两枚标记，含重数。
* 对[对角偏差](perforate.md#图与场)选定的 $x$，
  $$
      \boxed{\quad
          m_x(k,t_*)\le C_\theta h_*^\theta,\qquad
             \int_0^{t_*}m_x(k,t)\frac{dt}t\ge c_x .
                \quad}                                              \tag{1}
  $$
* 令 $t_b=c_\gamma L^{-3/2+\gamma}\log^{-3/2-\gamma}(2L)$，取 $c_\gamma$ 充分小，则
  $$
     \boxed{\quad
      \int_{t_b}^{t_*}\mathbf1_{\{
                 t\partial_t m_x(k,t)\le-\delta m_x(k,t)\}}
                     \frac{dt}t\ge c_\delta\log L .
              \quad}                                                \tag{2}
  $$

此处的导数测量的是
$\sum_j k_j\operatorname{Cov}_{\mu_{k,t}}(Y_x,Y_j/(1+tY_j))$。这和对线性指数实场作导数不同。

## 固定标记时的微分

将每枚标记分开编号，记 $k-j$ 为去掉 $j$ 处的一枚标记后的表。写
$$
       T_{ij}^{-j}=\mu_{k-j,t}(X_i X_j),\qquad
       P_{ij}^{-j}=\operatorname{Cov}_{\mu_{k-j,t}}(Y_i,Y_j),
         \qquad m_i^{-j}=m_i(k-j,t).
$$
下文只对 $k_j>0$ 求和。将全图在 $X,Y$ 平面同时旋转，或对一个标记直接微分，分别得到
$$
  m_i(k,t)=\sum_j k_j\frac{t T_{ij}^{-j}}{1+t m_j^{-j}},
       \qquad
  \partial_t m_i(k,t)=\sum_j k_j\frac{P_{ij}^{-j}}{(1+t m_j^{-j})^2}.
                                                                    \tag{3}
$$
由[允许正仿射因子的协方差支配 (1)](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，$|P_{ij}^{-j}|\le T_{ij}^{-j}$。另有 $m_j^{-j}\ge0$，以及
$P_{ij}^{-j}\ge T_{ij}^{-j}-m_i^{-j}m_j^{-j}$。后者先给定 $X,Y$ 之外的所有坐标，在剩余角图上，每一份 $1+tY_l$ 及每条角键作用的指数都有非负 Fourier 系数，故同号两腿 $(Y_i+\mathrm iX_i)(Y_j+\mathrm iX_j)$ 的均值非负。上述比较先用于有限图，再通过固定支撑的重权取极限。

于是 $|t\partial_t m_i|\le m_i$。此外，因为
$\mu_{k-j,t}(Y_iY_j)\ge0$，有 $m_i^{-j}\le(1+t m_j^{-j})m_i(k,t)$。将下界代入 (3)，得到
$$
          t\partial_t m_i(k,t)
            \ge m_i(k,t)\left(\frac1{1+t}
                                    -t\partial_t\log Z_k(t)\right).
                                                                    \tag{4}
$$
$Z_k$ 的系数均非负，常数项为一。若 $Z_k(t_b)\le1+1/8$，则在 $0<t\le t_b/2$ 时 $t\partial_t\log Z_k(t)\le1/8$，因为每个正次数 $n$ 满足 $n2^{-n}\le1$。故该段 $t\partial_t m_i\ge m_i/2$。

在同一表上再乘有限权 $\exp(\sum b_i\cdot s_i)$ 归一，仍用下标 $b$ 表示。还有
$$
       |\partial_t \mu_{k,t,b}(X_x^2)|\le C_b\, m_x(k,t)/t .
                                                                    \tag{5}
$$
对 $j$ 处一枚标记的导数为
$\operatorname{Cov}_{\mu_{k-j,t,b}}(X_x^2,Y_j)/(1+t\mu_{k-j,t,b}Y_j)^2$，分母至少为 $1/4$。分子绝对值至多为
$2\mu_{k-j,t,b}(X_x X_j)$，这是[两份实场的平方根比较](../sign/julia.md#同时在接收端加一个独立变量)在 $j$ 处取无穷小场差、两端都选 $x$ 时的结论。该论证仍适用，因所需的空轴锥无零性允许[固定的正仿射因子](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，两个额外的辅助号上不加这类因子。先在有限图证明，再传固定支撑的极限即可。最后条件于 $X$ 之外各坐标，符号二点非负，故去掉 $b$ 只付固定倍。由 (3) 求和得 (5)。

## 一次正混合

先取独立 $K_j\sim\operatorname{Pois}(2h_*a_j)$，再按 $Z_K(t_*)$ 加权归一，记所得标记律为 $\mathbb P$。因为
$$
       \mathbb E_{\rm Pois} W_{K,t}
                 =\exp(2t h_*\sum_j a_jY_j),
$$
在 $\mathbb P$ 下混合 $\mu_{K,t_*}$ 恰好得到终点的指数场律 $\mu_{h_*a}$。反过来，给定自旋时，标记独立，均值为 $2h_*a_j(1+t_*Y_j)\le3h_*a_j$。于是以趋于一的概率满足上述数量及空间要求。具体地，标记总数受一份均值 $O(h_*L^3)$ 的 Poisson 量支配。在半径 $r=L^{1/4-\epsilon}$ 的任一格球内有三枚标记的概率，按全图第一枚的位置及其两倍半径内另两枚作阶乘矩并集界，至多为
$$
                         C L^3 h_*^3 r^6=o(1).
$$

由[终点删点比较](perforate.md#删除预算)，$\mathbb E_{\mathbb P}m_x(K,t_*)\le C_\theta h_*^\theta$。同时，按固定的 $\mu_{K,t_*}\exp(\sum b_i\cdot s_i)$ 对 $\mathbb P$ 再作一次有界正上下比的加权后，$\mu_{K,t_*,b}(X_x^2)$ 的均值与 $\mu_b(X_x^2)$ 至少相差 $2\varepsilon$。故有一组 $\mathbb P$ 概率至少 $c_\varepsilon>0$ 的表，使这两个读数至少相差 $\varepsilon$。按 (5)，它们均满足 (1) 的积分下界。第一条终点磁化上界的常数可增大到失败概率小于 $c_\varepsilon/4$。

还须确保 $Z_K(t_b)$ 足够小。对每张表，加入一枚标记使 $Z_K(t_b)$ 乘 $1+t_b m_j(K,t_b)\ge1$。用上述条件 Poisson 上界，得
$$
     \mathbb E_{\mathbb P} Z_K(t_b)
            \le \mu\exp(3h_* t_b\sum_{j\in Q_L}Y_j).
$$
在 $3h_* t_b$ 处用[小场总磁化上界](perforate.md#每一份保留表上的反向斜率)，右边不超过 $\exp(C_\gamma c_\gamma)$。取 $c_\gamma$ 足够小，$Z_K(t_b)>1+1/8$ 的概率小于 $c_\varepsilon/4$。因而可以同时选取满足所有要求的一张表。

最后由 (4) 及 (1) 在 $[t_b/2,t_*]$ 有 $m_x(k,t)\ge c'_x/\log L$ 的点。用 $|t\partial_t m_x|\le m_x$ 和终点上界，如[对数斜率的积分](reverse.md#反向斜率的时长)得到 (2)。删去 $[t_b/2,t_b]$ 至多损失 $\log 2$。

## 保持真实场的逐步稀释

可将上述存在性提升到标记后验概率趋一。以下的时间 $s$ 只决定选用哪份标记表，和 (2) 中固定表后改变的参数 $t$ 分开。

先固定任意有限支撑的非负真实场 $g_jY_j$，在相应指数场律 $\mu_g$ 抽自旋。给定自旋，分别在各点取独立
$$
 K_j(s_*)\sim\operatorname{Pois}(g_j(1/s_*+Y_j)),\qquad s_*=1/2 .
$$
在 $0<s\le s_*$，从 $K_j(s_*)$ 再加独立的速率 $g_j$ 的 Poisson 过程在时间 $1/s-1/s_*$ 的计数。按 $s$ 递增看，取右连续版本，逐个删去标记。给定截至 $s$ 的全部计数历史，除当前 $K(s)$ 外，多读的增量与自旋和当前计数独立，故自旋后验恰为 $\mu_{K(s),s}$。这由 Poisson 似然中 $\exp(-\sum g_jY_j)$ 抵消原倾斜而得。若起初另乘固定权 $\exp(\sum b_i\cdot s_i)$ 归一，则后验也只多同一权，用 $\mathbb E_b$ 表示该情形的联合期望。对任意有界实读数 $F$，置
$$
       A_s=\mu_{K(s),s,b} F,\qquad A_0=\mu_{g,b} F .
$$
则
$$
 \boxed{\quad
  \mathbb E_b(A_s-A_0)^2
     =\int_0^s \sum_j g_j\mathbb E_b
        \frac{\operatorname{Cov}_{\mu_{K(v),v,b}}(F,Y_j)^2}
                    {(1+v\mu_{K(v),v,b}Y_j)^2}\,dv .
       \quad}                                                       \tag{6}
$$

事实上先在远离零的紧时间段上计算。给定当前表 $k$ 及自旋，点 $j$ 瞬间删标记的速率为 $k_j/[v(1+vY_j)]$，这是独立 Poisson 计数的条件二项分拆。按当前自旋后验平均，得到速率 $k_j/[v(1+v m_j^{-j,b})]$，其中 $m_j^{-j,b}=\mu_{k-j,v,b}Y_j$。该点的跳量为
$$
           -\frac{v\operatorname{Cov}_{\mu_{k-j,v,b}}(F,Y_j)}
                              {1+v m_j^{-j,b}} .
$$
$A_s$ 是条件期望鞅，去掉跳跃的连续段为有限变差，故只需累计跳量的平方。当前表相对独立 $\operatorname{Pois}(g_j/v)$ 的密度正比于
$\mu[W_{k,v}\exp(\sum b_i\cdot s_i)]$。由此
$$
       \mathbb E_b[K_j(v) D(K(v)-j)]
         =\frac{g_j}v\mathbb E_b[
                         (1+v\mu_{K(v),v,b}Y_j)D(K(v))]
$$
对任意非负表函数 $D$ 成立。用在速率乘跳量平方上，得到 (6) 的被积式。最后 $vK_j(v)\to g_j$ 几乎必然，且支撑有限，故 $\log W_{K(v),v}\to\sum g_jY_j$ 对自旋一致。于是 $A_v\to A_0$ 在二阶均值中成立，得到从零起的式子。

对 $b=0,F=Y_i$，按仿射协方差支配和 $0\le T_{ij}\le1$，有
$$
        \mathbb E_0(A_s-A_0)^2\le s\,\mu_g Y_i .
$$
特别是对 $F=X_i^2$ 及上述固定场 $b$，用 (5) 证明中的协方差界和有界重权，
$$
    \boxed{\quad
     \mathbb E_b\sup_{0\le s\le s_*}
       |\mu_{K(s),s,b}(X_i^2)-\mu_{g,b}(X_i^2)|^2
                               \le C_b s_*\,\mu_g Y_i .
           \quad}                                                   \tag{7}
$$
确实每个时间下的横向二点按后验平均恰为真实场律 $\mu_{g,b}$ 的相应二点，去掉 $b$ 后 $\sum_j g_j\mu_g(X_iX_j)=\mu_g Y_i$。用 (6) 及鞅的 $L^2$ 最大值不等式即可。

## 一整段稀疏程度同时有效

取 $g=h_*a$。任意固定 $D>0$，令 $s_0=\log^{-D} L$。以趋于一的概率，所有 $s_0\le s\le1/2$ 都可各自选择 $k=K(s)$，用它在 $[0,s]$ 上从零增加公共参数 $t$，同时满足下述三点。

* 标记总数至多 $C L^{3/2}\log^{3/2+D}L$，原来的三枚近邻排除保持，无须改变 $\epsilon$。
* (1) 的终点与积分上限均可换为 $s$。
* (2) 的终点改为 $s$，下端仍取 $t_b$。

事实上 $K(s)\le K(s_0)$，按相同的条件 Poisson 估计多付固定对数幂即可。对 (1) 的第一条先选 $\theta'>\theta$，$\theta'<7/135$。非负鞅 $\mu_{K(s),s}Y_x$ 的起点是 $O(h_*^{\theta'})$，故它超过 $h_*^\theta$ 的概率为 $o(1)$。又由 (7)，对角测试沿全路径都与真实终点值相差 $o(1)$，这里从 $\mathbb E_b$ 换回 $\mathbb E_0$ 只付固定密度比。因此由 (5) 有同一积分下界。最后在 $s_0$ 的 Poisson 比较中，强度上限从 $3h_*$ 改为 $C h_*/s_0$。取允许范围内严格大于 $\gamma$ 的 $\gamma'$ 作小场总量上界，得到
$$
           \mathbb E_0 Z_{K(s_0)}(t_b)\le
              \exp(C L^{\gamma-\gamma'}\log^{D+\gamma'-\gamma}(2L))
                    =1+o(1).
$$
故所有所选表均以高概率满足 (4) 所需的起始上界。从 $h_*^\theta$ 和 $c_x/\log L$ 读取负斜率时，$\log(1/s)=O_D(\log\log L)$ 不改变 $\log L$ 的主项。只用 $s=1/2$ 时，数量无需多付 $\log^D L$。
