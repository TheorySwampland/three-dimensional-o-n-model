# 同号一荷、二荷与交替圈的匹配公式

**有限图推导，待复核。** 任意铁磁单位圆图，非负纵场 $h_x$。在两份相同物理图上，用 $z_x=e^{\mathrm i\theta_x}$、$\theta=\alpha+\delta,\ \theta'=\alpha-\delta$。沿用[真实接合](../conductance/contact.md#交点上的两次配对)的双份展开。无向重数和标号给定以后，和层 $A$ 及差层 $D$ 的配对条件独立同律。只在差层读开迹时间。写
$$
 \ell_\gamma=\sum_x R_{\gamma,x},\qquad
 I_{\gamma\eta}=\sum_x R_{\gamma,x}R_{\eta,x}\quad(\gamma\ne\eta).
$$
每条开迹在下文的匹配中视作一个顶点，$\mathfrak m$ 为任意两两不交的无序开迹对所成的集合，$\partial\mathfrak m$ 是它用到的开迹集。

## 无端色扰动

取 $u,v\ge0$，则
$$
 \boxed{\begin{aligned}
  &\Big\langle\exp\sum_x
            [u z_x\bar z'_x+v z_x^2\bar z_x'^2]\Big\rangle\\
  &=E\sum_{\mathfrak m}
       \prod_{\{\gamma,\eta\}\in\mathfrak m}(2v I_{\gamma\eta})
       \prod_{\gamma\notin\partial\mathfrak m}(1+u\ell_\gamma)\\
  &\le\exp\sum_x\big[u m_x^2+v U_x^2\big],
 \qquad m_x=\langle z_x\rangle_h,\quad U_x=\langle z_x^2\rangle_h.
 \end{aligned}}                                                     \tag{1}
$$
最后一行在物理图上逐项用[同汇点次乘](../../switch/visit/bridge.md#软二矩)。每份只出现一种符号的磁标，按一枚一荷或一枚完整二荷分组。若先提出所有 $1+u\ell_\gamma$ 的乘积，剩余匹配中每条边的权为
$$
                 \frac{2v I_{\gamma\eta}}
                    {(1+u\ell_\gamma)(1+u\ell_\eta)} .
$$

核对第一行到第二行。差层的两种标记分别是 $e^{2\mathrm i\delta_x}$ 和 $e^{4\mathrm i\delta_x}$。在向量配对中用两枚或四枚 $e_+=(1,\mathrm i)^{\mathsf T}$ 表示。所有配对用双线性内积，$e_+^{\mathsf T}e_+=0$，故任意标腿间的连接都给零。把各组标腿拆下，再把原半边在每组内补配，未标图只能在若干**互不相同的开迹**上各选一段。闭圈及同迹多次入选都会在两枚标腿间留下内积零。

若某点原有 $d$ 对，全部标腿共 $2k$ 枚，顶点配对系数比为 $2^{-k}d!/(d+k)!$。对每组 $2j$ 枚标腿，回补有 $(2j-1)!!$ 种等价选择，给定一组无序的 $j$ 个段，安放的系数除以此重数得到 $(2j)!/(2j-1)!!=2^j j!$。取段有序时再除以 $j!$。全部相乘恰得 $d!/(d+k)!$，等于所选不同段的单纯形时间乘积均值。指数列中标记有自己的编号，最后除标记数的阶乘。二荷每次给一对开迹的两个次序，故留下 $2v$。这也证明允许同点多枚标记时的公式。有限图各展开由有界自旋和指数列绝对收敛，等式部分还可取复 $u,v$。

## 端色矩阵

把每枚场端因子改成
$$
      2h_x(\cos\alpha_x,\sin\alpha_x)
          K(\cos\delta_x,\sin\delta_x)^{\mathsf T},
$$
以原双份图配分为分母，记新配分比为 $Z_K(u,v)$。行指标是 $A$，列指标是 $D$。允许 $K$ 为复矩阵。设
$$
         B=KK^{\mathsf T},\qquad g=Ke_+,\qquad C=gg^{\mathsf T}.
$$
把配对的两份场端匹配合并成[交替圈](../antibubble/cycle.md#双份图及交替圈)。对每条 $D$ 迹 $\gamma$ 指定一个矩阵 $T_\gamma$，以 $\mathcal T(T)$ 表示在各圈内按次序取矩阵乘积的迹，再对所有圈取乘积。这些矩阵对称，所以每圈次序的反向不改结果。则
$$
   \boxed{\quad
       Z_K(u,v)=E\sum_{\mathfrak m}
            \prod_{\{\gamma,\eta\}\in\mathfrak m}(2v I_{\gamma\eta})
            \ \mathcal T(T),\qquad
       T_\gamma=
       \begin{cases}
          C,&\gamma\in\partial\mathfrak m,\\
          B+u\ell_\gamma C,&\gamma\notin\partial\mathfrak m .
       \end{cases}
    \quad}                                                          \tag{2}
$$
事实上，未标 $D$ 迹的颜色在两端相同，缩并给 $B$。取过标记的迹在两端各留一枚 $e_+$，缩并给 $C$。未入匹配的顶点可以任选单标。每条 $A$ 迹只把两端颜色等同起来，恰好给上述按圈求迹。此处没有对一般 $K$ 主张正性。

取 $K=\operatorname{diag}(1,r)$，$|r|<1$ 实，于是两份物理纵场为 $h(1-r),h(1+r)$，$B=\operatorname{diag}(1,r^2)$，$g=(1,\mathrm i r)^{\mathsf T}$。一个圈的长度以下按 $D$ 迹的数目 $k$ 计。把 (2) 中的全部单标也展开。该圈上没有标记时贡献 $1+r^{2k}$。若有 $j\ge1$ 个被标的 $D$ 顶点，令相邻被标顶点间的弧长为 $d_1,\ldots,d_j$，每段按经过的 $A$ 迹数目计，有 $d_i\ge1,\ \sum_i d_i=k$。此时圈贡献
$$
                \prod_{i=1}^j g^{\mathsf T}B^{d_i-1}g
                       =\prod_{i=1}^j (1-r^{2d_i}).                 \tag{3}
$$
故非负 $u,v$ 下每一项均非负，点端的虚数已消去。此时物理上界为
$$
  \frac{Z_K(u,v)}{Z_K(0,0)}
      \le\exp\sum_x
        [u m_x^- m_x^++v U_x^- U_x^+],
$$
上下标 $\pm$ 使用相应场。式 (3) 的标记会修改圈上的颜色，不能仅以未标图的改权代替。

## 一枚标记

取齐次场、周期图，$V$ 为体积。以未标圈因子的乘积改权再归一，所得期望记为 $E_r$。对一组被标 $D$ 迹 $J$，令 $c_r(J)$ 为有标和无标的圈因子比值，按 (3) 计算。于是
$$
 \begin{aligned}
    V m^-m^+ &= E_r\sum_\gamma
                    \frac{1-r^{2k(\gamma)}}{1+r^{2k(\gamma)}}\,\ell_\gamma,\\
    V U^-U^+ &= E_r\sum_{\gamma\ne\eta}
                             c_r(\{\gamma,\eta\}) I_{\gamma\eta}.
 \end{aligned}                                                       \tag{4}
$$
分别是 $u,v$ 一次系数。两迹异圈时比值为各自单顶点因子的乘积，同圈时为 $(1-r^{2d})(1-r^{2(k-d)})/(1+r^{2k})$，其中 $d$ 是一段弧长。在[长圈结论](arc.md)的条件下，按原图上的真实交点取样时该比值趋于一。式 (4) 本身使用 $E_r$，两种图律不同。
