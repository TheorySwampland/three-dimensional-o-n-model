# 按保留分量分摊的整体正源延拓

**研究推导，待复核。** 任意有限零场铁磁 XY 图，单位复自旋、独立 Haar 先验，边作用 $2T_{xy}\operatorname{Re}(z_x\bar z_y)$，$T_{xy}\ge0$。保留集 $D$ 分为互相没有边的块 $D_j$，删除集为 $S$，各块和 $S$ 的内部图任意。这里的结果允许割的总秩、总耦合以及各块弱相互作用参数的和无界。对一个完整的保留连通分量仍要计算这一个分量的参数。

## 结论

写 $T_j=(T_{is}:i\in D_j,s\in S)$，$B_j=G^{D_j}$ 为各自由块点积核，$H=G_{SS}$ 为**全图**在 $S$ 上的点积核，$A=G^S$ 为 $S$ 自由点积核。取
$$
 W_j=\sum_{i\in D_j}w_i z_i,\qquad v_j=T_j^{\mathsf T}B_j w|_{D_j}.
$$
每块内系数实且同号，块间可换号。没有源或没有出边的块略去，计算 $H$ 时仍留在全图中。对 $S$ 上正定矩阵 $C$ 记
$$
 \begin{gathered}
 L_j=T_j^{\mathsf T}B_j T_j,\qquad M_j(C)=\operatorname{tr}(L_j C),
 \qquad P_j(C)=\operatorname{proj}_{\operatorname{im}(C^{1/2}T_j^{\mathsf T})},\\
       \Lambda(C)=\left\|\sum_j M_j(C)^2 P_j(C)\right\|_{\rm op}.
 \end{gathered}                                                     \tag{1}
$$
有绝对常数 $c>0$，使
$$
 \boxed{\quad \Lambda(H)\le c
  \ \Longrightarrow\
  \mathbb E\left|\sum_j(W_j-v_j^{\mathsf T}z_S)\right|^2
                      \le \mathbb E_D\left|\sum_j W_j\right|^2 .\quad} \tag{2}
$$
$\mathbb E_D$ 指保留侧自由律。这个预测只用两个集合之间的边及各保留块的自由二点。对非负源预测系数非负。故 (2) 蕴含[整体正源的变分比较](../../large-charge/obstacleloss.md#整体删除)，试探势可变号。

也可只检查两个自由侧。下面条件中的和取遍**所有**有出边的块。令
$$
 \rho=\left\|\sum_j A^{1/2}L_j A^{1/2}\right\|_{\rm op}.
$$
则 (2) 中的结论也成立于
$$
             \rho<1,\qquad
             \Lambda(A)\le c(1-\rho)^4 .                             \tag{3}
$$
特别地，若各 $T_j$ 的秩至多一，$\Lambda(A)\le \rho\max_j M_j(A)\le\rho^2$，故只要 $\rho$ 小于绝对常数即可。对**独立保留点**可将范围扩大到 $\rho\le1$，见[单点情形](feedback.md)。

[任意秩弱割比较](../../embedding/association/port-center.md)的直接条件是 $\sum_j M_j(A)$ 小。这里将该文用于逐块的方差余量。块间的交叉项有确定符号，可同时放到同一个高斯空间估计。关键在于每个块留下的函数至少有三条外腿，且它在高斯空间只依赖于 (1) 所指的子空间。

## 一个块的未归一误差

先令 $w_i\ge0$，暂省块号。以自由块的期望定义
$$
 \begin{gathered}
 X_s=\sum_i T_{is} z_i,\qquad G(P,Q)=\mathbb E_D P\bar Q,\qquad
 \mathcal A(P,Q)=G(W,P)G(W,Q)-\tfrac12\mathbb E_D W^2\bar P\bar Q ,\\
 \mathcal A_{st}=\mathcal A(X_s,X_t),\qquad
 \tau(C)=\operatorname{tr}(\mathcal A C).
 \end{gathered}
$$
这里 $P,Q$ 是块内实系数单荷线性式。$L_{st}=G(X_s,X_t)$ 与 $\mathcal A$ 均半正定且逐项非负，后者由[开迹 Gram 表示](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)。给定外侧复向量 $y$，置
$$
   V=\sum_s X_s\bar y_s,\qquad
   P_0(y)=\mathbb E_D e^{V+\bar V},\qquad
   U(y)=\mathbb E_D[(v^{\mathsf T}y-W)e^{V+\bar V}].
$$
$U$ 关于 $y,\bar y$ 的 Taylor 系数均非负。事实上按次数分为 $U=\sum_{n\ge1}U_n$，$U_n$ 的正、负次数为 $n+1,n$。对应于 $n$ 枚 $P$ 腿和 $n+1$ 枚 $Q$ 腿的多线性读数，除以 $n!(n+1)!$ 前为
$$
 D_n(\mathbf P;\mathbf Q)=
 \sum_{k=1}^{n+1}G(W,Q_k)
       \mathbb E_D\prod_l P_l\!\prod_{r\ne k}\bar Q_r
        -\mathbb E_D W\prod_l P_l \prod_r \bar Q_r .                  \tag{4}
$$
每枚腿系数非负时，(4) 非负由[指定端头的配对](../../large-charge/feedback.md#一个指定端头的配对)。$n=0$ 时为零。

设 $C=R R^{\mathsf T}$，$R$ 实且逐项非负，$\zeta$ 为相应列数的标准圆复高斯向量。下文用到
$$
       \boxed{\quad
        \|U_n(R\zeta)\|_2
           \le K^n \sqrt{\tau(C)}\, M(C)^n
              \qquad(n\ge1),\quad}                                  \tag{5}
$$
$K$ 是绝对常数。给出细节以保留秩无关性。

在 (4) 的全部位置取同一非负线性式 $P$，写 $h=G(P,P)$，$a=\mathcal A(P,P)$。由[秩一割的二元铅笔](../../large-charge/obstacleloss.md#条件均值随半径的变化)，
$f(t,s)=\mathbb E_D e^{tP+\bar P+sW}$ 可由 $\det(I+tB+sJ)$ 逼近，$B,J\succeq0$，常数项归一为一，固定阶导数收敛。此处 $B,J$ 只是局部铅笔矩阵。在 $B$ 的本征基下写本征值为 $b_k$，取 $g=\operatorname{tr}J$。对于有限铅笔 $f_*$，
$$
  g f_*(t,0)-\partial_s f_*(t,0)
           =\sum_k J_{kk}\,t b_k\prod_{l\ne k}(1+t b_l).
$$
其 $t^n$ 系数至多为
$\sqrt{\operatorname{tr}J^2}(\operatorname{tr}B)^n/(n-1)!$。三项 $\operatorname{tr}J,\operatorname{tr}J^2,\operatorname{tr}B$ 的极限依次为 $G(W,P),a,h$，由对数一、二阶导数得到。因此
$$
   D_n(P,\ldots;P,\ldots)
       \le \frac{n!(n+1)!}{(n-1)!}\,\sqrt a\,h^n .                  \tag{6}
$$

现在令 $Y_k=\sum_s R_{sk}X_s$，
$d_k=\sqrt{G(Y_k,Y_k)}$，$a_k=\sqrt{\mathcal A(Y_k,Y_k)}$。各 $Y_k$ 的系数非负，$d_k=0$ 的忽略。给定 $2n+1$ 个标签 $k_l$，取 $P=\sum_l Y_{k_l}/d_{k_l}$。按多线性展开，(6) 左端至少包含给定读数除以 $\prod_l d_{k_l}$ 后的 $n!(n+1)!$ 份，重合标签仍按位置记数。两种半范数的三角不等式给出
$$
 D_n(Y_{k_1},\ldots;Y_{k_{n+1}},\ldots)
 \le \frac{(2n+1)^{2n}}{(n-1)!}
          \sum_l a_{k_l}\prod_{r\ne l}d_{k_r}
 \le K^n n!\sum_l a_{k_l}\prod_{r\ne l}d_{k_r}.                    \tag{7}
$$
取独立标准实高斯 $\xi_k$。计算 $U_n(R\zeta)$ 的平方范数时，复 Wick 配对是把 $\zeta_k,\bar\zeta_k$ 都换成 $\xi_k$ 后实 Wick 配对的子集。系数均非负，故可先如此放宽，再逐项代入 (7)。得到的实多项式系数上界为
$$
              \frac{K^n}{n!}\,(a\cdot \xi)(d\cdot\xi)^{2n}.
$$
其平方期望至多为
$K^{2n}(4n+1)!!\,\|a\|^2\|d\|^{4n}/(n!)^2$。吸收至多指数级的阶乘比，用 $\|a\|^2=\tau(C),\ \|d\|^2=M(C)$ 即得 (5)。

## 共同外侧

分别把 $W_j$ 换成块内系数绝对值所给的线性式，后面的 $U_j,\tau_j$ 也按此取。令 $Y_j=W_j-v_j^{\mathsf T}z_S$ 表示换号后的残差。对 $j\ne k$，先去掉两个块，在剩余图上写期望为 $\mathbb E_{-j,-k}$。直接积分有
$$
  0\le \mathbb E Y_j\bar Y_k
    =\frac{\mathbb E_{-j,-k} U_j(z_S)\overline{U_k(z_S)}}
           {\mathbb E_{-j,-k} P_{0j}(z_S)P_{0k}(z_S)} .             \tag{8}
$$
分子非负来自 (4) 和外侧字期望非负。分母至少一。对 $C$ 只要求下列性质。

* $C$ 正定且有逐项非负的实分解 $R R^{\mathsf T}$。
* $H\le C$ 逐项成立。

由 [Wick 上界](../../large-charge/feedback.md#一个指定端头的配对)以及删点后外侧二点至多为 $H$，(8) 分子至多为 $\mathbb E U_j(R\zeta)\overline{U_k(R\zeta)}$。以下设 $\max_j M_j(C)$ 足够小。用 (5) 逐阶取极限即可，所有 Taylor 级数在自旋取值范围内也绝对收敛。于是
$$
                \sum_{j\ne k}\mathbb E Y_j\bar Y_k
              \le \left\|\sum_j U_j(R\zeta)\right\|_2^2 .            \tag{9}
$$

写 $\zeta=(\xi+\mathrm i\eta)/\sqrt2$，对标准实高斯坐标 $(\xi,\eta)$ 求梯度。总荷一保证 $U_{j,n}$ 均值为零。实高斯正交 Hermite 展开给次数至多 $l$ 的多项式 $f$ 以
$$
       \operatorname{Var}(f)\le \mathbb E\|\nabla f\|^2
                          \le l\,\mathbb E|f|^2 .
$$
确实，标准化的一元 Hermite 多项式求导把第 $r$ 阶送到第 $r-1$ 阶乘 $\sqrt r$，对乘积基求和恰在每阶平方范数前乘总次数。因此 (5) 给出
$$
  \|\nabla U_j(R\zeta)\|_2\le
     \sum_{n\ge1}\sqrt{2n+1}\,K^n\sqrt{\tau_j(C)}M_j(C)^n
     \le K'\sqrt{\tau_j(C)}M_j(C).
$$
梯度的两部分各在 $\operatorname{im}(R^{\mathsf T}T_j^{\mathsf T})$ 的复化内。因为 $R^{\mathsf T}C^{-1/2}$ 是等距嵌入，对这些子空间的正交投影与 (1) 只差同一个等距变换。对任意取自这些子空间的向量 $b_j$，由对偶和 Cauchy–Schwarz，
$$
          \left|\sum_j b_j\right|^2
               \le \Lambda(C)\sum_j M_j(C)^{-2}|b_j|^2 .
$$
将它用于梯度并作高斯方差估计，先截断再取极限，(9) 右端至多为
$$
                     K'^2\Lambda(C)\sum_j\tau_j(C).                \tag{10}
$$

## 逐块支付

令 $H_j$ 为只去掉 $D_j$ 后的外侧在 $S$ 上的二点。由单块[任意秩弱割比较 (1)](../../embedding/association/port-center.md#结论)，若 $M_j(C)$ 充分小，则
$$
    \mathbb E_D|W_j|^2-\mathbb E|Y_j|^2
                              \ge \tfrac14\tau_j(H_j).             \tag{11}
$$
这里 $H_j\le H\le C$ 逐项成立。所引比较中的单块配分比至多 $1/(1-M_j(H_j))\le 2$。事实上对两侧自由律分别用复 Wick 上界后，该比值至多为两侧换成相同二点的独立圆复高斯的配分比，即
$\det(I-H_j^{1/2} L_j H_j^{1/2})^{-1}$。非负本征值之和小于一时，行列式至少为一减去该和。

先取 $C=H$。非负分解来自[实坐标簇](../../embedding/association/port-center.md#两色簇与实自旋矩)，即条件于两坐标绝对值后对符号作 FK 分解，$H$ 是非负簇向量的外积平均。有限维中将向量单位化并用凸包即可取有限列。由[两次配对比较](../../large-charge/feedback.md#矩阵夹逼)分别在割的两侧使用，有
$$
                  0\le H-H_j\le H_j L_j H
$$
逐项成立。乘上 $\mathcal A_j$ 取迹，利用逐项非负，
$$
 \begin{aligned}
  \tau_j(H)-\tau_j(H_j)
      &\le \operatorname{tr}(\mathcal A_j H_j L_j H)\\
      &\le\sqrt{\tau_j(H_j) M_j(H_j)\tau_j(H) M_j(H)}
       \le M_j(H)\tau_j(H).
 \end{aligned}                                                       \tag{12}
$$
第二行对 $\mathcal A_j^{1/2} H_j L_j^{1/2}$ 与 $\mathcal A_j^{1/2} H L_j^{1/2}$ 用矩阵 Cauchy–Schwarz，并用半正定矩阵乘积的迹至多为两迹之积。由 (1)，$\max_j M_j(H)^2\le\Lambda(H)$。故取充分小的 $c$，(11) 之和吸收 (10)。不同块换号只会减少 (8) 的总贡献，保留侧自由时各块独立且均值为零，证明 (2)。

## 只用自由侧

令 $L=\sum_j L_j$，按 (3) 取
$$
          C=A^{1/2}(I-A^{1/2} L A^{1/2})^{-1}A^{1/2}.
$$
对整个割的两侧用同一配对比较，得到 $H\le A+A L H$ 逐项成立。因 $\rho<1$，迭代得 $H\le C$ 逐项成立。$C$ 也有非负分解。确实写 $A=R_0 R_0^{\mathsf T}$，$R_0\ge0$，则
$$
        C=R_0(I-R_0^{\mathsf T} L R_0)^{-1}R_0^{\mathsf T}.
$$
中间矩阵的正平方根有非负系数幂级数，故逐项非负。

按半正定序 $A\preceq C\preceq A/(1-\rho)$，因此
$$
     M_j(C)\le M_j(A)/(1-\rho),\qquad
     \tau_j(C)\le\tau_j(A)/(1-\rho)\le\tau_j(H_j)/(1-\rho).
$$
最后一步用 $A\le H_j$ 及 $\mathcal A_j\ge0$ 逐项成立。再有
$$
                  \Lambda(C)\le \Lambda(A)/(1-\rho)^3 .
$$
具体地，$U=C^{1/2}A^{-1/2}$ 将 (1) 中 $A$ 的各子空间送入 $C$ 的相应子空间且为满射，最小奇异值至少一，故 $P_j(C)\preceq U P_j(A) U^{\mathsf T}$。使用 $\|U\|^2\le1/(1-\rho)$ 即得。现在 (3) 保证各块 $M_j(C)$ 一致小，且 (11) 仍能吸收 (10)。这证明只用自由侧的结论。

若 $T_j$ 秩一，则 $A^{1/2}L_j A^{1/2}=M_j(A)P_j(A)$，得到 (3) 后的断言。作为例子，取 $n$ 个不相连的保留块，每块经一个秩一割接到独立的一组出口，固定每块 $M_j(A)=m>0$ 充分小。此时 $\Lambda(A)=m^2$，$\rho=m$，旧的总迹条件却须估计 $nm$。可在各组出口间加上足够弱的正边使整个图连通，各严格条件都保留。也允许各块共享出口，例如每个独立保留点都以 $T=n^{-1/3}$ 接到同一个出口时，$\Lambda(H)=n^{-1/3}$，总迹与 $\rho$ 都是 $n^{1/3}$。

本论证不拆开有内部边相连的同一个大块。对[正源障碍 (15)](../../large-charge/positiveobstacle.md#与随机删点的关系)，三维临界盒的有源部分可能构成单一大块，本文没有把它的跨割误差降到所需尺度。
