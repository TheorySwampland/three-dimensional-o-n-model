# 磁化与稀疏逆矩阵的整个序列

研究推导，待复核。用[零场方阵](resonance.md)的单点标签版本，$\lambda=1$，$V$ 为点数。置
$$
      A=L(\mathbf1,\mathbf1),\qquad
      \lambda_1\ge\lambda_2\ge\cdots\ge0
$$
为它的本征值，按零补成无穷列，$e_j=e_j(A)$ 为初等对称函数。这些本征值是同一份方阵的加权逆在单点标签列和普通点行之间的奇异值平方。$N=3$ 时权均为一。写
$$
          R=\left|\sum_i s_i\right|,\qquad
          Z=z(\mathbf1),\qquad \alpha=N/2.
$$
这里 $\alpha$ 用全部分量数计算，不取投影到三轴后的数值。

## 结论

取三维偶周期立方图，固定 $\beta>0$，写 $m=m_*(\beta)$。有仅依赖 $N$ 的 $c,C>0$，当 $m>0$ 时对任一固定整数 $j\ge1$，
$$
 \boxed{\begin{aligned}
     \liminf_{V\to\infty}
       \Pr\{\lambda_j/V^2\ge c m^2/j^2\}&\ge c\,j^{1-\alpha},\\
     \limsup_{V\to\infty}
       \Pr\{\lambda_j/V^2\ge C m^2/j^2\}&\le e^{-j}.
 \end{aligned}}                                                     \tag{1}
$$
所以上述逆矩阵在体积尺度上有任意多个可检出的奇异值。没有声称每个样本都如此，也没有令 $j$ 随体积增长。若 $m=0$，则整个本征值列除以 $V^2$ 的 $\ell^1$ 范数趋于零，按均值成立。

对任意温度，本征值列除以 $V^2$ 的律在 $\ell^1$ 中紧。每个极限列 $B=(B_j)$ 满足
$$
 \boxed{\qquad
   \mathbb E\prod_{j\ge1}(1+t B_j)
            =\sum_{k\ge0}\frac{(m^2 t/2)^k}{k!(\alpha)_k},
                            \qquad t\in\mathbb C .
       \qquad}                                                      \tag{2}
$$
这只是平均特征式，没有从该式推断极限律唯一。

## 两个任意阶的矩

对任何有限图都有
$$
 \begin{aligned}
   \mathbb E e_j
         &=\frac{\langle|Z|^{2j}\rangle}{(j!)^2}
           =\frac{\langle R^{2j}\rangle}{2^j j!(\alpha)_j},\\
   \mathbb E[e_j e_k]
         &\le \sum_{c=0}^{\min(j,k)}
              \frac{V^c}{c!}
               \frac{\langle |Z|^{2(j+k-c)}\rangle}
                    {j! k! (j-c)!(k-c)!} .
 \end{aligned}                                                       \tag{3}
$$
首式用[删列恒等式 (2)](resonance.md#构造和结论)及总向量的方向平均。下面说明第二式。

把 $e_j,e_k$ 按列集展开，选出的两组列分别记为 $S,T$，共同部分有 $c$ 列。记 $r=j+k-c$。删去并集后剩余的矩阵、核基及权沿用[删去一组的记号](resonance.md#删除任意多列)。列阵 $W=U_0^*X_{S\cup T}$ 为 $r$ 阶方阵。令 $F=M(b)$ 为把各点内轴半径压入核空间的矩阵。暂设 $W,F$ 可逆。则第一份主子式在乘上一份 $\det(W^*W)$ 后为
$$
      \det F\ \det(W_{T\setminus S}^* F^{-1} W_{T\setminus S}) .
$$
这里还未乘各列的单点标签权。此式由 $W^{-1}F W^{-*}$ 与其逆 $W^*F^{-1}W$ 的互补主子式关系得到，四元数情形也只需正定阵的 Schur 补。右侧等于
$$
       [\prod_{a\in T\setminus S} t_a]\,
                 \det(F+\sum_{a\in T\setminus S}t_a w_a w_a^*),
$$
所以非负且有连续延拓。第二份交换 $S,T$。两个因子恰好用掉[方阵权 (1)](resonance.md#构造和结论)中新增的两份行列式。$W$ 奇异时原方阵不计入积分，保留此非负权只给上界。若剩余矩阵本身不满列秩，原方阵也不可能可逆。

两份的单列高斯互不相交。按[混合行列式求和](resonance.md#删除任意多列)，$T\setminus S$ 这 $k-c$ 列给
$2^{-(k-c)}\binom{r}{k-c}\det F$，因为混合后就是 $\det(F+t F)$ 的相应系数。另一份给 $2^{-(j-c)}\binom{r}{j-c}\det F$。公共列没有其它矩阵因子，只读强度及两份单点标签权，给 $(\sum_i b_i^2/2)^c/c!\le(V/2)^c/c!$。代入[高阶式 (4)](resonance.md#删除任意多列)，再对外投影平均，恰得 (3)。三种列独立选标签，允许同一物理点在其中重复出现。

## 固定尺度的紧性

由 $R\le V$，有限图上一致有
$$
     \Pr\{\lambda_j/V^2\ge t/j^2\}
            \le (C_0/t)^j ,
$$
因为 $\lambda_j^j\le e_j$ 及 $j!\ge(j/e)^j$。因此 $j\ge2$ 时 $\mathbb E\lambda_j/V^2\le C/j^2$，首项可直接用总和的均值。给定任意小概率，适当大的统一常数 $C'$ 使全体本征值都落在 $C'/j^2$ 以下的概率超过一减该小概率。这样一个积盒在 $\ell^1$ 中紧。

在周期图上，由[全盒平均](../../../ising-to-o-n/work/phase-diagram/first.md#一所有温度使用同一支)，$R/V\to m$ 依概率且有界。故固定 $k$ 时
$$
  a_k=\lim_{V\to\infty}\frac{\mathbb E e_k}{V^{2k}}
      =\frac{m^{2k}}{2^k k!(\alpha)_k},\qquad
  \limsup_{V\to\infty}\frac{\mathbb E e_k^2}{V^{4k}}
      \le \binom{2k}k^2 a_{2k} .                                    \tag{4}
$$
第二式中 $c\ge1$ 的项都趋零。初等对称函数在非负 $\ell^1$ 列上连续，第二矩上界保证其一阶矩在极限下收敛，得 $\mathbb E e_k(B)=a_k$。按绝对值对幂级数求和即证 (2)。$m=0$ 的结论直接读 $k=1$。

## 有序时的下界

设 $m>0$。对 $k\ge j$，写 $T_j=\sum_{l\ge j}\lambda_l$，则
$$
        (k-j+1)e_k\le T_j e_{k-1}.
$$
确实每个 $k$ 元积至少有 $k-j+1$ 个因子可从这条尾中抽出。令 $k=2j$。由 $a_k/a_{k-1}=m^2/[2k(k+\alpha-1)]$，取充分小的 $c_0>0$ 后，
$$
   \limsup_{V\to\infty}\frac1{V^{2k}}
      \mathbb E[e_k\mathbf1_{\{T_j<c_0 m^2 V^2/j\}}]\le a_k/2.
$$
另一方面，用阶乘及 Gamma 函数的固定参数比值界，
$$
        \binom{2k}k^2 a_{2k}/a_k^2
          =\binom{2k}k\frac{(\alpha)_k^2}{(\alpha)_{2k}}
             \le C k^{\alpha-1}.
$$
故在剩下的事件上用 Cauchy 和 (4) 得
$$
       \liminf_{V\to\infty}\Pr\{T_j\ge c_0 m^2 V^2/j\}
                            \ge c_1 j^{1-\alpha}.
$$

用 (4) 首式在每个固定 $l$ 上再估一次 $\lambda_l^l\le e_l$，得 (1) 第二行，且 $C$ 可任意增大。对固定 $j,m$，先在 $B j\le l\le L$ 用这条估计作并集界，固定整数 $B\ge2$。余项用 $\sum_{l>L}\mathbb E\lambda_l/V^2\le C_2/L$ 对尾和作 Markov，再送 $L\to\infty$。于是
$$
       \limsup_{V\to\infty}
         \Pr\left\{\sum_{l\ge B j}\lambda_l/V^2>
                         2 C m^2/(B j-1)\right\}
                              \le \sum_{l\ge B j} e^{-l}.
$$
取仅依赖 $N$ 的整数 $B$ 充分大，上式阈值小于 $c_0m^2/(2j)$，右边小于 $c_1 j^{1-\alpha}/2$。因此从第 $j$ 项起到第 $B j-1$ 项止，以至少所需的概率保留 $c_0m^2 V^2/(2j)$ 的和。除以项数即给 (1) 首行。
