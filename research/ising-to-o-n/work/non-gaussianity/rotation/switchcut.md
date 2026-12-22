# Wick 比较中两份实二次读数共用截断

**研究推导，待复核。** 在[实向量场的配对路](../../continuity/real-wick.md#被标记的一条路)上加一份平方多项式。目标是控制给定外部自旋后的协方差，误差只付完整磁窗和整桥时间。见[格距极限的应用](truncate.md)。

## 有限图

取单位球面自旋，边作用 $s_i^{\mathsf T}L_{ij}s_j$，$\|L_{ij}\|_{\rm op}\le J_{ij}$，$J_{ij}\ge0$，无自环。加任意实线性场，记原期望 $\langle\cdot\rangle$。设
$$
 \begin{aligned}
       D(x)&=\sum_i v_i\,x_i^{\mathsf T}T_i x_i,\quad
                v_i\ge0,\quad T_i=T_i^{\mathsf T},\quad
                         \|T_i\|_{\rm op}\le1,\\
       F(x)&=\sqrt2\sum_i l_i\cdot x_i,\qquad
       H(x)=\sqrt2\sum_i w_i\cdot x_i,\qquad
       Q_j(z)=\sum_{a=0}^j z^a/a! .
 \end{aligned}
$$
$F,H$ 为任意两个实磁窗。$D,F,H$ 未写自变量时用实际自旋。取 $u\ge0$，$K$ 非负偶数，$Q=Q_K(uD/2)$，$Q>0$。用 $\operatorname{Cov}_{Q^2}$ 表按 $Q^2$ 归一重权后的协方差。

用 $d\mu$ 表两端窗 $|l|,|w|$ 的标量普通桥，含上述两份 $\sqrt2$。走路用 $J$，不许接场，余图用原矩阵和原场。按[绝对时间](../traceaxis/active.md#普通链的绝对时间)逐点扣量，令 $T_i^\gamma$ 为桥留下的扣量，$q_i=1-T_i^\gamma$，$L=\sum_i v_i T_i^\gamma$。$d\mu$ 含余图配分和原图分母。即使矩阵有负项，余图仍为实配分，桥非负。$\langle\cdot\rangle_q$ 在实际半径 $\sqrt q$ 上读，$D$ 中也用实际半径。

记 $c_a=(u/2)^a/a!$，并置
$$
     N_a(B)=\langle B^2 D^{2a}\rangle^{1/2},\qquad
     R_{j,a}=\left(\int \frac{L^j}{j!}
                                 \langle D^{2a}\rangle_q\,d\mu\right)^{1/2}.
$$
则
$$
 \boxed{\quad
     \langle Q^2\rangle |\operatorname{Cov}_{Q^2}(F,H)|
         \le\sum_{j=0}^K u^j\int \frac{L^j}{j!}
                         \langle Q^2\rangle_q\,d\mu
                         + E_0+E_1 ,
       \quad}                                                       \tag{1}
$$
其中
$$
 \begin{aligned}
     E_0&=\tfrac12\sum_{\substack{0\le a,b\le K\\a+b>K}}
               c_a c_b\big[N_a(1)N_b(FH)+N_a(F)N_b(H)\big],\\
     E_1&=\sum_{j=0}^K u^j
         \sum_{\substack{0\le a,b\le K\\a+b+j>K}}
                         c_a c_b R_{j,a}R_{j,b}.
 \end{aligned}                                                       \tag{2}
$$
$K=0$ 即原来的比较。把 $D$ 当附加标签来展开时，交替路若在只用掉一腿的张量处停止，对剩下的单点磁腿作绝对值通常会损失尺度。本页先在两个完整张量因子上按**总次数**取截断，二次标签只能作为路的内部点出现。

## 高斯槽与实内积

用[球面逼近](../../continuity/real-wick.md#由实高斯回到球面)的记号，先给每点 $m$ 个带编号的槽，投影到原点的映射为 $\pi$。令 $x$ 为均值 $b$、协方差 $G/2$ 的实高斯向量表，
$$
 G=(mI-L_{\rm mat}/2)^{-1}=\mathcal H\mathcal H^{\mathsf T},
 \qquad C=(mI-J/2)^{-1}=AA^{\mathsf T},\qquad
                 \|\mathcal H_{i r}\|_{\rm op}\le A_{i r}.
$$
$L_{\rm mat}$ 是边矩阵，$b$ 是将实场完成平方得到的均值，$m$ 足够大。对槽集 $S$ 写
$$
             p_S=\bigotimes_{a\notin S}x_{\pi(a)},\qquad
             p=p_\varnothing,\qquad Z_0=\mathbb E\|p\|^2 .
$$
$\|p\|^2$ 乘高斯律再归一即带 Gamma 半径的球面模型。以 $\langle\cdot\rangle_m$ 表其期望，$\mathbb E$ 保留为未乘槽权的高斯期望。

以下使用[自适应 Wick 泛函 (4) 和逐槽交换 (7)](../../dimer-hit/color-wick.md)。具体写 $x=b+\mathcal H g/\sqrt2$，$g$ 为标准实高斯表。对任意实多项式张量 $V$，把 $g$ 换成标准圆复高斯 $\zeta$，先施行
$\mathcal W=\exp(\sum\partial_{\zeta_{ir}}^2/2)$。两个张量的实高斯内积等于变换后的复高斯内积，由 Wick 展开，内部和跨份的三种收缩均是单位阵。记 $[V]=\lambda(\mathcal W V)$，$\lambda$ 是该文的随机线性泛函。它对每个 $V$ 都满足
$$
                \mathbb E_\lambda\|[V]\|^2=\mathbb E\|V\|^2 .
                                                                    \tag{3}
$$
选择 $\lambda$ 保持 $pQ$ 与 $pQ(F-c)$ 经过 $\mathcal W$ 后的实内积逐样本为零，
$$
             c=\frac{\mathbb E[\|p\|^2Q^2 F]}{\mathbb E[\|p\|^2 Q^2]} .
$$
写 $P=[pQ],\ U=[pQF],\ V=[pQH],\ W=[pQFH]$。逐样本按 $P,U-cP$ 选取交换双线性型 $\mathfrak B$，其范数至多一。则
$$
  \mathfrak B(P,W)-\mathfrak B(U,V)
        =\langle P,W\rangle+\langle U,V\rangle-2c\langle P,V\rangle .
                                                                    \tag{4}
$$
右侧实部的平均恰是
$2 Z_0\langle Q^2\rangle_m\operatorname{Cov}_{m,Q^2}(F,H)$。这里用磁窗乘法，未对 $Q$ 作微分。以下对左侧作逐样本上界，所得上界不用 $\mathfrak B$ 的选取。

## 先换成共同截断

在 (4) 左侧的每个双线性型中，保留两个 $p$，以及原来的外端位置。把两份 $Q$ 展开，只保留 $a+b\le K$ 的项。被删项的绝对值由两份范数乘积控制，按 (3) 和 Cauchy 求平均，除以 $2Z_0$ 恰好由 (2) 中的 $E_0$ 控制，暂以 $\langle\cdot\rangle_m$ 计算。这一步的每个误差项中，磁窗 $F,H$ 的求和都在取范数以内。

固定 $\lambda$ 的一次实现，$[\,\cdot\,]$ 在任意一个多项式上都是 Wick 求和，未配点取同一个复向量表，配对边取同一个复对称块阵
$$
     B_{ij}=\tfrac12\sum_r
          \mathcal H_{ir}(I+\Omega_r)\mathcal H_{jr}^{\mathsf T},
                  \qquad \|B_{ij}\|_{\rm HS}\le C_{ij} .            \tag{5}
$$
这是[实相位的选取](../../continuity/real-wick.md#一个相位)，适用于任意多项式，不要求每个原点只出现一次。相同坐标的各出现仍带编号。

在共同截断内，任意总次数 $n\le K$ 的二次标签取 $n$ 个编号，每个可在两份 Wick 求和中任选一份，系数为 $(u/2)^n/n!$。这正是二项式展开。把两份匹配叠合，并把每个普通槽上的两根腿视为一个顶点。这两根腿分居两份。每个二次标签也有两根腿，但同在一份，内部用 $v_i T_i$ 连接。两枚外端各有一根腿。

若两外端不在同一个连通分量，交换含 $F$ 的整个分量所用的两份编号。普通槽交换其张量因子，所有在该分量中的二次标签改换所属份。由 (5) 两份的未配向量、配对边相同，新的标签分配仍被计入且系数不变。$\mathfrak B$ 对任意部分普通槽交换不变，故这一项恰好在 (4) 两项间消去。交换只要求二次标签**总数**不变，单份截断一般没有这个性质。

## 连通路

余下项中两外端由一条路相接。路过普通槽时换份，路过二次标签时不换。它们的编号沿路没有重复，位置允许重复。$H$ 在第二份，故从 $H$ 出发以后，整条路在哪份行进和它来自 (4) 的哪一项都已确定。假设用了 $j$ 个二次标签。每个这样的标签有两种腿次序，因子二与 $u/2$ 中的分母消去。$n$ 个标签在路上依次选出 $j$ 个有 $(n)_j$ 种方法，系数 $1/n!$ 留下 $1/(n-j)!$。所以路外两份的二次标签仍以 $c_a c_b$ 为系数，范围变为 $a+b\le K-j$。

固定这条路及它的各个位置，普通槽集为 $S$。路上的块张量在每一份中是若干条连续边乘积，中间按 $T_i$ 收缩，到普通槽时为该槽留下一个指标。每段的 Hilbert–Schmidt 范数或向量范数由沿段各边的 $C_{ij}$ 之积乘端点范数控制，因为 $\|T_i\|_{\rm op}\le1$。无普通槽时用同一乘积上界控制一个标量。故两份路上张量范数的乘积至多
$$
             2 |l_{\rm end}|\,|w_{\rm start}|\,
                \prod_{\text{边 }ij} C_{ij}
                    \prod_{\text{二次内点 }i} v_i .
                                                                    \tag{6}
$$
两端的 $\sqrt2$ 给前因子二。$u^j$ 另计。路外每一份的完整 Wick 和是 $[p_S D^a]$ 或 $[p_S D^b]$，在路上固定后不再与路上的腿配对。

在路外将 $a+b\le K-j$ 的和补成 $a,b\le K$ 的矩形，再用 $\mathfrak B$ 的范数界。由 (6) 取出路上因子后，矩形项只需 $\|[p_S Q]\|^2$，补入项只需
$$
            \sum_{\substack{0\le a,b\le K\\a+b+j>K}}
                    c_a c_b \|[p_S D^a]\|\,\|[p_S D^b]\| .
$$
用 (3) 取平均。补入项在所有相同 $j$ 的路上连同路权用一次 Cauchy。除以 $2 Z_0$ 后，(6) 的二消去，剩下标量路加 $j$ 枚有序二次内点，路外是删槽后的 $\mathbb E\|p_S\|^2 Q^2$，补入项两边则分用 $\mathbb E\|p_S\|^2 D^{2a}$ 与 $\mathbb E\|p_S\|^2 D^{2b}$。

## 路权和绝对时间

说明上节最后的每一份路和。对 $B(x)$ 取多项式 $Q^2,D^{2a}$ 或 $D^{2b}$。从 $|w|$ 到 $|l|$ 读标量路，每条边权 $C_{ij}$，内部按任意次序经过互异普通槽 $S$ 和 $j$ 枚二次内点，后者各乘 $v_i$。同乘
$Z_0^{-1}\mathbb E[\|p_S\|^2 B(x)]$ 后求和，就是带 Gamma 半径时的
$$
                      \int L^j\langle B\rangle_q\,d\mu/j! .
                                                                    \tag{7}
$$
这里 $q$ 从当时的实际平方半径扣量。核对系数可给每个普通槽加变量 $t_a$，以 $T$ 表对应位置上 $t_a$ 之和的对角矩阵。给高斯积分乘 $\exp(\sum_i T_{ii}|x_i|^2)B(x)$，另乘
$$
                |l|^{\mathsf T}
                      (mI-J/2-T-z\operatorname{diag}v)^{-1}|w|.
$$
取 $[z^j\prod_a t_a]$，按 $T,z$ 展开逆矩阵正是上节的路和。直接按 $J$ 展开则标量路只走普通边；$B(x)$ 始终留在其余部分。标量路在位置 $i$ 每次停留贡献 $(m-T_{ii}-zv_i)^{-1}$，对应平方半径 Laplace 变量下的时间积分。故实际时间上乘 $e^{zL}$，取系数给 $L^j/j!$。也可沿[标记路的高斯识别](../../continuity/real-wick.md#由实高斯回到球面)在标量路上单独加这份势。路外的多项式不参与任何标量路连接。

最后固定有限图和 $K$，令 $m\to\infty$。独立 Gamma 平方半径形状 $m+N/2$、率 $m$，趋于一。所有多项式项、带路项及这些项的归一分母按[同一球面逼近](../../continuity/real-wick.md#由实高斯回到球面)通过极限。多出来的固定阶权只增加半径的固定幂，因 $L\le\sum_i v_i |x_i|^2$；实指数与边展开仍有绝对可积上界。于是 (7) 中 $q$ 回到 $1-T^\gamma$，(4) 两端付出的两次补偿恰给 (1)、(2)。
