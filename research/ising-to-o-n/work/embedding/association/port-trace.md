# 任意割的弱相互作用与荷二范数

取有限零场铁磁 XY 图，任意分割成保留侧 $D$ 与删除侧 $S$。以 $\langle\cdot\rangle_D,\langle\cdot\rangle_S$ 表示两侧的自由期望，$G,C$ 分别是两侧自由点积矩阵。跨边作用为
$$
     \sum_{i\in D,s\in S} 2 B_{is}\operatorname{Re}(z_i\bar y_s),
            \qquad B\ge0 ,
$$
$z,y$ 是两侧的单位复自旋。记
$$
       M=\operatorname{tr}(B^{\mathsf T}G B C),\qquad r=\operatorname{rank} B .
$$
以下为研究推导，待独立复核。取任意非负源 $w$ 支于 $D$，写
$$
    W=\sum_{i\in D}w_i z_i,\quad X_s=\sum_{i\in D}B_{is}z_i,\qquad
       m_0(y)=\sum_{s\in S}\langle W\bar X_s\rangle_D\,y_s .
$$

## 结论

存在绝对常数 $c>0$，若
$$
                    M\,r(r+1)\le c ,
$$
则在恢复全部跨边的期望 $\mathbb E$ 下有
$$
           \boxed{\qquad
             \mathbb E|W-m_0(y)|^2\le\langle |W|^2\rangle_D .
           \qquad}                                                    \tag{1}
$$
因此最佳线性预测也满足[正源 Schur 补比较](../../large-charge/obstacleloss.md#整体删除)。不限制图的几何或任一侧的大小，不要求侧内二点函数有一致正下界。对 $r=1$，所引文的结论更强，无需小量条件。

下面给出更精细的源依赖条件。对非负系数的单荷线性形式，记
$$
   G(U,V)=\langle U\bar V\rangle_D,\qquad
   J(U,V;P,Q)=\tfrac12\left(
        G(U,P)G(V,Q)+G(U,Q)G(V,P)-\langle UV\bar P\bar Q\rangle_D
                           \right).
$$
这里 $G$ 也用作双线性读数。定义
$$
   A_{st}=J(W,W;X_s,X_t),\qquad A(y)=\sum_{s,t}A_{st}y_s y_t,\qquad
   T=\operatorname{tr}(AC),\quad R=\|C^{1/2}AC^{1/2}\|_{\rm HS}.
$$
设 $M\le c_0$，$c_0>0$ 为充分小的绝对常数。若 $T=0$，则 (1) 成立。若 $T>0$，令
$$
                 b=\langle|A(y)|^2\rangle_S/T^2 .
$$
则有绝对常数 $c_1,C_1>0$ 使
$$
 \boxed{\quad
   Z\big[\mathbb E|W-m_0|^2-\langle|W|^2\rangle_D\big]
                \le C_1 M^2 R-c_1 b^2 T ,
 \quad}                                                                \tag{2}
$$
其中 $Z$ 是全图配分除以两侧自由配分的积。因而若 $b$ 有正下界，$M$ 的小量条件可以不含秩。式 (2) 中的 $b$ 只涉及删除侧的荷二矩，不要求 $A(y)$ 的分布为高斯。

由[四点完全正表示](../gram.md#一条跨色开迹给出的-gram-表示)，$A$ 是非负向量外积的有限和或其极限。有限维下可取至多 $k=r(r+1)/2$ 项，记为 $A=\sum_{\ell\le k} v_\ell v_\ell^{\mathsf T}$。确实，$A$ 的秩不超过 $r$，因所有标签通过 $B$ 输入。各非零外积向量都在 $A$ 的像空间中。对有限和只需在该像的对称矩阵空间中反复用线性相关消去一项，同时保留非负权。对极限可先用全维的同一消项法再取子列，向量范数由迹控制，最后在实际像中消项。因 $T\ge R$，且
$$
 \langle|A(y)|^2\rangle_S
        \ge\sum_\ell\langle|v_\ell^{\mathsf T}y|^4\rangle_S
        \ge\sum_\ell (v_\ell^{\mathsf T} C v_\ell)^2
        \ge T^2/k ,
$$
可由 (2) 得 (1)。第一步因不同项的交叉 Fourier 矩非负。若 $r=0$ 则两侧独立，直接成立。

## 条件均值与二次项

令 $V=\sum_s X_s\bar y_s$，
$$
  F=\langle e^{V+\bar V}\rangle_D,\quad
  F_i=\langle W^i e^{V+\bar V}\rangle_D\quad(i=1,2),\quad
  E=m_0 F-F_1,\quad L=F_1^2-F F_2 .
$$
$F\ge1$，$Z=\langle F\rangle_S$。按[条件方差界 (2)](port-circle.md#归结为角度上的线性预测)，对任意割均有
$$
 Z\big[\mathbb E |W-m_0|^2-\langle|W|^2\rangle_D\big]
           \le \langle |E|^2/F\rangle_S-\langle |L|/F\rangle_S .       \tag{3}
$$
下文所有 $\|\cdot\|_p$ 都只在自由的 $S$ 侧取。证明的两步是
$$
             \|E\|_2^2\le C_1 M^2 R,\qquad
             \|L\|_2\le C_2 T.                                        \tag{4}
$$
第二项的下界还利用 $L$ 的展开逐系数非负，最初一项恰为 $A(y)$，所以
$\langle L\overline{A(y)}\rangle_S\ge\langle|A(y)|^2\rangle_S$。
由[复 Wick 上界](../../sector/matching.md)逐腿展开，$F$ 的四次矩至多为
$$
 \left\langle\left\langle e^{4(V+\bar V)}\right\rangle_D\right\rangle_S
                       \le (1-16M)^{-1}.
$$
详细地，两侧独立时 $\mathbb E_0 |V|^{2n}\le(n!)^2 M^n$，因为两侧分别用复 Wick 上界，每一对排列的和分解成若干个
$\operatorname{tr}[(C^{1/2}B^{\mathsf T}G B C^{1/2})^j]$ 的乘积，各项至多 $M^j$，指数之和为 $n$。同一上界及 $A$ 的非负外积分解给
$\|A(y)\|_8\le(8!)^{1/8}T$。
因此 $T>0$ 时
$$
    b^2 T^4
          \le \langle |L|/F\rangle_S\,
                   \langle |L| F |A(y)|^2\rangle_S
          \le C_3 T^3\langle |L|/F\rangle_S .
$$
代入 (3) 即证 (2)。$T=0$ 时第一项已经为零。

以下使用 $C=UU^{\mathsf T}$，$U$ 逐项非负。这由[条件符号表示](../gram.md#条件符号)及 Edwards–Sokal 簇成立。具体地，给定第一分量的绝对值，单分量二点是这些绝对值的乘积乘同簇指示的条件平均。每个簇贡献一个非负外积，乘二即为 $C$，有限表示同前。记
$$
    Z_a=\sum_s U_{sa} X_s,\qquad g_a=\sqrt{G(Z_a,Z_a)},\qquad
    \widetilde A_{ab}=J(W,W;Z_a,Z_b).
$$
则 $\sum_a g_a^2=M$，$\widetilde A=U^{\mathsf T} A U$ 的迹和 Hilbert–Schmidt 范数分别为 $T,R$。若某 $g_a=0$，由 $G$ 正定可去掉该零方向。

对 $E,L$ 的每个固定齐次项，将其看成 $y_s,\bar y_s$ 的形式多项式。只要系数非负，在计算其模平方的平均时，可按复 Wick 上界替换为独立标准圆复高斯 $\xi_a$，令 $y_s=\sum_a U_{sa}\xi_a$。这样原有 $X_s$ 全部替换为 $Z_a$，同类的带标签多线性系数公式仍成立。以下称此为高斯上界。

## 条件均值余项的一条交替路

对于非负系数的单荷线性形式表 $P=(P_1,\ldots,P_n)$，
$Q=(Q_1,\ldots,Q_{n+1})$，用 $C_D(P;Q')$ 记 $D$ 上的
$\langle \prod P_i \prod\bar Q'_j\rangle_D$。同样用 $W,P$ 表示加一条正腿。设
$$
 D_n(P;Q)=\sum_j G(W,Q_j) C_D(P;Q\setminus j)-C_D(W,P;Q).
$$
则
$$
\begin{aligned}
 0\le D_n(P;Q)
 &\le \sum_{j\ne l}\sqrt{J(W,W;Q_j,Q_l)}\\
 &\hspace{17mm}{}\cdot\sqrt{C_D(P;Q\setminus j)
                                     C_D(P;Q\setminus l)} .           \tag{5}
\end{aligned}
$$
这也逐次证明复 Wick 上界。两条 $Q$ 腿始终按不同的标签读，即使系数表相同。

用[二分图完美匹配](../../sector/matching.md#匹配表示)的有限克隆逼近。先固定 $j$，取红匹配有正洞 $W$ 和负洞 $Q_j$，蓝匹配有正洞 $P$ 和负洞 $Q\setminus j$。每个洞在相应的克隆上按非负线性权求和。若红洞相连，翻转其交替路，即得到红真空和全部洞在蓝的配置。反过来蓝中从 $W$ 开始的路必止于某个 $Q_j$。因此对 $j$ 求和后，这类配置正好相消。剩下的红洞 $Q_j$ 必接到蓝洞 $Q_l$，$l\ne j$。

只剥离 $Q_j$ 到 $Q_l$ 的这一条路，包括两个洞恰好同克隆的零长路。余图红侧只缺 $W$，蓝侧缺 $P$ 与 $Q\setminus\{j,l\}$。把两端选点权和交替路权作为公共测度，每侧余匹配权各除以一次无洞配分。用 Cauchy–Schwarz 时，第一个平方和把两侧的剩余洞都取成 $W$，还原所剥路径后恰是
$J(W,W;Q_j,Q_l)$，见[两对洞的交叉质量](../../sector/matching.md#二洞与四洞)。第二个平方和把两侧的剩余洞都取成 $P,Q\setminus\{j,l\}$，还原后两份总洞表分别为 $P;Q\setminus j$ 和 $P;Q\setminus l$。去掉指定相连接的限制就得到所写乘积上界。令克隆数趋于无穷，所有有限阶矩收敛，证明 (5)。

在 $E$ 中，外角单项式有 $n$ 枚 $\bar y$、$n+1$ 枚 $y$ 的项记为 $E_n$。按有序标签求和的系数是 $D_n/(n!(n+1)!)$，$E_0=0$。使用高斯上界后，$P,Q$ 都是若干 $Z_a$。对每一个长度 $2n+1$ 的指标表 $I$，(5) 及复 Wick 给
$$
       D_n\le n!\left(\prod_{a\in I}g_a\right)
           \sum_{j\ne l}\sigma_{a_j a_l},\qquad
       \sigma_{ab}=\sqrt{\frac{\widetilde A_{ab}}{g_a g_b}} ,
$$
其中 $j,l$ 取自 $Q$ 的槽。

在模平方的每个复高斯配对中，$2n+1$ 对各有一个独立求和指标，每对带权 $g_a^2$。将它们各按 $g_a^2/M$ 归一化，同一个系数内 $j,l$ 的两槽同号，故从不配为一对，其指标独立。于是每个 $\sigma$ 的平方平均为
$$
        M^{-2}\sum_{a,b}g_a\widetilde A_{ab}g_b\le R/M .
$$
两份系数上的两个 $\sigma$ 用 Cauchy–Schwarz 即可。恢复全部权并对配对求和，
$$
      \|E_n\|_2^2\le
             \frac{n^2(2n+1)!}{(n!)^2}\,M^{2n} R .
$$
对 $M\le1/4$ 将平方根求和得 (4) 第一式。

## 同号二次项

$L$ 中 $\bar y$ 次数 $n-1$、$y$ 次数 $n+1$ 的项记为 $L_n$，$n\ge1$。由同号两洞的交替路，$L_n$ 逐系数非负。具体地，在任意有限匹配模型中，$F_1^2$ 的两个标记正洞各在一份。若从第一枚开始的交替路未遇第二枚，翻转该路，得到两枚正洞在同一份，另一端若为普通单体，则将该单体在两份中换色。所得项恰与 $F F_2$ 相消。反向时同色正洞不可能直接交替相连。若两份在同一克隆有洞，则用零长路或区分标记与普通单体的颜色。剩下两标记相连的项均非负，传到极限即可。按定义展开得 $L_1=A(y)$。

当这 $2n$ 个槽都填入同一个非负线性形式 $H$ 时，记其多线性读数为 $L_n[H]$，归一化使 $L(t)=\sum_n t^{2n} L_n[H]$ 于 $V=t H$，$t$ 实。则
$$
          0\le L_n[H]\le J(W,W;H,H)
                           \frac{(2G(H,H))^{n-1}}{(n-1)!}.            \tag{6}
$$
为证明它，对
$P(x,s)=\langle e^{x H+\bar H+s W}\rangle_D$
取[双荷源的匹配逼近](../../sector/matching.md#匹配表示)。这里 $x,s$ 在开上半平面时，各正单体在闭上半平面，负单体为非负实数。由[异侧单体的半平面递推](gram-line.md#有限多项式的实根性质)和边界特化得实稳定多项式，常数项一。对每个近似用[两变量铅笔](../../large-charge/obstacleloss.md#条件均值随半径的变化)写成
$\det(I+x B'+s H')$，其中 $B',H'\succeq0$。
由平衡荷，$L_n[H]$ 为 $x^{n-1}$ 在
$(P_s^2-P P_{ss})(x,0)$ 的系数。对角化 $B'$，特征值记为 $\lambda_i$。该式在每个近似中等于
$$
       \sum_{i,j}|H'_{ij}|^2\,
         \frac{\prod_l(1+x\lambda_l)^2}
              {(1+x\lambda_i)(1+x\lambda_j)} .
$$
每个乘积去掉两因子后的 $x^{n-1}$ 系数至多为
$(2\operatorname{tr}B')^{n-1}/(n-1)!$。传到极限时 $\operatorname{tr}B'$ 趋于 $G(H,H)$，$\operatorname{tr}((H')^2)$ 趋于 $J(W,W;H,H)$。故得 (6)。

最后作高斯上界。设 $T>0$，置
$$
       h_a^2=g_a^2+(M/T)\widetilde A_{aa},\qquad \sum_a h_a^2=2M.
$$
对外角的任一有序指标表 $a_1,\ldots,a_{2n}$，在 (6) 中取
$H=\sum_{l=1}^{2n} Z_{a_l}/h_{a_l}$。由 $G$ 和 $\widetilde A$ 的半正定性，
$$
     G(H,H)\le (2n)^2,\qquad
     J(W,W;H,H)\le (2n)^2 T/M .
$$
以两组同号槽内各自对称的多线性系数展开 $L_n$，即在有序指标上直接求和，阶乘已并入系数。由于各系数非负，(6) 中只保留将 $H$ 的 $2n$ 个带标签加项各用一次，并将前 $n-1$ 项派往第一组，余项派往第二组。由此该指标表的系数至多
$$
   \frac{(2n)^2[2(2n)^2]^{n-1}}{(n-1)!^2(n+1)!}\,
             \frac{T}{M}\prod_{l=1}^{2n} h_{a_l}
       \ \le\ \frac{C_4^n}{n!}\frac{T}{M}\prod_{l=1}^{2n} h_{a_l}.
$$
这也处理重复的指标。最后一个不等号用 $n!\ge(n/e)^n$。取模平方并作复高斯配对，得
$$
          \|L_n\|_2\le
             \sqrt{(2n)!}\,\frac{C_4^n}{n!}\frac{T}{M}(2M)^n
              \le (4 C_4)^n T M^{n-1}.
$$
在 $M$ 充分小时求和即得 (4) 第二式，完成证明。

(2) 中控制非线性均值的部分只需 $M$ 小，对秩没有依赖。秩的代价出现在用删除侧的真实荷二范数下界替代高斯收缩。尚未在任意高秩割上去掉这一代价。
