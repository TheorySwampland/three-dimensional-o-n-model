# 平方倒数高斯极限中的实际普通桥时钟

**研究推导，待复核。** 采用[分离时间标记](angular.md)和[截断矩](truncate.md)的三维最近邻零场自由 XY 子列。这里只在 $\beta_\chi$ 的磁高斯子列上要求 $b(l)\lesssim (R/l)^2 b(R)$ 于 $l\le R$。此条件包括[长区间高斯备选](flat.md)。仍取 $X=\sqrt2\Re Z$，$D=\Re U$。

## 结论

对某个 $\alpha>0$，有
$$
 \boxed{\quad
     \operatorname{cum}(X(a),X(b),D(x_1),\ldots,D(x_j))
       =\alpha^j\sum_{\pi\in\mathfrak S_j}\prod_{i=0}^j G(r_i),
                         \qquad j\ge1 .
       \quad}                                                       \tag{1}
$$
距离顺序为 $a,x_{\pi(1)},\ldots,x_{\pi(j)},b$。因此对任意有界球 $E$ 内的非负光滑紧支磁窗 $f,g$，用 $G_E$ 表示磁二点限制在球内的积分算子，$w$ 表有界连续非负函数的乘法，实际的未归一桥满足
$$
 \boxed{\quad
   \lim_R\int\exp\left(-\sum_{x\in RE}w(x/R)T_x/(R^3 b(R))\right)
                                  d\Pi_{fg}
             =\langle f,G_E(I+\alpha w G_E)^{-1}g\rangle .
       \quad}                                                       \tag{2}
$$
这里先固定 $w$。$w$ 也可含边界零测的子区域指示。以下在[指数严格小于二时的证明](../../non-gaussianity/branch/identity.md)上作两处更改。只在磁端可见的少数输入上比较算子矩，且消去额外方向时只需一个三阶下界。

## 第一枚时间标记

由[截断矩 (2)](truncate.md#要用的正性)得 $M_1(f,f)\ge0$，允许 $f$ 变号。取 $w$ 为原点附近的逼近单位，$f$ 远离零。有
$$
         \iint f(a) f(b)e^{\mathsf T}Y(|a|) A Y(|b|) e\,da\,db\ge0 .
$$
若 $\int f G=0$，左侧还非正，按[三点的背景核符号](../../non-gaussianity/spectrum/charge.md)在格点先修正成精确正交即可。故如[磁端秩一 (6)](../../non-gaussianity/clock/laplace.md#三点及全部后续插入的端部)，
$$
                   e^{\mathsf T}Y(r) A Y(s)e=\alpha G(r)G(s).
$$
非零性还可用[两窗的三点下界 (3)](flat.md#一致下界的充要条件)，其证明只用当前半径的指数二近纪录。因此 $\alpha>0$。

取 $0\le w=w_l\le1$ 支于 $B_l(0)$、在 $B_{l/2}(0)$ 上为一，$l\downarrow0$。对任一固定非负光滑磁窗 $f$，
$$
     M_1(f,f)\lesssim_f l^3,\qquad
     M_2(f,f)\lesssim_f l^{7/2},\qquad
     M_3(f,f)\lesssim_f l^4.                                       \tag{3}
$$
首式由 $\alpha\int w_l(Gf)^2$，其余由[格胞时间](truncate.md#时间矩的对角尾)的十五阶 $O(l^{10})$ 及首阶插值得到。变号窗的第三式可用正窗支配。现在取光滑径向 $f$ 支在原点之外，满足 $\int fG=0$。由径向性，$Gf$ 在零处的一阶导数也为零，故 $M_1(f,f)=O(l^7)$。由[截断矩 (2)](truncate.md#要用的正性)，
$$
              M_2(f,f)^2\le M_1(f,f) M_3(f,f)=O(l^{11}).
$$
另一方面 $M_2(f,f)=\lim_\epsilon\|T_\epsilon\psi_f^\epsilon\|^2$。先只保留输出质量 $[0,M]$，再令 $\epsilon\downarrow0$，该部分为
$$
 \left\|\mathbf1_{[0,M]}\mathcal R^{1/2}w_l A\mathcal R e f\right\|^2 .
$$
固定 $M$，在 $w_l$ 处到 $f$ 有正距，输入质量的指数尾及[质量壳界](angular.md)足以传极限。若 $A(\mathcal R e f)(0)$ 的这份质量截断非零，按连续性及 $Y_m(r)\gtrsim_M 1/r$，上式至少为 $c l^5$，矛盾。取大球 $E$ 使所有待用径向测试均在其内，用球壳逼近每个半径，得到同一可测向量 $v$，满足
$$
                     A Y(r)e=v G(r)\qquad(r>0) .                    \tag{4}
$$
此处先在任意有界输出质量档上理解。

## 只保留异号的第一步

写 $F(r)=v^{\mathsf T}Y(r)v$，
$B(r,s)=v^{\mathsf T}Y(r) A Y(s)v$。
由 (4) 在 $r=1$ 及[壳界](angular.md)可知 $\|\mathbf1_{[0,M]}v\|\lesssim M$，两项在正距离上均绝对收敛。对两枚实磁分量 $e_1,e_2$ 和实二荷 $A_1,A_2$，用内部转角及反射有同一结论。具体地，旋转 (4) 同时改变输入和插入；保持 $e_1$ 的反射把输出分成偶、奇两部分。下文先不假定实分量交叉的 (4)，而用有向四点界直接去掉同号部分。

在[生成一粒子空间](angular.md#扩大高斯场族及返回欧氏链)时同时取两个实分量，内部 $O(2)$ 作用保持每一级，且与平移和一粒子空间的时空变换对易。因此在质量直积分中按质量作用，核 $A_D$ 对此作用等变。在复化空间记 $\mathsf e=(e_1+\mathrm i e_2)/\sqrt2$、$\mathsf A=A_1+\mathrm i A_2$。在 $A_1Y(r)e_1$ 的四个复项里，$\mathsf A Y(r)\mathsf e$ 和其共轭分别有荷 $3,-3$，$\mathsf A Y(r)\bar{\mathsf e}$ 和其共轭分别有荷 $1,-1$。各槽是不同内部荷的正交投影，故 (4) 在四项上分别成立。令 $\mathsf A Y(r)\mathsf e=u_3 G(r)$ 及 $\mathsf A Y(r)\bar{\mathsf e}=u_1 G(r)$。按[分离链](angular.md#结论)，
$$
 \begin{aligned}
 C&=\operatorname{cum}(U(x),\bar U(y),Z(b),\bar Z(a))\\
  &=\|Y(s)^{1/2}u_1\|^2 G(x-a)G(y-b)
             +\|Y(s)^{1/2}u_3\|^2 G(x-b)G(y-a),\qquad s=|x-y|.
 \end{aligned}
$$
这里链两端使用双线性延拓，两项系数均是 Hermite 平方范数。由[格点交换后的四点界 (2)](../../non-gaussianity/branch/gap.md#从格点交换传到极限)及原复三点 $J(r,s)=2\alpha G(r)G(s)$，
$$
    |K(s)G(x-a)G(y-b)-G(s)C|
                       \le4\alpha^2 G(s)^2 G(x-a)G(y-b).
$$
固定 $s>0$，令 $a$ 趋于 $y$，$b$ 趋于 $x$，则第二项中的 $G(x-b)G(y-a)$ 无界，故 $u_3=0$。因此在[两种实分量的计算](../../non-gaussianity/branch/rankone.md#二荷号与三标记)中可用同样的 $v$，特别
$$
           A_1Y(r)e_1=A_2Y(r)e_2=v G(r),\qquad
           \mathsf A Y(r)\bar{\mathsf e}=2(v+\mathrm i v_2) G(r)/\sqrt2
$$
其中 $v_2$ 为 $v$ 的内部四分之一转角。

## 第三枚标记给出的下界

由 (4)，[分离链](angular.md)的两标记单项在两端以 $G$ 计费，中间是 $F$。于是对非负 $f$，
$$
       M_2(f,f)=\iint w_l(x)Gf(x)F(|x-y|)w_l(y)Gf(y)\,dx\,dy .
$$
这里用[真实时间密度 (3)](truncate.md#时间矩的对角尾)，两项均非负而且积分相同。取一枚固定非零窗，(3) 和 $F$ 递减给 $F(l)\lesssim l^{-5/2}$。因而
$$
            \|\mathbf1_{[0,M]}v\|\lesssim M^{3/4}\qquad(M\ge1).
$$
$F_E$ 因此有界，$B$ 的双重空间行积分也绝对有界。确实两质量在二进档 $L,M$ 上时，两段 Yukawa 核的空间积分付 $C L^{-2}M^{-2}$，$A$ 与两向量付 $C\max(L,M)L^{3/4}M^{3/4}$。乘积在两指标上可和，最低档均取一。这个估计还允许用 $L^2$ 内积和两个 Yukawa 算子范数替代空间行积分。

对任意 $w$ 及实光滑 $f,g$，在[截断矩 (2)](truncate.md#要用的正性)取 $\psi_g^\epsilon+T_\epsilon\psi_f^\epsilon$，得
$$
 \begin{aligned}
 0&\le M_1(g,g)+2M_2(g,f)+M_3(f,f)\\
  &=\int w(x)\left[
         \alpha(G_Eg)(x)^2+2(G_Eg)(x)(F_Eh)(x)
          +\iint B(|x-z|,|x-z'|)h(z)h(z')\,dz\,dz'\right] dx ,
       \qquad h=w G_E f .
 \end{aligned}                                                       \tag{5}
$$
第三阶的每一项由 (4) 成为一份 $B$，前面的可和性给每个排列绝对可积，故直接从实际矩密度积分，不用把含 $A$ 的极限算子视为有界。按 $G_E$ 严格正且像稠密，$h$ 在 $\{w>0\}$ 的 $L^2$ 中稠密，(5) 对它连续。于是可先固定任意离原点有正距的 $h$，使 $w$ 向零点的单位质量收缩，另带一项趋零的光滑背景保证 $w$ 在 $h$ 的支撑上严格正。方括号在零处连续，背景积分有界。取 $(G_Eg)(0)$ 的最小化值，最后让 $h$ 逼近距零为 $s$ 的点，得
$$
                         B(s,s)\ge F(s)^2/\alpha .                 \tag{6}
$$

## 一次加腿消去附加方向

固定 $s>0$，取一个正二荷 $U(x)$ 及任意多枚负二荷 $\bar U(y_j)$，$|y_j-x|=s$，$j=1,\ldots,n$，位置彼此不同。写 $H=F(s)/\alpha^2$、$L=B(s,s)/\alpha^3$、$G=G(s)$。按[分离磁源多项式](../../non-gaussianity/branch/source.md)和[带号的三标记计算](../../non-gaussianity/branch/rankone.md#二荷号与三标记)，设 $p,q_j$ 为对各点的反号磁源响应，$P_U,P_Z$ 分别取原插入及把 $U(x)$ 换为 $Z(x)$ 的多项式。则
$$
 \begin{aligned}
  P_U/\prod_j\alpha q_j^2
      &=\alpha p^2+\sum_j\left(
            \frac{4\alpha Hp}{q_j}+\frac{K(s)}{\alpha q_j^2}\right)
                    +\sum_{i<j}\frac{8\alpha L}{q_i q_j},\\
  P_Z/\prod_j\alpha q_j^2&=p+\sum_j 2G/q_j .
 \end{aligned}
$$
这两式只需 (4) 和第一步的同号消失，尚未把 $L$ 换成 $H^2$。特别 $U$ 的同号相邻内步若不能由一荷连接，两磁腿块中的两端仍由第一步决定。一个正二荷、两个负二荷的块只允许正二荷在中间。其它分组由总荷筛选。多于两磁端的连通量消失用[二磁腿定则](../../non-gaussianity/branch/cumulant.md)。

对 $P_U+tP_Z$ 按[加腿比的证明](../../non-gaussianity/branch/identity.md#每个负二荷恰微分一次)逐个 $q_j$ 微分一次，再共取为 $r$。稳定性给
$$
      \Re\frac{\alpha[p^2+2nHp/r+n(n-1)L/r^2]}{p+nG/r}
                     \ge0\qquad(\Re p,\Re r>0).
$$
取 $r\to\mathrm i,\ p=\mathrm i nG+\epsilon$，送 $\epsilon\downarrow0$ 再送 $n\to\infty$，得 $L\le2GH-G^2$。与 (6) 的 $L\ge H^2$ 合并即得 $H=G$。由 $\|Y(s)^{1/2}(v-\alpha e)\|^2=F(s)-\alpha^2 G(s)$ 有 $v=\alpha e$。于是 (4) 在每一步都只用原磁方向，得到 (1)，两种实插入的矩阵系数亦同[原磁链](../../non-gaussianity/branch/identity.md#磁读数的全部后果)。

## 回到普通桥

(1) 用[真实时间密度 (3)](truncate.md#时间矩的对角尾)积分，右侧各排列分别可积，因为 $G$ 局部可积且每一步都是有界盒上的卷积。所得真实时间的第 $j$ 阶矩为
$j!\alpha^j\langle f,G_E(wG_E)^j g\rangle$，有指数矩，Laplace 变换即 (2)。一般窗及有界的非负权按行和及边界零测逼近即可。这里没有把给定有孔板内的硬命中概率换成有限剂量的极限。
