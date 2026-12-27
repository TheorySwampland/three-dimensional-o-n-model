# 用两张箭头表估计实场下的中心二荷

**研究推导，待复核。** [同点平方的行和界](quench.md#一根没有场的轴)在场很大时需付均值的平方。下面先用[同时 Wick 消去](../fock/pencil.md#结论)在各项中把自配扣除，再把行和的半次幂分给两边。中心涨落因此只付均值的一次幂。这里首先是有限图结论，不用 W 或格点几何。

## 一根空轴

固定整数 $N\ge3$，有限铁磁单位球面图，可有任意实向量场，假设有一根实轴 $e$ 处处没有场。取 $Y_i=w_i s_i$，权 $w_i\ge0$，记当前期望为 $\pi$。令
$$
 \begin{gathered}
      G_{il}=\pi(Y_i^e Y_l^e),\qquad
      \lambda=\|G\|_{\rm op},\qquad H=\|G\|_{\rm HS},\\
      m_i=\pi Y_i^j,\qquad
      r_i=G_{ii}-\operatorname{Var}_\pi(Y_i^j),\qquad
      Z_i=Y_i^j-m_i+\mathrm i Y_i^e
 \end{gathered}
$$
其中 $j\perp e$ 是任意实单位轴。由[直接路比较](../../continuity/real-wick.md#被标记的一条路)，$r_i\ge0$，且 $G$ 逐项非负。对所有确定复权 $|a_i|\le1$、$p\ge1$，
$$
 \boxed{\quad
   \left\|\sum_i a_i(Z_i^2+r_i)\right\|_p
       \le C\left[p\lambda+\sqrt p\left(
                    H+\sqrt{\lambda\sum_i r_i}\right)\right] .
       \quad}                                                       \tag{1}
$$
把 $Z_i^2$ 换成 $(Y_i^j+\mathrm iY_i^e)^2$ 后仍逐点定心，右边只需另加 $C\sqrt{p\lambda}\,\|m\|$。绝对常数不计点数。

## 含半次行和的有限和

先单独证明以下计数。令 $G$ 对称、逐元非负、算子范数至多一。取正单位列 $v$ 使 $Gv\le v$，在点集上写
$$
        \mu_i=v_i^2,\qquad A_{il}=G_{il}/(v_i v_l).
$$
于是 $\sum_l\mu_l A_{il}\le1$。在 $p$ 个编号上独立取 $i_1,\ldots,i_p\sim\mu$，令
$$
             L_b=\sum_{a\ne b} A_{i_b i_a}.
$$
把编号分为 $F,D$，$|F|=f, |D|=d$。则
$$
  \boxed{\quad
   \mathbb E\prod_{b\in F}L_b\prod_{b\in D}\sqrt{L_b}
       \le C^p p^{d/2}\big(p+\sqrt{p}\|G\|_{\rm HS}\big)^f .
       \quad}                                                       \tag{2}
$$

展开整次行和得到从 $F$ 各出一条箭的表 $g$，每箭指向另一编号，权 $W(g)$ 为对应 $A$ 的乘积。固定 $g$，根号内 $\prod_{b\in D}L_b$ 则为所有从 $D$ 出箭的表 $h$ 的权和。看合成表 $g\cup h$，在每个含至少两枚 $D$ 编号的有向圈上，给其中两枚 $D$ 编号分配不同颜色，余下的 $D$ 编号任选两色之一。记第一色集合为 $S\subset D$。令
$$
          j_1=\#\{\text{圈于 }g\cup h|_S\},\qquad
          j_2=\#\{\text{圈于 }g\cup h|_{D\setminus S}\}.
$$
有 $j_1+j_2\le f$。确实全部在 $F$ 内的圈出现两次，至少用两枚 $F$ 编号；恰一枚 $D$ 的圈出现一次，至少用一枚 $F$ 编号；其它圈两边都不完整。各圈互不交。

用 $W_j(g,S)$ 表从 $S$ 出箭、与 $g$ 合并后恰有 $j$ 个圈的表的权和，只付 $S$ 所出的箭。于是
$$
       \prod_{b\in D}\sqrt{L_b}
         \le\sum_{S\subset D}\sum_{j_1+j_2\le f}
               \sqrt{W_{j_1}(g,S)W_{j_2}(g,D\setminus S)} .
$$
右边平方中至少包含每一份 $W(h)$。乘 $W(g)$，对 $g$ 求和并取期望，在每个 $S,j_1,j_2$ 上作一次 Cauchy。所得第一因子的平方为
$\mathbb E\sum_g W(g)W_{j_1}(g,S)$，第二因子类似。

对固定的 $b$ 枚出箭编号和恰 $j$ 个圈，这种积分至多为
$$
                  e^p 2^p p^{b-j}\|G\|_{\rm HS}^{2j}.
$$
确实各表上先按行和删叶，剩下长度 $l\ge2$ 的圈各付 $\operatorname{tr}G^l\le\|G\|_{\rm HS}^2$。计数时在每个圈最小编号处去掉一箭，选择这些编号至多 $2^p$ 种，其余箭至多 $p^{b-j}$ 种。每枚删去的箭只能接回自己的树，所有这些树的大小乘积至多 $e^p$。

用 $b=f+|S|, f+d-|S|$，开根相乘后除 $C^p$ 外得到
$$
             p^{f+d/2}\left(\|G\|_{\rm HS}/\sqrt p\right)^{j_1+j_2}.
$$
用 $j_1+j_2\le f$ 得 (2)，颜色表和圈数的选择可并入 $C^p$。这一步不把一个纯半次圈的费用记到任一侧。

## 由同点 Wick 消去到 (1)

若 $\lambda=0$ 可直接略去。按 $\sqrt\lambda$ 归一 $Y$ 后只需处理 $\lambda=1$。用 $G/2$ 作 (2) 中的矩阵。可选正单位列 $v$ 满足
$$
           Gv\le2v,\qquad
             \sqrt{r_i}\le 2\big(\|\sqrt r\|_2+\epsilon\big)v_i .
$$
取任意正单位列 $a$，以 $(I-G/2)^{-1}(\sqrt r+\epsilon a)$ 归一化即可。

取偶数 $p$，展开绝对矩。每枚编号 $b$ 在格点 $i_b$ 放一双同号标签 $Z_{i_b},Z_{i_b}$ 或 $-\bar Z_{i_b},-\bar Z_{i_b}$，乘积加回 $r_{i_b}$。按[空轴的实稳定矩](quench.md#一根没有场的轴)，每双内的负自配恰为 $r_{i_b}$，跨双的负二点介于零和 $2G_{i_b i_a}$ 之间。用[块谱不等式 (1)](../fock/pencil.md#结论)只收缩每双内部，给同双两枚标签相同的尺度，平方取为
$$
         d_b^2=\epsilon'+\sum_{a\ne b}
                     G_{i_b i_a}\frac{v_{i_b}}{v_{i_a}} .
$$
则该处的 $L$ 至多 $C p$，由两项的算术几何平均和上式定义直接得到。对块谱式开根，令 $\epsilon'\downarrow0$，单表绝对值至多
$$
   C^p\prod_b(d_b^2+d_b\sqrt{r_{i_b}})
       \le C_1^p\prod_b v_{i_b}^2
             \left[L_b+(\|\sqrt r\|_2+\epsilon)\sqrt{L_b}\right].
$$
右侧的 $L_b$ 用矩阵 $G/2$，因子二并入常数。求和所有位置正是 (2) 的乘积概率测度。按各双选整次或半次，用 (2) 后开 $p$ 次根即得 (1)，再送 $\epsilon\downarrow0$、还原单位。任意 $p$ 向上取偶数。

加回均值需要的中心单腿界为
$$
              \left\|\sum_i b_i Z_i\right\|_p
                     \le C\sqrt{p\lambda}\,\|b\|_2 .
$$
对非负 $b$ 和偶数 $p$，按[中心单腿的实根证明](../largefield/center.md#中心化单腿)，取两组各 $p/2$ 枚标签，每枚直接用非负组合 $\sum b_iZ_i$ 或 $-\sum b_i\bar Z_i$ 作一次截取。所有负二点至多 $2\lambda\|b\|_2^2$，按最高项估计即得结果。一般复列拆为四份非负列。于是加回均值的代价如前。

## 任意主磁场

用[原图的有限图列](unseen.md#设定)，单轴零场二点矩阵为 $K$，$Kv=v>0$，$\|v\|=1$，$\|K\|_{\rm HS}$ 一致有界。$M=v^\top Y$，任取 $h\in\mathbb R^N$，加 $h\cdot M$ 后记期望为 $\pi_h$。任意实对称无迹矩阵 $B$，令
$$
         D_B=\sum_i Y_i^\top B Y_i,\qquad
          S_B=D_B-\pi_h D_B .
$$
则
$$
 \boxed{\qquad
    \|S_B\|_{L^p(\pi_h)}\le C\|B\|_{\rm op}
                 [p+\sqrt{p(1+|h|^2)}],\qquad
    \log\pi_h e^{t S_B}\le C t^2(1+|h|^2)\|B\|_{\rm op}^2
                             \quad(|t|\|B\|_{\rm op}\le c_1).
         \qquad}                                                     \tag{3}
$$
常数只用 $N$ 和初图的平方谱和上界。实际还允许每点不同的 $B$，范数取最大值。

事实上取与 $h$ 正交的空轴，按[任意场强的横向核 (2)](refill.md#任意实场下横向平方谱和)，$\lambda\le1,\ H^2\le C(1+|h|^2),\ \|m\|\le |h|$。沿场轴有 $0\le r_i\le m_i^2$，由[未中心化的两腿](anisotropy.md#大场下要控制的二次式)，其它横向轴的 $r_i$ 为零。正交投影后任一横纵混合轴也满足相同的总量上界。各对的平方差及两轴交乘可用 (1) 的实部和虚部及定角旋转表示。具体地，场轴和任一空轴用它们自己的复组合，其余两根空轴也用它们自己的复组合。这覆盖对称无迹空间的基。

最后说明指数形式。把 $\|B\|_{\rm op}$ 吸入 $t$，令 $V=1+|h|^2$。独立复制 $S_B'$，由 Jensen 和对称性，指数期望至多 $\pi_h^{\otimes2}\cosh(t(S_B-S'_B))$。其 $2j$ 次项由矩界、阶乘下界至多为 $(C_2t^2)^j[1+(V/j)^j]$。常数项单列，余项求和至多为 $C_3 t^2+e^{C_2t^2 V}-1$，故有 (3)。
