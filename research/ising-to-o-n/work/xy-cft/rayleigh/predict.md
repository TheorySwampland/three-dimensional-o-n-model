# 实际白表减去线性预测后的一槽逆二点

**原格定理，研究推导待复核。** 采用[一槽空间差分](moment.md)的三维临界自由 XY。以下只用有界倍数的盒，剂量可为任意固定常数，所有估计一致于原格半径 $R$。相较于[连续场的磁预测正则性](../gradient/regular.md)，这里不假定 W，允许对实际报告再取任意固定阶导数，并在一条磁腿上直接使用真实逆二点。空间二阶差分的幂只取到 $3/2$ 以下。

## 结论

用 $S=s/\sqrt{X_R}$，在 $D=Q_{C_0R}$ 取其两色真实协方差 $\Sigma$。对任意确定线性算子 $B$，$\|B\|_{\rm op}\le1$，读实际有限表
$$
             Y=\sqrt t B S+G,\quad
             m(y)=E[S\mid Y=y],\quad n(y)=y-\sqrt t Bm(y),
                    \qquad 0<t\le T .
$$
$G$ 是独立标准高斯。报告维数、窗的符号及重叠方式任意。记
$$
   r(y)=m(y)-\sqrt t\,\Sigma B^* n(y),\quad
   m_{\rm lin}(y)=\sqrt t\,\Sigma B^*(I+t B\Sigma B^*)^{-1}y .
$$
对任意固定 $1\le q<\infty$、整数 $k\ge0$，以 $D_y$ 表报告变量普通导数，所有张量槽均求平方和，有
$$
 \boxed{\quad
     \|\Sigma^{-1/2} D_y^k r\|_{L^q(\mu_Y;{\rm HS})}
       +\|\Sigma^{-1/2} D_y^k(m-m_{\rm lin})\|_{L^q(\mu_Y;{\rm HS})}
                   \le C_{q,k,T}\, t^{\max(3,k)/2}.
 \quad}                                                             \tag{1}
$$
若取 $B=I$，$C(y)=\operatorname{Cov}(S\mid Y=y)$，特别有
$$
 \boxed{\quad
      \|\Sigma^{-1/2}( C(y)-\Sigma(I+t\Sigma)^{-1})\|
                                _{L^q(\mu_Y;{\rm HS})}
                                 \le C_{q,T} t .
 \quad}                                                             \tag{2}
$$
这里是减去协方差相同的高斯信号的后验协方差。没有将 $C(y)$ 在任意实际报告上逐点同 $\Sigma$ 比较。

## 只给第一槽扣配对

设 $M_j=E S^{\otimes j}$。对一枚额外根 $x$ 和有序表 $I=(i_1,\ldots,i_j)$，写
$$
           T_j(x;I)=M_{j+1}(x,I)
             -\sum_{a=1}^j\Sigma_{x i_a} M_{j-1}(I\setminus i_a).
$$
零、一、二次均为零；删除按标签计算。对任意 $H>0$ 有
$$
       \|M_j\|+\|\Sigma^{-1/2} T_j\|
                    \le C_H H^{-j}\sqrt{j!}.                       \tag{3}
$$
逆根只作用在 $x$，所有自由指标均用 $D$。

先说明为何可要求任意 $H$。对固定倍数的扩大盒 $D'$ 及两份独立真样本，有
$$
           E\exp(A\langle S|_{D'},S'|_{D'}\rangle)\le C_A
                              \qquad(0<A<\infty).                 \tag{4}
$$
把 $D'$ 分成宽 $\ell=\lfloor cR\rfloor$ 的小盒，分固定有限色，使同色扩大到四倍后的盒互离。对同色各盒中的两份真角，用[任意记录的正向删边 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)及 H，在两张图各付 $e^{C m}$ 后由扩大自由盒的独立乘积上盖，$m$ 是盒数。对颜色用 Hölder，所需单盒剂量只多乘固定的色数。在每个扩大自由盒，按本尺度 $\sqrt{X_\ell}$ 归一的两色磁矩仍有 $C^j\sqrt{j!}$ 的平方和范数。确实用同色 Wick 及增边，把每对上盖为全格二点，按[单盒平方行和 (2)](moment.md#避开一条指定配对边)计算。于是两份独立样本的重叠在该单位有一致的小剂量指数矩，因第 $j$ 项正是上述张量平方乘剂量 $j$ 次幂除以 $j!$。取 $c$ 充分小，$A X_\ell/X_R$ 乘色数在此小剂量范围，盒数只依赖 $A$ 和几何。有限小半径直接用自旋有界。此证法只需固定 $A$，没有给出[全剂量压力](../channel/overlap.md)中随 $A$ 的幂次。

(4) 的级数逐项非负，故得到 (3) 的首项，且对任意固定倍扩大盒也成立。由三角不等式及 $\|\Sigma\|_{\rm HS}\le C$，未乘逆根的 $T_j$ 也有同一界，换大 $H$ 可吸收 $j$ 的固定幂。

对 $T_j$ 的第一槽，先给任一枚 $i_a$，将 $M_{j+1}$ 与这枚配对项合并，变成两组的协方差。其余 $j-1$ 项中第一槽已配往其它位置。故与[避开一条指定配对边 (3)](moment.md#避开一条指定配对边)相同，每项都可由第一槽不与 $i_a$ 相配的 Wick 积上盖，至多多付 $j$。第一槽与其余任一点相距至多 $r$ 的部分因而仍有 $C^j\sqrt{j!}(r/R)^{3/2}$ 的平方和范数界。在补集上，使用该文的[高阶格差](moment.md#第一槽外部统一用一张表)于 $M_{j+1}$ 或每项的 $\Sigma$。由同样的降阶步骤，对任意 $1<\beta<3/2$ 有
$$
             \|\Delta_h^2 T_j\|
                      \le C_\beta^j\sqrt{j!}(h/R)^\beta .
$$
与未乘逆根的任意 $H$ 零阶界插值，用任意 $1<\alpha<\beta$ 替代 $\beta$，则前因子可取 $C_{\alpha,H} H^{-j}\sqrt{j!}$。二阶差降到一阶再用[延拓与真实频率比较](moment.md#从高阶差降到一阶)，得到 (3)。此处只在最后一步才取有限盒的逆矩阵。

## 高斯分母及全部固定阶导数

以 $\gamma$ 为报告空间标准高斯律，$\ell=d\mu_Y/d\gamma$。普通有序 Hermite 张量取由 $\exp(u\cdot y-|u|^2/2)$ 在零点的各次导数 $H_j(y)$。由条件高斯平移，
$$
 \begin{aligned}
   \ell(y)&=\sum_{j\ge0}\frac{t^{j/2}}{j!}
                 \langle B^{\otimes j} M_j,H_j(y)\rangle,\\
   \ell(y)r(y)&=\sum_{j\ge3}\frac{t^{j/2}}{j!}
             \langle (I\otimes B^{\otimes j}) T_j,H_j(y)\rangle .
 \end{aligned}                                                      \tag{5}
$$
第二行只在最后 $j$ 槽取内积。确实分子 $\ell m$ 插入一枚 $S$。而 $\ell n$ 是 $y\ell-\nabla_y\ell$，在 Hermite 级数中增加一槽，乘 $\sqrt t\,\Sigma B^*$ 后正好扣去根的全部单配对项。

由 (3) 和高斯正交，$\ell$ 及 $\Sigma^{-1/2}\ell r$ 的上述级数在任意固定剂量与任意固定阶导数下均收敛于 $L^2(\gamma)$。$k$ 次导数的平方和只多付 $j^{\underline k}$，且 $j<k$ 项消失。高斯超收缩允许把二阶换成任意固定阶 $q\ge2$，每个 $j$ 次项至多再乘 $(q-1)^{j/2}$，Hilbert 值版本可按分量用平方和的三角不等式。由此
$$
  \|D_y^k\ell\|_{L^q(\gamma;{\rm HS})}\lesssim_{q,k,T} t^{k/2},
  \qquad
  \|\Sigma^{-1/2}D_y^k(\ell r)\|_{L^q(\gamma;{\rm HS})}
                   \lesssim_{q,k,T} t^{\max(3,k)/2}.
$$
从更高固定剂量向下降级，按[高斯反超收缩 (5)](../screen/erase.md#将高矩化为一次混合范数)得 $\|\ell^{-1}\|_{L^q(\gamma)}\le C_{q,T}$。其所需的高剂量二阶界仍由 (3) 第一项保证。对商微分后用 Hölder，包含各个分母和由 $\gamma$ 换回 $\mu_Y$ 的一份 $\ell$，证明 (1) 首项。

最后
$$
        \Sigma^{-1/2}(m-m_{\rm lin})
          =(I+t\Sigma^{1/2}B^*B\Sigma^{1/2})^{-1}\Sigma^{-1/2}r .
$$
中间的算子为确定收缩，故 (1) 成立。用 $D_y m=\sqrt t\, C(y) B^*$ 即得 (2)。这里用的是实际报告的条件导数，未给定真方向或另行加正场。

(1) 还允许将 $\Sigma^{-1/2}r$ 的估计换成 $R\Delta_1 r$ 及 $(R/h)^\alpha\Delta_h^2 r$ 的估计，$\alpha<3/2$。在边界外仍用同一张原报告，只将预测目标根向外扩。证明在 (5) 中把 (3) 换成上述相应差分即可。盒的大小仍按自然尺度的固定倍取，未控制把总报告体积放大后的常数。
