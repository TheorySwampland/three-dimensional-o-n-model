# 互离的两枚内标记与宽纪录的一访绝对连续性

**研究推导，待复核。** 在[中段条件图](transfer.md)内再取两枚时间。两外段用不同的符号轴，中间一段用独立的圆周。由两份圆周角的 Gram 比较，端点对的平方费用取两种接法的几何平均。一种接法只含单圈，因而在 $3/2<\rho<2$ 的宽二荷纪录上也可去掉近对。这一做法使用六根实轴。

## 结论

取[中段比较 (1)](transfer.md#结论)的三维零场最近邻单位球面、偶周期磁化率端点及该温度的周期热力学极限。固定有限整数 $N\ge6$，假设 W，取 $3/2<\rho<2$ 宽二荷纪录及磁链共同子列，磁核 $G$ 允许任意正 Yukawa 混合。先热力学后格距。沿用非负非零光滑紧支磁窗 $w\le F$，$F$ 在定标紧区 $K$ 邻域严格正。按普通桥 $w\to F$ 的概率读任意未终止的真实前缀，报告上选取 $D\subset RK$，$p$ 为读完主桥后的图。则
$$
 \boxed{\qquad
     \mathbb E\int L(D)\,d\mu^p_{FF}\longrightarrow0
         \quad\Longrightarrow\quad
     \mathbb E\int_\sigma^T\mathbf1_D(x_u)\,du\longrightarrow0 .
    \qquad}                                                         \tag{1}
$$
$L(D)$ 和 $u$ 都按 $m_R=R^3 b_R$ 计时间。允许 $D$ 依格距变化，不在分面前停也可。因而[正额外根前缀的格点一访比较](../returnpath/point.md#结论)取等，见末节。

## 三张零场图

沿用[同一端点对测试](transfer.md#同一个端点对测试)，在 $Y,Z$ 的角图给 $Y$ 加场 $\lambda Y(F)$。将其余坐标分出单色 $B$、单色 $C$ 和一个平面 $A$，给定各块的半径。四块条件独立。以下 $B_{ij},C_{ij},A_{ij}$ 分别是对应零场图内的单实色二点，实色含 $\sqrt2$ 及实际半径。$\mathbb E_\lambda$ 包括半径平均。$\mathcal E$ 表先热力学及格距上极限、再取 $\lambda\to\infty$ 的上极限。

保留
$$
       \phi=F/(\alpha p_F),\qquad 0\le U_{kj}\le1
$$
及两刀 $s<u$。$v$ 是角图的横向行，$U$ 在角图从 $w$ 读到 $k$ 时用 $s>\sigma,\ j\in D$ 筛选，且保留 $j$ 的角图剩余响应。$U$ 不看 $B,C,A$ 三块的进一步分拆。

先给两枚外刀分别乘互离的光滑紧支权 $0\le f,g\le1$。第一块的点权和对应磁窗为
$$
          r_k=f(k/R)\phi(k/R)v_k/m_R,\qquad F_B=f F .
$$
第二块同理，以 $g$ 代 $f$，记点权 $r'$，磁窗 $F_C$。把 (1) 左边的新桥在 $j$ 切开，主桥 $k\to F$ 放进 $B$，新桥 $j\to F$ 的一段放进 $C$。按[中段比较 (2)](transfer.md#同一个端点对测试)次行的拼接，并将两根非负磁腿分别降至 $F_B,F_C$，得到
$$
       \mathcal E\,\mathbb E_\lambda
          \sum_{k,j} r_k r'_j U_{kj} B(k,F_B)C(j,F_C)=0 .
$$
这里没有两个外段在同一图的排斥。令
$$
       \pi_k^B=r_k B(k,r),\qquad V_B=\sum_k\pi_k^B=B(r,r),
$$
对 $C$ 同理用 $r'$。由[角图换窗 (3)](transfer.md#将两根普通外端也换成条件窗)，用 $f\phi$ 作为时钟，
$$
  \sum_k r_k |B(k,F_B-r)|\le
              \sqrt{V_B B(F_B-r,F_B-r)} ,
$$
右侧在 $\mathcal E$ 下的一次均值为零。用二点矩阵的半正定性及逐项非负即可。$V_B,V_C$ 及 $B(F_B,F_B),C(F_C,F_C)$ 紧。于是 $\sum_{k,j}U_{kj}\pi^B_k\pi^C_j$ 依概率趋零。

## 两外端的总量

为在上式取均值，还要证明 $V_B V_C$ 一致可积。先有
$$
        \mathcal E\,\mathbb E_\lambda V_B V_C
                               \le G(F_B,F_B)G(F_C,F_C).
$$
确实展开两根条件二点和四枚 $v$，把[四角几何平均 (3)](shellpair.md#两组平均)逐份使用。在各组近对的贡献上用该处的可和界，故以下先限于四位置互离。在余下部分，先让格距趋零，圆周上有内部相接的项都多付 $O(\lambda^{-2})$。没有内部相接时，四根角腿各接一枚 $F$，除去场因子后所有符号给同一个值。故各档可用这同一项作为几何平均在 $\lambda\to\infty$ 时的上界。具体可先按滤去近对的有限档合并应用 Hölder，每份因子在固定分离条件下都只多 $O(\lambda^{-2})$，再放开无内部相接项的位置限制。

这时两组各形成一条 $F\to F$ 完整桥，分别取两枚 $f\phi$ 和两枚 $g\phi$ 的有序时间。每组两刀都用同一权，故有序质量是时间平方的一半。按[末图撤场及时间矩](../saturation/zero.md#用已走路径的总变差)、[给定其它整桥的续路](../onset/guest.md#结论)及高矩，极限恰为两份参考值之积。第一份为 $\alpha^2 G(f\phi p_F,f\phi p_F)=G(F_B,F_B)$，第二份同理。

另一方面，$B(F_B,F_B)C(F_C,F_C)$ 与 $V_B V_C$ 相差依概率趋零。前一个乘积取均值就是原图带场的横向磁四点，因两轴不同，格距极限是上述两份参考值之积。它的一致可积性由条件 Jensen 及磁八阶矩给出，固定场的极限仍为高斯值。故 $V_B V_C$ 的负差部分在一次均值趋零，按上界正差部分也如此。因此
$$
       \boxed{\qquad
          \mathcal E\,\mathbb E_\lambda
                        \sum_{k,j} U_{kj}\pi^B_k\pi^C_j=0 .
              \qquad}                                               \tag{2}
$$

## 中间两枚时间

取两座互离的定标小盒 $I,J$，不要求它们与外刀支撑互离。在主桥 $s<u$ 之间另标两刀，前一刀在 $i/R\in I$，后一刀在 $l/R\in J$。三段依次用 $B,A,C$。按[条件块的时间拼接](../traceaxis/color.md#一份公共的底层测度)，主桥的四刀积分是
$$
    \mathbb E_\lambda \sum_{k,j} U_{kj} M_{kj},
    \qquad
    M_{kj}=\frac{r_k r'_j}{m_R^2}
             \sum_{i/R\in I,\ l/R\in J} B_{ki} A_{il} C_{lj} .       \tag{3}
$$
两外刀仍带 $f\phi,g\phi$ 权。$B,C$ 不同，这里没有乘积近似。

有
$$
          \mathcal E\,\mathbb E_\lambda
             \sum_{k,j}\frac{M_{kj}^2}{\pi^B_k\pi^C_j}<\infty ,
                                                                  \tag{4}
$$
零行、零列省去。事实上各取一份 Gram 向量 $b_i,c_i$，内积为 $B,C$。以
$\sqrt{r_k/B(k,r)}\,b_k$ 为列的算子范数至多一。其 Gram 矩阵逐项非负，且乘列向量 $(\sqrt{\pi_k^B})_k$ 得到它自身，故由 Schur 检验即得。另一块同理。因此 (4) 中的和至多为
$$
 \begin{aligned}
  \left\|m_R^{-2}\sum_{i/R\in I,l/R\in J}
                               A_{il} b_i\otimes c_l\right\|_{\rm HS}^2
     &=m_R^{-4}\sum_{i,i',l,l'}
              B_{ii'} C_{ll'} A_{il}A_{i'l'} .
 \end{aligned}
$$
右侧按[横向圆周的两角比较 (4)](shellpair.md#两组平均)求和，得到 (4)。这是取两枚内刀而要求它们互离之处。取单独一枚内刀时，平方中会出现同一对位置的两条边。

最后在 (3) 用 (2)、(4) 作 Cauchy，得到其积分为小量。先固定场时，真实四刀积分可由[整路总变差及高矩](../saturation/zero.md#用已走路径的总变差)撤场。因而零场也有同一结论。用有限组互离盒覆盖内刀的非近对、有限组互离光滑窗覆盖外刀在 $K$ 的非近对。在 $K$ 附近 $\phi$ 有正底，故四枚时间都落在 $D$ 的质量趋零。这里近对只在真实主桥上去掉，成本由紧区总时间三次幂乘最大扩大胞时间支付，由[小胞时间 (2)](../offdiagonal/separate.md#真实时间的高阶界)可任意小。四枚有序时间的这个质量是余路 $D$ 时间四次方的均值除以 $4!$，得到 (1)。

## 一访等号

在[逐格分类](../returnpath/point.md#结论)的正额外根部分，按其 $U_x/m_R$ 加权。令 $D$ 取 $C_x\le\epsilon_R m_x$，$\epsilon_R$ 任意慢地趋零，总的 $\sum m_x/m_R$ 有界于一次均值。故 (1) 排除 $C=0,m>0$ 的全部极限质量。若 $C=m=0$，同一分类的上界在正窗上又给 $B=0$，不可能有归一质量。于是对任意有限组受控实窗，按该处记号有
$$
       \frac1{m_R}\sum_{x/R\in K}
          |B_x(b,b)-C_x(b,b)-2dL(b)m_x(b)|
                      \xrightarrow{\Pr}0
$$
于 $d\ge\delta>0$。若原窗不足以覆盖起点及所需紧区，先取公共包络作规范窗，再按[终端换回](../returnpath/pole.md#与主桥的预报分开)得原窗在正根部分的等号。此推导未排除正根本身。
