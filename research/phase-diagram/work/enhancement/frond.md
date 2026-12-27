# 一批纵向场与各分量的奇偶标记

研究推导，待复核。接[森林上的纵向字](lace.md)和[双副本](../anisotropy/replica.md)。有限三、四分量各向同性单位球面铁磁图，$S$ 上有度数、入射强度和场的上界，指定一片生成森林，树边强度有正下界，场 $h\ge0$。允许各树分隔任意远。$F$ 为非负系数纵向多项式，各处次数任意。记
$$
          B_i=\operatorname{Cov}(F,X_i^2),\qquad
          D_A=\operatorname{Cov}\Big(F,\prod_{j\in A} X_j\Big) .
$$
此前 $d_i=(N-2)B_i/(N-1)$。每棵树任选一个根，根集记为 $R$。定义
$$
       \mathcal D_R(F)=
               \max_{i\in S} B_i+\max_{A\subseteq R}D_A .
$$
空集 $A$ 贡献零。所有常数只读 $N$ 和上述局部界，不读 $F$ 的系数和次数。

## 每棵树只需至多一枚

对支在 $S$ 的任意纵向单项式 $M$，记 $R_M\subseteq R$ 为各棵有奇数枚标记的树的根。在场大小没有正底时，
$$
 \boxed{\qquad
  0\le\operatorname{Cov}(F,M)\le C^{|S|}
       \left(\max_{i\in S}B_i+\max_{A\subseteq R_M}D_A\right).
       \qquad}                                                      \tag{1}
$$
因此偶数树不必付一次响应，整批奇数树只需原图中各自至多一枚标记的全部子集，不需要在森林外接出很长的路。只有一棵树时，同型结论另见[纵向标记的硬钉证明](../rim/parity.md)。多棵树一般不能把 $D_A$ 只留到 $|A|=1$。例如两个无场独立点，$F=M=X_1X_2$，$B_i$ 和 $D_{\{i\}}$ 全为零，$D_{\{1,2\}}>0$。

证明时只在 $R_M$ 上给各根添一单位场，记 $H=\sum_{j\in R_M}X_j$，新图带撇。因 $Z^2\operatorname{Cov}(F,M)$ 对各场有非负幂系数，
$$
      \operatorname{Cov}(F,M)
               \le e^{2|S|}\operatorname{Cov}'(F,M)
               \le C^{|S|}\max_{i\in S}B_i'.
$$
最后一步用[每棵奇数树有一枚真场](lace.md#不限制-f-的次数且允许把一枚真场当作端点)。又
$$
      B_i'=
        \frac{\operatorname{Cov}(F,X_i^2 e^H)
                    -E'[X_i^2]\operatorname{Cov}(F,e^H)}
              {E e^H}
                    \le\operatorname{Cov}(F,X_i^2 e^H).
$$
这是因为分母至少一，所减项非负。展开指数，在每个单项式中按[逐处剥尽 (2)](lace.md#先把每处次数降到零或一)剥去同位置的所有偶次幂，每处至多 $C B_j$。最后一项是 $D_A$，$A\subseteq R_M$。合计仅多 $e^{|S|}$ 的系数和，证 (1)。

## 同时改场

在整批点上将 $h_i$ 改为任意另一套非负 $h'_i$，新旧场有共同的上界。则
$$
  \boxed{\qquad
        C^{-|S|}\mathcal D_R(F)\le\mathcal D_R'(F)
                      \le C^{|S|}\mathcal D_R(F).
       \qquad}                                                      \tag{2}
$$
特别地，允许整批撤场，也允许给所有这些点同时加场。$R$ 只需每棵树各一处，且新图中还可重选。若新旧图每棵树内各有一枚场强有固定正底，可把两处 $\mathcal D$ 换成只用 $\max B_i$。若只改变部分树上的场，其余树只用偶次测试时，(1) 还可略去未改场树上的所有根。

更一般地，设 $V$ 是 $S$ 上任意实纵向多项式或绝对收敛级数，系数绝对和为 $T$。令 $E_V$ 表示按 $e^V$ 改权后的归一均值。对任意支在 $S$ 的纵向单项式 $U$ 有
$$
 \begin{aligned}
  |E_V F-E F|&\le C^{|S|} e^T (e^T-1)\mathcal D_R(F),\\
  |\operatorname{Cov}_V(F,U)|&\le
                2 C^{|S|}e^{2T}\mathcal D_R(F).                      \tag{3}
 \end{aligned}
$$
若 $V$ 每项在各棵树上都是偶次的，则第一式只用 $\max B_i$。若 $U$ 也逐树偶，第二式同样。确实两式分母均为 $E e^V\ge e^{-T}$，分子分别为
$$
        \operatorname{Cov}(F,e^V),\qquad
                   \operatorname{Cov}\big(F,(U-E_V U)e^V\big).
$$
用 (1) 后按系数绝对值求和即得，第一式可扣去指数的常数一。若 $V$ 本身系数非负，则新图的 $B_i,D_A$ 均至少为原来的 $e^{-2T}$ 倍，因为未归一协方差对这些新增系数都有非负幂级数。

对任意非负系数纵向多项式 $U$，(3) 第二行右边乘 $U(\mathbf1)$ 即可。取 $V=\sum_{i\in S}(h'_i-h_i)X_i$，则 $T\le C|S|$，把 (3) 分别在新旧两图使用得到 (2)。用 (1) 处理另一套根上的测试说明可以重选。有场正底时用[森林比较](lace.md)本身即可。

## 许多分散的偶次改动

若有 $V=\sum_\alpha c_\alpha M_\alpha$，每项 $M_\alpha$ 都能在各自的一片森林 $S_\alpha$ 上逐树配成偶数，且在所用点上有统一的局部界，令
$$
         T_*=\sum_\alpha |c_\alpha| C^{|S_\alpha|},\qquad
         B_\alpha=\max_{i\in S_\alpha} B_i.
$$
不要求不同 $S_\alpha$ 分离。允许 $c_\alpha$ 带号。当 $T_*<\infty$ 时，
$$
       |E_V F-E F|\le
               e^{T+T_*}\sum_\alpha |c_\alpha| C^{|S_\alpha|} B_\alpha .
                                                                    \tag{4}
$$
确实取指数展开中的一列因子，将相应森林作并，再在每个分量内取一棵树。积在每个新分量上仍是偶次，故可用[纵向偶次字 (1)](lace.md)。并集大小不超过各项大小之和，最大 $B$ 可用各项的 $B_\alpha$ 之和，逐次求和即给 (4)。因此代价只含实际改动的局部总量，可允许很多很弱的分散改动。
