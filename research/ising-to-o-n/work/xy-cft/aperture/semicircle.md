# 两色都有异号时的单轴配分比

**原格推导，待复核。** 承接[半圆外角](../risk/half.md)和[有噪磁表](../risk/even.md)。任意外角下，只将一色的合成场换成绝对值，另一色仍保留所有正负。单轴磁矩的逐系数下界允许在前两文的公式中仅付这一次改动的实际配分比。该比可以很大，本页未给任意外角下的一致常数。

## 对一色逐系数

任意有限铁磁 XY 图。取两条正交轴 $X,Y$，令 $z=X+\mathrm iY$。各内点合成场写为 $(u_i,w_i)$，两组分量都可有正负，$h_i\ge\sqrt{u_i^2+w_i^2}$。例如固定外角时，$h_i$ 可用入射的所有外场键强度之和。$Z(u,w)$ 只算内部点和合成场，省去完全在外部的常数权。下标 $+$ 表场 $(h,0)$，$\perp$ 表场 $(0,h)$，$\xi$ 表原场。记
$$
      \Lambda_X=\frac{Z(|u|,w)}{Z(u,w)},\qquad
                         \Lambda=\min_X\Lambda_X .
$$
在所有公共正交轴中取小。任意 $X$ 都有 $\Lambda_X\ge1$，因为 $Z(u,w)$ 在 $u=0$ 处的 Taylor 系数非负，给定幅度后即为零场 Ising 的磁矩。$u$ 只有一个符号时 $\Lambda_X=1$。

取 $F$ 为非负系数的第一色分量多项式，可重复位置。则
$$
     \boxed{\quad Z(u,w)\left(E_{u,w}F-E_\perp F\right)
               \text{ 关于 }u\text{ 在零处的 Taylor 系数均非负。}\quad} \tag{1}
$$
这里 $w,h$ 固定，展开时不把 $h$ 看作 $u$ 的函数。于是
$$
    |E_\xi F-E_\perp F|\le
           \Lambda_X(E_{|u|,w}F-E_\perp F)
             \le\Lambda_X(E_+ F-E_\perp F).                         \tag{2}
$$
第二步将 $X$ 展成复荷并用[对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，增加到场 $h$。第一步用实自旋有界给出的整函数展开。相比直接引用 $u\ge0$ 时[单轴磁矩 (2)](../risk/half.md#一个投影的全部磁矩)，这里使用了有号 $u$ 的全部系数。

证明 (1) 只需对任一第一色单项式 $M$ 得到
$$
               E_{0,w}(F M)\ge E_{0,w}M\, E_\perp F .
$$
写 $X_i=a_i\sigma_i,\ Y_i=(1-a_i^2)^{1/2}\tau_i$。给定 $a$ 后，两色符号是独立的 Ising。在场 $(0,w)$ 下，第一色为零场，故条件的 $F,M$ 均值 $f(a),g(a)$ 非负、随 $a$ 逐点递增，条件的乘积均值至少为 $f g$。参考 $\perp$ 的幅度律正关联，且 $(0,w)$ 的幅度律相对 $\perp$ 的密度 $L(a)$ 随 $a$ 递增，见[同一单轴比较的密度 (3)](../risk/half.md#一个投影的全部磁矩)。因此
$$
         E_{0,w}(F M)\ge E_\perp(fgL)
                      \ge E_\perp f\,E_\perp(gL)
                      =E_\perp F\, E_{0,w}M .
$$
关键是将 $g$ 连同真实密度一起放在正关联的一边。未断言带任意符号的实际幅度律正关联。

## 中性亏损

对长度为偶数的位置表 $i_1,\ldots,i_n$，允许重复。置
$$
      Z_\sigma=\prod_j z_{i_j}^{\sigma_j},\qquad
      C_\sigma=E_+ Z_\sigma,\qquad
      D_\sigma=C_\sigma-\Re E_\xi Z_\sigma,\qquad
      q_\sigma=\sum_j\sigma_j ,
              \qquad \sigma_j\in\{\pm1\}.
$$
对所取的实际轴，$D_\sigma\ge0$。由 (2) 取 $F=\prod_j X_{i_j}$ 并乘以 $2^n$，
$$
          \sum_\sigma D_\sigma
              \le 2(1+\Lambda_X)
                  \sum_{\sigma:\ q_\sigma\equiv2\bmod4} C_\sigma .    \tag{3}
$$
确实 $E_\perp Z_\sigma=\mathrm i^{q_\sigma} C_\sigma$。中性项与实际轴无关，故可以在右端取最优轴。例如
$$
  0\le E_+(s_i\cdot s_j)-E_\xi(s_i\cdot s_j)
                        \le 2(1+\Lambda) E_+ z_i z_j .
$$
若有轴使 $u\ge0$，直接用 (1) 可在 (3) 去掉 $1+\Lambda_X$，恢复半圆结论。

## 高斯报告

按[有噪磁表的记号](../risk/even.md)，取逐点精度 $\lambda_i$，读双分量 $Y_i^{\rm obs}=\sqrt{\lambda_i}s_i+N_i$。$p_\xi,p_+$ 为输出相对标准纯噪声 $\gamma$ 的密度，$p_+^{[A]}$ 将全部精度乘 $A$。$\mathcal P$ 对两种分量各自施加一次全表共同反号并平均，取任意固定坐标系，$+$ 取相应第一色。令
$$
 d_1^2=\sum_i\lambda_i(E_+z_i)^2,\qquad
 d_2^2=\sum_{i,j}\lambda_i\lambda_j(E_+z_i z_j)^2 .
$$
任一固定 $1\le p<\infty$ 有 $C,A$ 只依赖 $p$，使
$$
 \boxed{\begin{aligned}
   \|\mathcal P(p_\xi-p_+)\|_{L^p(\gamma)}
       &\le C\Lambda d_2\,\|p_+^{[A]}\|_{L^2(\gamma)},\\
   \|p_\xi-p_+\|_{L^p(\gamma)}
       &\le C(d_1+\sqrt{\Lambda d_2})\,\|p_+^{[A]}\|_{L^2(\gamma)} .
 \end{aligned}}                                                     \tag{4}
$$
具体在[整张量估计 (3)](../risk/even.md#整个张量)中，先用 (3) 支付中性，再对当前坐标的非中性付两倍总和。因此偶数阶的实部总亏损至多
$6\Lambda \sum_{|q_\sigma|\ge2} C_\sigma$。只含各偶次分量的张量线性地使用此量，通常的张量用
$|C_\sigma-E_\xi Z_\sigma|^2\le 2 C_\sigma D_\sigma$
后只多付平方根。奇数阶直接由全对齐给出，仍只付 $d_1$。再用[留出两条同号路 (2)](../risk/even.md#留下两条同号场路)及相同的 Hermite 求和即得 (4)。

在[对应小盒](../column/test.md)中，三维临界原格，盒边长 $R$，外角距离至少 $KR$。采用其中任意有限秩的线性高斯表，算子范数条件为 $\|R^{3/2}w_{\rm obs}\|_{2\to2}\le C_0$。则
$$
         \|p_\xi-p_0\|_{L^p(\gamma)}
              \le C_{p,C_0} \sqrt{\Lambda}\, K^{-\alpha},
                   \qquad \alpha>1/2 .                              \tag{5}
$$
这里 $p_0$ 为同图无外角的报告密度。先取 $\lambda_i=C_0^2/(R^3 A_R^2)$ 于小盒内。由[全正硬壁及重叠估计](../column/overlap.md#给定任意外角后的一小盒)，$d_1\lesssim K^{-\alpha}$，$d_2\le d_1^2$，并且每份固定放大后的 $L^2$ 密度范数一致有界。后一句由[分色后的矩界](../column/overlap.md#分色后的一切阶数)的 $C^k(k!)^{\beta_0/3}$ 及 Hermite 正交求和得到，$\beta_0<3/4$。比较 $p_+$ 与 $p_0$ 时在 (1)–(4) 取 $u=w=0$ 并保留原上盖场 $h$，费用为 $\Lambda=1$。最后用算子范数至多一的线性变换再补独立高斯，纯噪声仍是标准律，密度差的 $L^p$ 范数不增。得 (5)。

## 比值的概率意义

在 $(|u|,w)$ 下给定全部幅度。第一色作带幽灵点的 FK，所有场键在幽灵点钉成正号。将实际场键分别标记为正组和负组。则
$$
   \Lambda_X^{-1}
     =\Pr_{|u|,w}\{\text{删去幽灵点后，无一第一色开簇
                      同时接到正组与负组的开场键}\}.                 \tag{6}
$$
对固定幅度作开边展开后，两种第一色配分相差的正是禁止同一个簇被要求两个相反符号。第二色的配分不动。再按折叠后的幅度律平均便是 (6)。所以即使第二色的指定冲突很多，(5) 也只对第一色收费。特别只要能为每份外角选一枚轴使 (6) 的概率远大于 $K^{-2\alpha}$，右侧便趋零。大量近邻的指定冲突仍可能使 (6) 很小，不能据此宣称任意外角的统一混合。
