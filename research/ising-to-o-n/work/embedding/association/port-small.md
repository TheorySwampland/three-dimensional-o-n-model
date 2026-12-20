# 任意保留图的弱割估计

考虑有限零场铁磁 $O(N)$ 模型，$1\le N\le4$，自旋单位长度。将图分成 $D,S$，两侧各自的自由点积核为 $G,A$。跨割作用为
$$
     V=\sum_{i\in D,a\in S} t_{ia}s_i\cdot s_a,\qquad t_{ia}\ge0 .
$$
记未接上跨割边时的积期望为 $\mathbb E_0$。令
$$
      P=t A t^{\mathsf T},\qquad M=\operatorname{tr}(GP).
$$
以 $C$ 遍历 $D$ 内部各连通分量，孤立点单独计一组。设实源 $f$ 在各个分量内同号，分量之间可以换号。写
$$
 G_C=G_{CC},\quad F_C=f_C^{\mathsf T}G_C f_C,\quad
 M_C=\operatorname{tr}(G_C P_{CC}),\qquad
 g_C=\min_{x,y\in C}G_{xy}>0.
$$
所有二点均非负，同分量内严格正，见[正强度路的展开](port-tree-weak.md#弱耦合二阶项)。有 $M=\sum_C M_C$。以下为研究推导，待独立复核。

## 结论

若
$$
         M\le \frac{1}{2^{20} N^2}
                     \min_{C:\,M_C>0}\frac{g_C^2}{|C|},                 \tag{1}
$$
则
$$
 \boxed{\quad
   \mathbb E_t\left|\sum_i f_i s_i-
               \frac1N\sum_a(t^{\mathsf T} G f)_a s_a\right|^2
                     \le f^{\mathsf T}G f .
 \quad}                                                               \tag{2}
$$
即全图点积核对 $S$ 的 Schur 补在这类源上至多为 $G$。若无跨割边则直接成立。特别，对固定的 $D$ 内部图，阈值不依赖 $S$ 的大小、内部边或跨割边的排列。也可令保留侧有任意多个大小一致有界且 $g_C$ 有统一正下界的分量。此处没有对任意增长的连通保留图给出统一阈值。

更精细地，置
$$
  F=\sum_C F_C,\quad W=\sum_i f_i s_i,\quad
  H=\sum_a(t^{\mathsf T}G f)_a s_a,\qquad
  \Phi=\mathbb E_0[e^V(F-|W-H/N|^2)] .
$$
令 $Q_2$ 是 $\Phi$ 关于 $t$ 的二阶齐次部分。若 $M\le 1/256$，则
$$
 \boxed{\begin{aligned}
   |\Phi-Q_2| &\le 2^{19} M\sum_C F_C M_C,\\
   Q_2&\ge\frac1{N^2}\sum_{C}\frac{g_C^2}{|C|} F_C M_C .
 \end{aligned}}                                                       \tag{3}
$$
因此也可直接用二阶项的实际大小取代 (1) 中的充分条件。

## 四点项的符号

由[弱割二阶项](port-tree-weak.md#弱耦合二阶项)，
$$
      N^2 Q_2=\sum_C\sum_{i,j\in C}P_{ij} f_C^{\mathsf T}K_C^{ij} f_C,
\qquad
 (K_C^{ij})_{xy}=\frac{G_{xi}G_{yj}+G_{xj}G_{yi}}2
           -\frac N2\operatorname{Cov}_C(s_x\cdot s_y,s_i\cdot s_j).
                                                                         \tag{4}
$$
不同分量的项因旋转不变性和独立性恰好相消，这一步不要求内部无圈。

对所列的 $N$，$K_C^{ij}$ 逐项非负。$N=1$ 直接是 [Ising 的跨组 Wick 界](../../os/cluster.md#回到-ising保留常数-1)。对 $N=2,3,4$，用[正交分量比较](../../os/cluster.md#分量不等式)及[两块比较](../../os/vector/cluster.md#常数-1-的范围)。四个带号标签的球面矩张量有三种配对系数 $w_{xy|ij},w_{xi|yj},w_{xj|yi}$。例如第一个系数等于
$\mathbb E_C[s_x^1s_y^1s_i^2s_j^2]\le G_{xy}G_{ij}/N^2$。
其余两个同样估计，而
$$
      \mathbb E_C[(s_x\cdot s_y)(s_i\cdot s_j)]
        =N^2 w_{xy|ij}+N(w_{xi|yj}+w_{xj|yi}).
$$
代入即证。于是 (4) 可只保留 $i=j$，此时
$K_C^{ii}=G_{\cdot i}G_{\cdot i}^{\mathsf T}$ 用分量内的列。又
$$
    |(G f)_i|\ge g_C \sum_{x\in C}|f_x|\ge g_C\sqrt{F_C},
        \qquad M_C\le |C|\sum_{i\in C}P_{ii}
$$
由同号和 $|P_{ij}|\le\sqrt{P_{ii}P_{jj}}$ 得到。这给出 (3) 第二式。

## 积律下的矩

以 $V_C,W_C,H_C$ 表示 $V,W,H$ 中由 $C$ 的源或跨割边产生的部分。设 $I$ 为若干分量的并，$V_I=\sum_{C\subset I}V_C$，$M_I=\sum_{C\subset I}M_C$。对 $k\ge1$，
$$
 \begin{aligned}
      \mathbb E_0 |V_I|^{2k} &\le ((2k-1)!!)^2 M_I^k,\\
      \mathbb E_0 |W_C|^{2k} &\le (2k-1)!! F_C^k,\\
      \mathbb E_0 |H_C|^{2k} &\le (2k-1)!! (F_C M_C)^k.
 \end{aligned}                                                        \tag{5}
$$
所需输入是每一侧任意 $2k$ 个基分量的零场矩非负且至多为所有腿改为同一轴的矩，再用单轴 Wick 上界。前一步来自球面配对的非负系数，后一步见[两轴与 Ising 的比较](../../os/cluster.md)及[三、四分量的单轴上界](../../os/vector/cluster.md#常数-1-的范围)。每对同轴腿在上界中给点积核除以 $N$。

具体地，展开 $V_I^{2k}$，$2k$ 条跨割边的坐标共有 $N^{2k}$ 种选择，恰与两侧共 $2k$ 对腿的分母相消。两份 Wick 配对合成若干交替圈。长度 $2l$ 的圈在求和后给
$\operatorname{tr}((G_{II}P_{II})^l)\le M_I^l$，由半正定矩阵 $G_{II}^{1/2}P_{II}G_{II}^{1/2}$ 的特征值非负即得。每种配对组合至多给 $M_I^k$，证得首式。后两式同理，每一个点积引入 $N$ 种选择并消去一个分母。$W_C,H_C$ 的自旋系数各自同号，且
$$
       f_C^{\mathsf T} G_C P_{CC} G_C f_C\le F_C M_C .
$$
这就得到 (5)。

## 条件均值从三阶开始

以下所有范数均在积律下取。若 $F_C=0$ 则该分量的 $W_C,H_C$ 皆为零。若 $M_C=0$ 则该分量无跨割边，贡献正好相消。对其余分量置
$$
  V'_C=V_C/\sqrt{M_C},\qquad W'_C=W_C/\sqrt{F_C},\qquad
  H'_C=H_C/\sqrt{F_C M_C}.
$$
以 $\mathbb E_C$ 表示只在自由分量 $C$ 上积分，保留整个 $S$。定义复变量 $z$ 的函数
$$
 \begin{aligned}
  R_C(z)&=W'_C-z H'_C/N,\\
  q_C(z)&=\mathbb E_C[e^{zV'_C}(1-R_C(z)\cdot R_C(z))],\\
  m_C(z)&=\mathbb E_C[e^{zV'_C}R_C(z)] .
 \end{aligned}
$$
复参数下点积作双线性延拓。翻转 $C$ 上所有自旋可见 $q_C$ 偶、$m_C$ 奇。又
$\mathbb E_C(W_C V_C)=H_C/N$，所以 $q_C$ 从二阶开始而 $m_C$ 从三阶开始。

取 $\rho=1/8$。对任意归一化 $X=V_I/\sqrt{M_I}$，由 (5) 及
$((2k-1)!!)^2/(2k)!\le1$，有
$$
      \mathbb E_0 e^{a|X|}\le 2\mathbb E_0\cosh(aX)
                         \le 2/(1-a^2)\qquad(0\le a<1).
$$
因此当 $|z|\le\rho$ 时，$\|e^{zX}\|_p\le2$ 对 $p=2,3,4,6$ 都成立。用 (5)，
$\|R_C(z)\|_8\le(1+\rho)105^{1/8}$，
$\|R_C(z)\|_6\le(1+\rho)15^{1/6}$。由条件 Jensen 和 Hölder，
$$
           \|q_C(z)\|_2\le12,\qquad \|m_C(z)\|_3\le6.
$$
对于分量并 $I$ 也记 $Z_I=\mathbb E_I e^{V_I}$。相应的归一化解析函数
$\mathbb E_I e^{z V_I/\sqrt{M_I}}$ 为偶函数，常数项一，在该圆盘上 $L^2,L^3$ 范数均至多二。$M_I=0$ 时取常数一。

置 $b_C=\sqrt{M_C}/\rho$，$b=\sqrt M/\rho\le1/2$。在 $z=\sqrt{M_C}$ 处取 $q_C,m_C$ 的值，以下省略自变量。用 $q_{C,2}$ 表示此处 $q_C$ 的二阶项。对上述范数使用 Cauchy 系数估计，按奇偶次幂求和，有
$$
 \begin{aligned}
  \|q_{C,2}\|_2&\le 12 b_C^2,&
  \|q_C-q_{C,2}\|_2&\le16 b_C^4,&
  \|m_C\|_3&\le8 b_C^3,\\
  \|Z_I\|_2,\ \|Z_I\|_3&\le2,&
  \|Z_I-1\|_2&\le3 b^2 .
 \end{aligned}                                                         \tag{6}
$$
例如去掉二阶后的偶次项之和至多 $12 b_C^4/(1-b_C^2)$。这些估计也可逐点作 Cauchy 圆积分后取范数。

## 分量相加

给定 $S$ 后，积律下的各 $C$ 仍独立，故按有序异分量对求和，
$$
 \Phi=
   \sum_C F_C\mathbb E_0[q_C Z_{D\setminus C}]
   -\sum_{C\ne C'}\sqrt{F_C F_{C'}}\,
        \mathbb E_0[m_C\cdot m_{C'} Z_{D\setminus(C\cup C')}].
$$
第二项没有二阶项。由 (6)，第一项去掉 $Q_2$ 后绝对值至多
$$
   \sum_C F_C(32 b_C^4+36 b_C^2 b^2)\le68 b^2\sum_C F_C b_C^2.
$$
第二项绝对值至多
$$
   128\left(\sum_C \sqrt{F_C}\,b_C^3\right)^2
     \le 128\left(\sum_C F_C b_C^2\right)\left(\sum_C b_C^4\right)
     \le32 b^2\sum_C F_C b_C^2 .
$$
因此 (3) 第一式成立，因为 $100\rho^{-4}<2^{19}$。在 (1) 下 $\Phi\ge0$，除以 $\mathbb E_0 e^V>0$ 便是 (2)。
