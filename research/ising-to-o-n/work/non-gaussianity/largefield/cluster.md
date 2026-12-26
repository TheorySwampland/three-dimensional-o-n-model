# 单层内部符号簇的条件磁核

**研究推导，待复核。** 用[逐胞扣除](../harmonic/cell.md#低空间模式与一层内部的符号簇)的记号。三维零场最近邻球面，固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的偶周期热力学极限，W、可积二荷纪录及主磁窗的共同子列。取[补偿磁场](../duplicate/approach.md#参数)的双层图 $Q$，$\eta^N\mathbb E e^{U+q_*B}\le C_*$，$s=1-q\ge\tau$，$1/2\le q\le q_*-\delta s$，$\delta>0$ 固定，$\eta |h|\le L$。本页不额外要求 $s\ge\tau^\omega$。条件图的比较本身在任意有限图上成立。

固定横轴 $a$。本页将该轴的两层读数写成 $X,X'$，它们已经乘上 $\sqrt s$。给定第二层除该轴符号以外的全部资料，以及第二层内部该轴的 FK 边，所得资料为 $\mathcal F$。开边覆盖整个有限周期图，簇列仅在观测盒内读取。记
$$
 w_C(i)=|X'_i|\mathbf1_{\{i\in C\}},\quad
 X'=\sum_C \sigma_C w_C,\quad
 t=q/s,\quad Z_C=w_C^{\mathsf T}X ,
$$
其中 $\sigma_C$ 为簇号。竖边这部分的指数为 $t\sum_C \sigma_C Z_C$。以括号表示给定 $\mathcal F$ 的期望，置
$$
  A=\langle XX^{\mathsf T}\rangle,\quad
  u_C=\langle X\sigma_C\rangle,\quad m_C=w_C^{\mathsf T}u_C,\quad
  S_{CD}=\langle\sigma_C\sigma_D\rangle,\quad
  B_0=\sum_C\frac{w_Cw_C^{\mathsf T}}{m_C+1/t}.
$$
各 $m_C$ 非负且 $\sum_C m_C=\langle X\cdot X'\rangle$，故其和有一致小指数矩。

## 条件比较

逐项有
$$
 \boxed{\begin{aligned}
    (m_C-1/t) u_C &\le A w_C\le (m_C+1/t) u_C ,
                 &\qquad u_C&\le t A w_C ,\\
    \tfrac13(m_C+1/t)u_C&\le A w_C ,
                 &\quad \tfrac13 m_C(m_C+1/t)
                 &\le \langle Z_C^2\rangle\le m_C(m_C+1/t).
 \end{aligned}}                                                     \tag{1}
$$
并有以下逐项矩阵比较，
$$
 \boxed{\begin{aligned}
     A B_0 &\le \langle X(X')^{\mathsf T}\rangle\le 3 A B_0,\\
    B_0 A B_0 &\le \langle X'(X')^{\mathsf T}\rangle
                 \le 9 B_0 A B_0+\sum_C w_C w_C^{\mathsf T}.
 \end{aligned}}                                                     \tag{2}
$$
特别地 $\operatorname{tr} A B_0$ 与 $\sum_C m_C$ 相差至多固定倍，$\mathbb E_Q\operatorname{tr}(K B_0 A B_0)$ 有界，$K$ 是原来按算子范数归一的单层磁核。后者由 (2) 及[真竖边图的二范数界 (3)](../harmonic/cell.md#低空间模式与一层内部的符号簇)得到。作为另一种半正定序的限制，对任意固定 $b<\infty$ 有
$$
 \boxed{\qquad
       \mathbb E_Q\sum_{C:\,m_C\le b/t}w_Cw_C^{\mathsf T}
                                 \preceq c_b s I .
 \qquad}                                                            \tag{3}
$$

## 一簇作正实源

给定 $\mathcal F$ 的图只保留第一层自旋和第二层每簇一个 Ising 号。除第一层原有边外，每个号只连到其簇上的第一层横轴，耦合非负。第一层其它方向上可有任意实场，横轴上没有外场。若再给定第一层其它方向和该轴绝对值，全部剩余符号构成零场铁磁 Ising 图，故上述二点均非负。

取一个簇 $C$，将 $\sigma_C$ 固定为正，允许将其系数 $t$ 改成 $z$。任取另一个簇号或第一层的任一 $X_i$ 记作 $H$，写 $f_H(z)$ 为该场下的均值。它在 $\Re z>0$ 全纯且实部非负。确实可由[锥管定理](../../continuity/cone-source.md#实铁磁图)沿横轴施行，各单号顶点可用单位球加 $-L|V|^2$ 后令 $L\to\infty$ 逼近，$V$ 表其余坐标。保留一个非负实增量方向 $H$，对相应源的对数导数用右半平面无零多项式逼近，实部非负。零场点由加小正场后取极限处理，局部一致收敛及正实轴上的严格正配分排除恒零配分。

在 $t>0$ 用半平面 Schwarz–Pick 不等式得 $|f_H'(t)|\le f_H(t)/t$，常值情形显然。因未固定时有共同反号对称，
$$
        f_H(t)=\langle H\sigma_C\rangle,\qquad
        f'_H(t)=\langle H Z_C\rangle-m_C\langle H\sigma_C\rangle .
$$
这就给出 (1) 第一行的双侧比较，且对 $H=\sigma_D$、$D\ne C$ 同样成立。又有
$$
   t\langle H Z_C\rangle-\langle H\sigma_C\rangle
            =\langle H(tZ_C-\tanh(tZ_C))\rangle\ge0 .
$$
第一步是只平均 $\sigma_C$，第二步给定第一层其它方向及绝对值后用 Ising 正关联，两个因子关于剩余各号递增且都是奇函数。对应系数中 $\max(1/t,m_C-1/t)\ge (m_C+1/t)/3$，得到 (1) 其余部分。

把 (1) 按 $w_C^{\mathsf T}/(m_C+1/t)$ 右乘求和给出 (2) 第一行。对 $C\ne D$，先取 $H=\sigma_D$，再取第一层的加权和 $Z_C$，可得
$$
 \frac{w_C^{\mathsf T} A w_D}{(m_C+1/t)(m_D+1/t)}
       \le S_{CD}\le
          \frac{9 w_C^{\mathsf T} A w_D}{(m_C+1/t)(m_D+1/t)} .
$$
$C=D$ 时左边仍由 (1) 成立，右边另加一。左右乘簇列求和即得 (2)。

最后在给定 $\mathcal F,X$ 时各簇号独立，均值为 $\tanh(t Z_C)$。若 $tm_C\le b$，则 $\langle(t Z_C)^2\rangle\le b(1+b)$，故 $\langle\operatorname{sech}^2(t Z_C)\rangle\ge c'_b>0$。取条件方差得
$$
 c'_b\,\mathbb E_Q\sum_{C:\,tm_C\le b}w_C w_C^{\mathsf T}
    \preceq \mathbb E_Q (X-X')(X-X')^{\mathsf T}
    \preceq (s/q) I ,
$$
末式用[差模式 (8)](../duplicate/approach.md#同一场的竖边展开)。这证明 (3)。

## 排除直径小的簇

取 $\rho\in(1,3/2)$ 为可积纪录指数。固定 $1/(3-\rho)<\theta<1/\rho$，令 $r=s^\theta$。设 $\mathcal D$ 是在观测盒内直径不超过 $rR$ 的内部簇，允许再按 $\mathcal F$ 作任意筛选。则有某个 $\kappa>0$ 使
$$
      \boxed{\qquad \mathbb E_Q\sum_{C\in\mathcal D}m_C
                                   \lesssim s^\kappa \qquad}         \tag{4}
$$
在 $rR\ge1$ 时成立。若 $rR<1$，整张图的非主重叠已由[逐胞投影 (4)](../harmonic/cell.md#低空间模式与一层内部的符号簇)控制。

事实上对任意非负列 $w$，有
$$
                  w^{\mathsf T} A w\le U_0 K(w,w)
$$
其中 $U_0$ 有一致的全部固定矩。可用[自适应选择 (4)–(5)](../harmonic/mask.md#以初图磁核作单位的自适应选择)加回主模。内部边只用第二层及独立随机数选择，故该证不变。也可直接用单层实场下非负横窗的次高斯界作该证明，不作主模扣除。于是
$$
 \mathbb E_Q\sum_{C\in\mathcal D} \langle Z_C^2\rangle
      \le\mathbb E_Q U_0\operatorname{tr}\Big(K
                               \sum_{C\in\mathcal D}w_Cw_C^{\mathsf T}\Big).
$$
该迹有全部固定高矩，由[内部簇的迹矩 (6)](../harmonic/cell.md#低空间模式与一层内部的符号簇)。其一次均值至多 $C(s r^{3-2\rho}+r^{3-\rho})$，因为只保留距不超过 $rR$ 的点对，再用该文[末段的局部二点求和](../harmonic/cell.md#在核的两个变量上同时取差分)。两项都小于 $s$ 一个固定幂，用 Hölder 和插值保留较小的幂，再用 (1) 中 $m_C\le t\langle Z_C^2\rangle$ 即得 (4)。

因此可同时给两层抽内部边，把 $\mathbb E_Q X\cdot X'$ 中的接触只留两端所在簇均穿出 $rR$ 直径的部分，误差为 $O(s^\kappa)$。给定两层振幅、其它分量及内部边，剩余簇号为铁磁 Ising，故每项都非负，分别去掉每层的小簇即可。这里没有把留下的接触等同于主模项，长而稀疏的簇以及它们在两层的共同位置仍需控制。
