# 从初图二范数到整段指数的算子界

**研究推导，待复核。** 取[慢二荷时间](../returnpath/slow.md)的三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在偶周期磁化率端点 $\beta_*$ 取周期热力学极限。令
$$
 b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle,\quad
 p=\limsup_r\log_r(r^3b_r),\quad z=s^1+\mathrm i s^2.
$$
假设 $p<1+e$，$0<e<1/11$，记 $\beta=2-e$。不要求普通磁上指数为二，不用 W。

## 结论

固定任意两点端，在初始第一平面平方振幅 $a$ 的条件角图上，读取未归一普通桥 $P$。积分包括 $a$ 的原边缘。以 $V$ 为桥所访的不同点集，$\mathcal A_{ij}=g_a(i,j)$ 为含半径的初图角二点限制到 $V$。对任意固定
$$
          2\le q<1+\frac{\beta}{9e},\qquad q'=\frac{q}{q-1}
$$
以及 $M,L,\epsilon>0$，在两端和整桥均在 $Q_{R^L}$ 内时，除去热力学上极限质量 $O(R^{-M})$，有
$$
   \boxed{\quad
         \|\mathcal A\|_{\ell^q(V)\to\ell^q(V)}\le R^\epsilon ,
            \qquad
         \|\mathcal A\|_{\ell^{q'}(V)\to\ell^{q'}(V)}\le R^\epsilon .
          \quad}                                                     \tag{1}
$$
用计数测度。允许总权多项式有界的端窗混合，先放大 $M$ 即可。例如 $e=1/500$ 时可取 $q=100$。固定尺度先取热力学极限，再令 $R$ 趋于无穷。

## 末图的逐项幂

令 $b=a-T(P)$ 为整路扣量后的平面表，写
$$
          \mathcal B_{ij}=\sum_{u\sim i,\,v\sim j} g_b(u,v).
$$
也可用 $g_b(i,j)$。取任给 $\delta>0$。存在 $\xi>0$ 使除去同类例外，同时对所有 $D\ge R^\delta$ 及边长为 $O(D)$ 的盒 $F$ 有
$$
 \boxed{\quad
     \sum_{\substack{i,j\in F\cap V\\ D\le |i-j|_\infty<2D}}
                          \mathcal B_{ij}^{q'}\le R^{-\xi} .
      \quad}                                                        \tag{2}
$$

记 $\lambda=(q'-1)/3\in(0,1/3]$。给定邻点选择的单项写为 $G=g_b(u,v)$，由[双角比较](../slow/angle.md#有限图)，
$$
       G^{q'}\le G^{1-\lambda}
          \langle z_u^2\bar z_v^2\rangle_{2,b}^{\lambda}.
$$
半径都已带入，额外的半径至多为一。取两侧格胞边长 $h,l\ge1$，两侧异点距离与 $D$ 可比且 $D\gtrsim \max(h,l)$。取 $n$ 为二的幂，$m=n^2$。在两侧选 $m$ 对位置 $i_j,k_j$。左侧要求这 $m$ 个点彼此及到普通桥两端的距离至少 $\alpha h$，右侧同样用 $\alpha l$，其中 $\alpha>0$ 可任意小但固定。边长低于固定常数的一侧无需分离。

对全部单项同时插值，诸对的邻点选择可不同。一次与二荷两种乘积分别按[四份一组的角荷合并 (2)](../returnpath/rectangle.md#分离位置)取几何平均。若每对原有 $t=1,2$ 根同号腿，合并后每张表左侧净荷的绝对值为 $tn$，右侧相反。这只是在双角不等式中把每个输入向量乘以 $t$。在每张表中加入 $P$，每处要求分离的访问点在首次入步删边，再将邻点腿[按指定配对移回](../returnpath/offset.md#按指定配对移动一步)。每处有 $2+t$ 枚外接腿，原路段和余图保留各自配法，同一处不自配。按[只用二荷的分离代价](../returnpath/slow.md#逐处只用二荷的分离代价)，两侧各收分离半径的负 $(2+t)\beta/2$ 次幂。无需分离的有界一侧可以不切开 $P$，其余图腿保留编号。余图跨胞的 $tn$ 条边仍各有一个额外的 $\rho=\min(1,\sqrt{hl}/D)$。对共同的联合测度用 Hölder 即得
$$
 \int\prod_{j=1}^m \mathbf1_{\{i_j,k_j\in V\}}
                              \mathcal B_{i_j k_j}^{q'}
      \lesssim_* (hl)^{-m d}\rho^n,\qquad
        d=\frac{\beta}{2}(3+\lambda)>3.                              \tag{3}
$$
星号表示可付任给小幂。严格不等式由 $q-1<\beta/(9e)$。此处没有给两套独立的末图角矩共用同一次扣量，先按双角比较合并为单表才接回物理图。

照[极大子胞及求和](word.md#求和及初图算子)用 (3)。明确地，在一对相距可比 $D$ 的小胞中，取子胞使全部点对的 $\mathcal B^{q'}$ 和除以 $(hl)^\tau$ 最大，$\tau=1/(8n)$。按此和抽 $m$ 对，固定 $n$ 后取 $\alpha$ 充分小，至少一半质量满足分离要求。若原小胞的和超过 $D^{-\tau}$，则最大处的分离和至少为 $c_m D^{-3m\tau}(hl)^{m\tau}$。而任意给定子胞对的分离和的联合积分至多
$$
                C_* (hl)^{-m(d-3)}(\sqrt{hl}/D)^n
                   \le C_* D^{-n}
$$
于充分大的 $n$。以 Markov 不等式对全部盒和尺度求并，数量至多为 $R$ 的固定次幂，先选 $n$ 充分大即有 (2)。

## 吸收同一份初图范数

采用[初图算子 (2)–(4)](../returnpath/initial.md#在另一条桥上选一条游程)的分割，远盒尺度为 $R^K$，$K$ 可任意大。该证明对这里的 $p$ 适用，见[慢增长情形 (3)](../returnpath/slow.md#逐处只用二荷的分离代价)。取 $\delta<\epsilon/6$。对边长可比 $D\ge R^\delta$ 的小盒 $F$，在 $i,j\in F\cap V$ 且距离在 $[D,2D)$ 时有
$$
          \mathcal A_{ij}\le E_{ij}
                 + C(\mathcal A\mathcal B^{F,D}\mathcal A)_{ij}.
$$
这里 $\sum E_{ij}\le R^{-10}$，$\mathcal B^{F,D}$ 为该文 $\mathcal J(F,D)$ 上的 $\mathcal B$，其余元取零。上述不等式除任给负幂例外外同时成立。

在 (2) 先用下限 $R^{\delta/2}$，再选该分割中位移指数 $\omega<1$ 充分接近一。对每一跳距档 $r\gtrsim D^\omega$ 只需 $O(r^{3(1/\omega-1)})$ 个边长 $O(r)$ 的格盒，$r\lesssim R^L$。故缩小某个 $\xi'>0$ 后，
$$
     \|\mathcal B^{F,D}\|_{\ell^q\to\ell^2}
       \le\|\mathcal B^{F,D}\|_{\ell^q\to\ell^{q'}}
       \le \left(\sum_{i,j}|\mathcal B^{F,D}_{ij}|^{q'}\right)^{1/q'}
       \le R^{-\xi'} .
$$
第二步逐行用 Hölder。记 $U=\|\mathcal A\|_{\ell^q\to\ell^q}$。由前述[初图二范数](../returnpath/slow.md#逐处只用二荷的分离代价)，可要求 $\|\mathcal A\|_{\ell^2\to\ell^q}\le R^{\xi'/2}$。于是这个局部距离档在 $\ell^q$ 上的范数至多
$$
                         R^{-10}+ C R^{-\xi'/2} U .
$$
用到算子逐元非负，允许把输入取绝对值。

每档按边长可比 $D$ 的盒分块，仅固定多个相邻块之间有该档的边。对输出逐块用上界，合计 $q$ 次幂时每个输入块至多使用固定次。小于 $R^\delta$ 的所有项以每行、每列至多 $C R^{3\delta}$ 上控，合得
$$
          U\lesssim R^{3\delta}+
                     \log(2R)\big(R^{-10}+R^{-\xi'/2}U\big).
$$
吸收末项并用对称性取对偶即证 (1)。
