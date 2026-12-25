# 符号熵的发散来自未读位置的键预测

**研究推导，待复核。** 把[熵的旋转分部](../cascade/entropycharge.md#只在符号图上作一次微分)从符号熵本身改到所读符号表的对数似然。新的被积函数只用条件符号图对一条键两端的号乘积作预测。对任意给定观测位置，这个响应逐点受普通的一根磁腿控制，故删去抽签点的固定格距邻域，甚至删去另外一批位置后，剩下的响应依旧发散。

## 有限图上的投影

令 $\sigma$ 是任意有限零场铁磁 Ising 符号，$M$ 是符号的非负系数线性组合，$A_i=\langle M\sigma_i\rangle$。固定任意位置集 $S$，记 $\mathcal O=\sigma|_S$。也可令 $\mathcal O$ 为一组 $Y_k=a_k\sigma_k+W_k$，其中 $a_k\ge0$，$W_k$ 独立标准正态且与符号独立。令
$$
       m_i=\mathbb E[\sigma_i\mid\mathcal O],\qquad
       H_{ij}=\mathbb E[\sigma_i\sigma_j\mid\mathcal O]
                                      -\langle\sigma_i\sigma_j\rangle .
$$
以下尖括号包含报告中的额外噪声。则
$$
            \boxed{\quad
              |\langle M\sigma_i H_{ij}\rangle|
                                  \le 3 A_i+A_j .
                    \quad}                                         \tag{1}
$$

事实上，按逐点次序增大报告，后验只增加钉扎值或实外场，因而两份后验有逐点单调耦合。由两份号积的差至多是两个号差之和，
$$
                  |\Delta H_{ij}|\le\Delta m_i+\Delta m_j .
$$
在真符号表上作逐点同向增量时，按同一份噪声比较报告即可。结合 $|H_{ij}|\le2$，得
$$
      2\sigma_i+m_i+m_j\pm\sigma_i H_{ij}
$$
是递增读数。先平均噪声，再与 $M$ 用正关联。由 $\langle M\rangle=0$ 和后验仍有正关联，
$$
      \langle M m_k\rangle
        = A_k-\mathbb E\operatorname{Cov}(M,\sigma_k\mid\mathcal O)
          \le A_k ,
$$
即得 (1)。这一步对报告强弱和图的大小没有要求。

## 给定全部振幅的原图公式

取有限零场 $O(N)$ 球面图，实际坐标的两根不同实轴为 $X,Z$，原图边强 $J_{ij}\ge0$。置
$$
 \begin{gathered}
       M=\sum_i f_i X_i,\qquad V=\sum_i f_i Z_i,\qquad f_i\ge0,\\
       r_i=|X_i|,\qquad X_i=r_i\sigma_i,\qquad
       a_i=\widehat{Z_i V},\qquad A_i=\widehat{M\sigma_i}.
 \end{gathered}
$$
帽号为给出全部轴绝对值后的条件平均。各轴符号独立。其中 $X$ 轴是耦合为 $J_{ij}r_ir_j$ 的零场 Ising 图。

取固定位置集 $S$ 的真符号报告，$P_{r,S}$ 是其在 $r$ 表上的律，$U_S$ 是独立公平号。令
$$
      \Psi=\log \frac{P_{r,S}(\sigma|_S)}{U_S(\sigma|_S)},\qquad
       F(r)=\widehat\Psi=D(P_{r,S}\Vert U_S).
$$
以 $H_{ij}$ 表上述条件 Ising 图上的预测减先验。则有
$$
  \boxed{\begin{aligned}
       \sum_i\mathbb E\left[
          a_i \sum_j J_{ij}r_j\widehat{M\sigma_i H_{ij}}\right]
        &= \mathbb E[(M^2-V^2)\Psi]\\
        &= \mathbb E[(M^2-V^2)F(r)]
              +\mathbb E\,\widehat{\operatorname{Cov}}(M^2,\Psi)\\
        &\ge \mathbb E[(M^2-V^2)F(r)] .
  \end{aligned}}                                                     \tag{2}
$$

为证首式，对 $MV\Psi$ 作全图共同旋转 $\dot X=Z,\ \dot Z=-X$ 的分部。虽然报告的号会跳，但 $\Psi$ 沿实际坐标光滑。将 $P_{r,S}$ 的分子写为对未读号求和的配分，钉扎位置直接用实际 $X_i$。未读位置对 $r_i$ 为偶函数，分母在全部位置均为偶函数，且两项严格正。所以符号翻转面不产生边界项。在 $r_i>0$ 处直接微分得
$$
        \partial_{X_i}\Psi=\sigma_i\sum_j J_{ij}r_j H_{ij} .
$$
利用条件独立性即得首式，次式同理。

末式用 $M^2$ 的展开。固定 $\Psi$，将符号图任意一条边强向上微扰，或在非邻点间加新边。$\log P_{r,S}$ 对符号表超模，故其期望不降，由[开边合并比较 (2)](../cascade/signentropy.md#两个耦合表)。在原参数处向上求导，给出 $\widehat{\operatorname{Cov}}(\sigma_i\sigma_j,\Psi)\ge0$。用 $M^2$ 的非负系数合并即可。

## 可删位置

取三维最近邻铁磁球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 及[可积纪录的纯牛顿平台](selector.md)。以下先送偶周期热力学极限，再送格距。$n=R^3,\ m_R=n b_R$。取方差极限为一的普通磁窗
$$
      f_i=\frac{\sqrt2}{n\sqrt{g_R}}f(i/R),
         \qquad 0\not\equiv f\ge0
$$
其中 $f$ 光滑紧支。取任意固定正 $t$，在含其支撑的有界开盒 $B$ 以内独立以 $p=t/(ng_R)$ 抽签得 $S$。令 $D(S)$ 为只看签的另一位置表，允许额外独立随机性。设其包括 $S$ 并在某固定有界盒 $B'_R$ 内，还满足
$$
              \sup_i\Pr(i\in D(S))\le C/m_R .
$$

则在 (2) 左侧，可以删去 $D(S)$ 内各项，仍有
$$
       \boxed{\qquad
       \liminf_R
       \mathbb E\sum_{i\notin D(S)}
           a_i\sum_{j\sim i}\beta_* r_j
                         \widehat{M\sigma_i H_{ij}}
                                                        =+\infty .
                \qquad}                                             \tag{3}
$$
此处内层热力学极限也可取下极限，和式始终先在全周期图上计算，未声称逐边项有同一符号。特别 $D(S)$ 可取任意固定格距以内的邻域。更一般地，邻域格距 $d_R$ 只须满足 $d_R^3 b_R/g_R=O(1)$，由并集界和 $m_R=n b_R$ 即知。在 $b_R/g_R\to0$ 时允许 $d_R\to\infty$。

事实上，(2) 右侧再平均抽签后由[任意剂量发散 (5)](../cascade/mask.md#每个固定正剂量的熵都发散)趋于无穷。对删掉的部分用 (1) 和抽签位置的独立性，其绝对代价至多
$$
          \frac{C}{m_R}\sum_{i\in B'_R}
                        \sum_{j\sim i}\mathbb E[a_i(A_i+A_j)] .
$$

对每一对邻点有
$$
                \mathbb E[a_i(A_i+A_j)]
                    \le C\mathbb E[a_i r_i A_i]
                    = C\mathbb E[X_i Z_i MV] .                     \tag{4}
$$
为此在 $i,j$ 两点同时限制 $X,Z$ 绝对值都超过固定小常数 $\epsilon$。给定两点之外的全部绝对值时，该限制有统一正概率，因为两点有关的边强和有界。限制后 $A_i\ge \widehat{\sigma_i\sigma_j} A_j\ge\tanh(\beta_*\epsilon^2) A_j$，由 Griffiths 即得。还须核对限制前的平均能由限制后控制。对 $X,Z$ 两张符号图分别以去掉两点相关边的图为底图，再将相关边按
$$
                    1+\tanh(\beta_* r_k r_l)\sigma_k\sigma_l
$$
展开，另一轴用其自身绝对值。分母在一与固定常数之间。分子中保留的所有符号矩都非负，且每个新增边因子及每枚显式振幅，从任意输入改到限制后的任意输入，至多损失固定倍数，因为 $\tanh(\beta_* x)$ 在 $[0,1]$ 上与 $x$ 可比。乘起两图的矩并积分即得 (4)。

最后 $\sum_{i\in B'_R}\mathbb E[X_i Z_i MV]=O(m_R)$。可用非负固定光滑包络覆盖 $B'$，各项非负，合并后对[纯张量](../frequency/residual.md#等式)和两枚磁腿使用 Cauchy 即可。故删去的代价一致有界，证明 (3)。
