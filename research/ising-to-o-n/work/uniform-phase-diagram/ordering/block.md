# 有序点的任意次磁窗与两窗间的热响应

沿用[单点高次球谐](point.md)的记号。固定三维最近邻单位球面铁磁的任一有序点，$2\le N<\infty$。取 $X$ 向平移遍历态 $\nu$，$z=X+\mathrm iY$，$B_R=[-R,R]^3\cap\mathbb Z^3$，$W_R=|B_R|^{-1}\sum_{x\in B_R} z_x$。以下为研究推导，待复核。

## 结论

对所有整数 $R,l\ge1$，
$$
   \boxed{\qquad
       -\log \nu(W_R^l)\asymp l+\min\{l^2/R,l^{3/2}\}.
       \qquad}                                                     \tag{1}
$$
常数只依赖 $N,\beta$。这里是同号复矩。两窗的比较见 (5)，将[单对点的热响应](point.md#一对远端的变温)推广到任意小比例的宏观窗。

## 同号标签的齐次多项式

取非负且仅有有限支撑的实数表 $v$，写
$$
          D_l(v)=\nu\left(\left(\sum_x v_x z_x\right)^l\right).
$$
则 $D_l$ 的系数非负，$D_l^{1/l}$ 在非负正交象限凹。还有对任意 $x_1,\ldots,x_l$ 的比较
$$
                   a_l\le\nu\left(\prod_j z_{x_j}\right)\le m^l ,
                  \qquad a_l=\nu(z_0^l),\quad m=\nu(X_0)>0 .         \tag{2}
$$

先在齐次正场有限图取[两源的实稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)。记逼近为 $P(p,q)$，取非负系数且 $P(0,0)>0$ 的尾列，$p,q$ 分别与 $z,\bar z$ 相乘。存在充分高的整数表 $k_i$，使
$$
           Q(p,y)=\prod_i y_i^{k_i} P(p,1/y)
$$
是齐次实稳定多项式，次数 $d=\sum_i k_i$。这里稳定指各变量同时在开上半平面时非零。在 $Q$ 中取
$$
                p_i=v_i+ht/2,\qquad y_i=2t/h .
$$
这仍是齐次实稳定多项式。取 $t^{d-l}$ 的系数保持稳定或给零，由 $t$ 偏导再实专化即得。置 $t=1$ 时原式是正数乘 $P(v+h/2,h/2)$，故所取系数正是其中关于 $v$ 的 $l$ 次齐次部分乘同一个正数。只保留需要的有限变量，其余 $v_i=0$，实专化同样适用。乘 $l!$，按无附加源配分归一，再先后送多项式、周期和撤场极限，得到 $D_l$。各次系数收敛，故由 Hurwitz 得实稳定性，不恒零用[单点式 (1)](point.md#结论)。

对于 $v>0$ 和任意实列 $w$，$D_l(w+t v)$ 只有实根，所以
$D_l(v+t w)=D_l(v)\prod_{j=1}^l(1+c_j t)$，$c_j$ 为实数。对 $1/l$ 次幂求二阶导数，Cauchy 不等式给非正，得所称凹性。连续性放开 $v>0$ 的要求。

取任意两点 $x,y$，在 $D_l$ 中按其余各点的标签作偏导，并只留 $v_x,v_y$。剩余 $a$ 枚标签的二元齐次多项式系数为
$$
         \binom{a}{j}\nu\left(z_x^j z_y^{a-j}\prod_{i\ \mathrm{其余}} z_i\right)
$$
乘同一个正数，乘积按各自的标签次数计算。多项式仍稳定或为零。若非零，令 $v_y=1$ 后根全非正，故除去二项式系数的数列对数凹且无内零。将两个位置合并到 $x$ 或 $y$，按不同位置数归纳，两端值都至少为 $a_l$，中间值亦然。这证 (2) 下界。上界用[稳定多项式的分组不等式](../../phase-diagram/repulsion.md#一同号的复自旋插入)，该文的三分量稳定输入可直接换成上述任意分量 $Q$ 在 $y=2/h,p=v+h/2$ 的实专化。特别是该文 (2) 对这里的任意分组也成立。

## 把同一张表摊开

由 (2) 立即有 $\nu(W_R^l)\ge a_l\ge\exp(-C l^{3/2})$。还有
$$
                      \nu(W_R^l)\ge\exp[-C(l+l^2/R)].                \tag{3}
$$
设 $C_*$ 充分大，仅依赖有序点。若 $R<2C_*$，由 $a_l\ge m^{l^2}$ 即得。否则取
$$
      k=\min\{l,\lfloor R/C_*\rfloor\},\qquad
      b=\lceil l/k\rceil,\qquad p=kb .
$$
据[整表放大式 (5)](point.md#在一个磁窗取出不同标签)，有 $x_1,\ldots,x_k\in B_{\lfloor R/2\rfloor}$ 使 $\nu(\prod_i z_{x_i}^b)\ge(m/2)^{k b^2}$。取 $v=k^{-1}\sum_i\delta_{x_i}$，只保留每个标号恰中 $b$ 次的项，则
$$
             D_p(v)\ge \frac{p!}{k^p(b!)^k}(m/2)^{k b^2}
                          \ge e^{-p}(m/2)^{k b^2}.
$$
最后一步用 $p!\ge(p/\mathrm e)^p$ 和 $b!\le b^b$。

把 $v$ 在 $B_{\lfloor R/2\rfloor}$ 中做所有平移后取平均得 $v'$。由平移不变和 $D_p^{1/p}$ 凹性，$D_p(v')\ge D_p(v)$。而 $v'$ 的支撑在 $B_R$ 内，每点权至多是该大窗均匀权的常数倍。由逐系数非负，$\nu(W_R^p)\ge C^{-p}D_p(v)$。单侧源的[负实根逼近](point.md#在一个磁窗取出不同标签)又给 $\nu(W_R^j)$ 对 $j$ 对数凹，首项一、第二项 $m\le1$，所以 $\nu(W_R^l)\ge\nu(W_R^p)$。用 $p\le 2l$，$k b^2\le C(l+l^2/R)$ 得 (3)。

## 复移

(2) 给 $\nu(W_R^l)\le m^l$，$m<1$ 由单点条件律非退化。取 $r=\max(R,\lceil\sqrt l\rceil)$ 和
$$
              f_x=\delta\frac l{r^2}
                        (r-\operatorname{dist}_\infty(x,B_R))_+ .
$$
在[单点复移](point.md#合并及反向复移)中使用 $f$，窗内一致乘 $e^{-\delta l/r}$，边项总损失至多 $C r^3(\delta l/r^2)^2$，普通正场损失按固定 $R,l$ 撤场后消失。因此
$$
             \nu(W_R^l)\le\exp[-(\delta-C\delta^2)l^2/r] .
$$
取足够小的固定 $\delta$，结合前面各界便得 (1)。

## 两个磁窗之间的真实变温

考虑 $0<\alpha<\theta$，$m_*(\alpha)>0=m_*(\theta)$。取窗 $A=B_R$，$B=L e_1+B_R$，$L\ge4R+4$，分别记相应的平均为 $W_A,W_B$。在零场偶环面上，用 $\mathbb E_q$ 记按 $W_A^q\bar W_B^q$ 插入的图期望，$\mathbb E_0$ 是普通期望，$K$ 为全图格边副本数。两种符号的 $q$ 枚标签在各自窗内均匀求和后，以带标签图的权重新归一化。

设 $q\ge1$。当偶周期边长 $n$ 充分大时，
$$
  \boxed{\quad
   \int_\alpha^\theta (\mathbb E_0 K-\mathbb E_q K)\frac{d\beta}{\beta}
       \ge q\left(\log(L/q)-C-C\min\{q/R,\sqrt q\}\right).
       \quad}                                                       \tag{4}
$$
$C$ 只依赖两端温度和 $N$。特别地，令 $u=\log(L/R)$ 充分大，取 $q=\lfloor c u\max\{u,R\}\rfloor$，$c>0$ 充分小，则
$$
  \boxed{\qquad
    \int_\alpha^\theta (\mathbb E_0 K-\mathbb E_q K)\frac{d\beta}{\beta}
                            \ge c' u^2\max\{u,R\}.
     \qquad}                                                       \tag{5}
$$
允许 $R$ 为 $L$ 的充分小的固定正比例，此时用相距 $L$ 的两窗得到正比于 $L$ 的下界。$R\le u$ 时仍有三次对数的下界。

事实上，积分就是 $\langle W_A^q\bar W_B^q\rangle$ 在 $\alpha$ 和 $\theta$ 两端之比的对数。$\alpha$ 的周期极限中，记 $\nu_v$ 为磁化方向 $v$ 的纯态。在窗的中垂面反射，得
$$
         \nu_v(W_A^q\bar W_B^q)\ge
          |\nu_v(W_A^q)|^2=|v_1+\mathrm i v_2|^{2q}|\nu(W_A^q)|^2.
$$
等号因为窗的实向量平均在 $\nu_v$ 中具有轴对称性，按长度条件化后可对方向使用与[单点](point.md#一对远端的变温)相同的球谐投影。对 $v$ 均匀积分，方向因子平均至少是 $(2/N)^q$，再用 (1)。

在 $\theta$ 用
$$
              \langle W_A^q\bar W_B^q\rangle
                      \le q!\langle W_A\bar W_B\rangle^q .
$$
取 $W_A,\bar W_B$ 为两种源，前者强度 $t$ 后者一，平衡性给 $t^q$ 系数恰为左边除以 $(q!)^2$。近似多项式关于 $t$ 的非零根全负实，可按[单个乘积变量](../../continuity/charge-face.md)的论证。于是系数至多为一次项的 $q$ 次幂除以 $q!$，这里先按常数项归一。$\theta$ 的周期极限中一次项至多 $C/L$，由[无磁化最大相关界](../../continuity/maximal.md)。先固定 $L,R,q$，把下界减半、上界加倍即可回到有限环面。取 $q!\le q^q$ 即得 (4)。所选 $q$ 给 $\log(L/q)\ge u-O(\log u)$，$\min(q/R,\sqrt q)\le\sqrt c\,u$，给出 (5)。

上式仍需对负积分作上界。若 $R<\epsilon\sqrt q$，则两端从半径 $R$ 到 $\epsilon\sqrt q$ 的切口仍满足[逐壳正响应 (10)](point.md#哪些温度响应已经有利)，因各自的全部 $q$ 枚标签都在切口以内。
