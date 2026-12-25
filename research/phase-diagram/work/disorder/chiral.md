# 加场后的稀疏矩阵预解式与行列选择

研究推导，待复核。有限最近邻球面图，度数至多六，键强 $\beta>0$，纵轴 $X$ 有齐次场 $h>0$，$N\ge3$。用[左右零向量](kernel.md)的零场概率律、$X,D,T$ 和 $\kappa$。$D$ 在行空间按内轴半径 $b_i$ 重复，$T$ 包括普通边和单点标签。自旋坐标用下标同矩阵区分，四元数上只用 Hermite 行列式。置
$$
   L=D^{-1/2}X T^{-1/2},\quad Y=L^{-1},\quad
   H=\begin{pmatrix}0&L\\ L^*&0\end{pmatrix},\qquad t=h^2/2 .
$$
$H$ 是只连行和列的稀疏 Hermite 矩阵，各处的局部行列数是随机的。记
$$
   \mathcal P=
    \begin{pmatrix}
      t(LL^*+tI)^{-1}&\sqrt t (LL^*+tI)^{-1}L\\
      \sqrt t L^*(LL^*+tI)^{-1}&I-t(L^*L+tI)^{-1}
    \end{pmatrix}.
$$
它是列阵 $(\sqrt t I,L)^{*}$ 的像上的正交投影，也是列阵 $\binom{\sqrt t Y^*}I$ 的像上的正交投影。除右下块的恒等阵和对角块系数外，这些块来自 $H$ 在虚频率 $\sqrt t$ 的预解式。等价地，可只用 $H^2+tI$ 的逆计算。

## 改权及点强度

用下式将零场矩阵环境改权，记新期望为 $\mathbb E_h$，
$$
   \frac{d\mathbb P_h}{d\mathbb P_0}
      =\frac{\det(I+t YY^*)}{Z(h)/Z(0)},\qquad
       \frac{Z(h)}{Z(0)}
          =\mathbb E_0\det(I+t YY^*).
                                                                    \tag{1}
$$
最后的等式见[把全部列都用于源](kernel.md#把全部列都用于源)。写 $m_i=\langle X_i\rangle_h$，$K_{ij}=\langle Y_iY_j\rangle_h$。则对每处 $i$，
$$
  \boxed{\quad
   \mathbb E_h\sum_{u:\,{\rm 行}\ i}\mathcal P_{uu}=h m_i/2 .
   \quad}                                                           \tag{2}
$$
特别地若 $V$ 是点数、$\sigma_\ell$ 是 $L$ 的奇异值，含全部重数，则
$$
        \frac1V\sum_i m_i
            =\frac hV\mathbb E_h\sum_\ell
                              \frac1{\sigma_\ell^2+h^2/2} .
$$
此式仍在随 $h$ 改权的矩阵律下，不能直接换为零场律。

## 全部行列的联合公式

给定环境和投影 $\mathcal P$，抽取与其秩相同数目的坐标，某个集合 $E$ 的概率是 $\det\mathcal P_{E,E}$。这些数非负且和为一，由压缩行列式按行的多重仿射展开可知。等价地，写
$$
      U=\binom{\sqrt t Y^*}I (I+t YY^*)^{-1/2}.
$$
给行、列坐标分别置非负权 $x_i,y_a$，按点或标签重复。若 $I$ 是所取行、$J$ 是**没有取到的列**，则
$$
 \begin{aligned}
   \mathbb E[x^I y^J\mid\mathcal P]
      &=\det\left(U^*\operatorname{diag}(x,1/y)U\right)
                      \prod_{\text{全部列}}y_a\\
      &=\frac{\det(I+t\,\operatorname{diag}(\sqrt y)
                       Y\operatorname{diag}(x)Y^*
                                \operatorname{diag}(\sqrt y))}
                    {\det(I+tYY^*)}.
 \end{aligned}                                                       \tag{3}
$$
其中 $x^I,y^J$ 都按有编号坐标相乘。零值或复数按多项式延拓。

记 $\zeta_i=X_i+\mathrm iY_i$，令
$$
          \widehat y_i=\frac1{b_i}\sum_a c_a T_a v_{a,i} y_a .
$$
求和按标签，不按实际份数。若 $x,y$ 是确定表，或只额外使用内轴以外的投影，则
$$
    \boxed{\quad
       \mathbb E_h[x^I y^J]
              =\left\langle\exp\left[
                   \frac h2\sum_i\big((x_i-1)\zeta_i+
                                 (\widehat y_i-1)\bar\zeta_i\big)
                                 \right]\right\rangle_h .
          \quad}                                                    \tag{4}
$$
确实对 (3) 先按 (1) 取消分母，在每个外投影上用[删列公式](resonance.md#删除任意多列)。被删的标签给核空间的压缩 $\sum_a c_a T_a v_{a,i} y_a=b_i\widehat y_i$，另一组则按 $b_i x_i$。因原场 $h/2$ 加在两组源上，角荷平衡把各阶的两份 $h/\sqrt2$ 合成 $t$，得到 (4)。在 $x_i=y_a=1$ 作一次 $x_i$ 微分，便是 (2)。

只记录被删的列 $J$ 时，删去后得到精确的有场核空间律。具体地，在每个内轴外投影下，$|J|=r$ 时余下矩阵按[少 $r$ 列的测度](resonance.md#删除任意多列)乘 $(t/2)^r\det M(b)^2$，再按给定外投影的正场与零场配分比归一。外投影本身按实际正场边缘取样。这与[在行上缩放的列模型](plucker.md#行表和投影)一致。

## 角响应的两项分解

取实点表 $f$，按[左右零向量的延拓](kernel.md#把全部列都用于源)置 $\widetilde f_a$，使 $\widehat{\widetilde f}_i=f_i$。在每点还有非负数
$$
      v_i(f)=\frac1{b_i}\sum_a c_a T_a v_{a,i}
                                   (\widetilde f_a-f_i)^2
                       \le C_\beta\sum_{j\sim i}(f_i-f_j)^2 .
$$
把行列上 $(f,\widetilde f)$ 的重复表写作 $g$。设
$$
    A(f)=\sum_{\rm 行} f_i\mathcal P_{uu}
             -\sum_{\rm 列}\widetilde f_a (1-\mathcal P_{uu}) .
$$
有
$$
 \boxed{\begin{aligned}
   \frac{h^2}2\sum_{ij} K_{ij}(f_i-f_j)^2+
                \frac h2\sum_i\langle X_i v_i(f)\rangle_h
      &=\mathbb E_h\left[
       \frac12\sum_{u,v}|\mathcal P_{uv}|^2(g_u-g_v)^2\right]
             +\operatorname{Var}_h A(f).
 \end{aligned}}                                                       \tag{5}
$$
方差用矩阵环境律。左边第二项在零与
$C_\beta h\sum_i m_i\sum_{j\sim i}(f_i-f_j)^2$
之间，由给定各点除 $X$ 符号外全部自旋资料后符号均值非负。若改用[原单点标签的矩阵](resonance.md)，只在单点标签上放 $T_a=b_i$，普通边的相应权取零，用列阵 $\binom{\sqrt t Y^*}I$ 定义投影，那么 (5) 的左边第二项可以完全去掉；但此时不能把 $Y$ 写成上文稀疏方阵 $L$ 的逆。

在 (4) 中取 $x_i=e^{\mathrm i u f_i}$、$y_a=e^{-\mathrm i u\widetilde f_a}$，对数在 $u=0$ 的负二阶导数是左边。具体地，指数的一阶项为 $-u h\sum_i f_iY_i$，二阶项由 $f_i^2,\ f_i^2+v_i(f)$ 给出，实部相加后用 $h\sum_j K_{ij}=m_i$。虚部由共同反号 $Y\mapsto-Y$ 消去。另一方面，先给定投影，所取行和未取列之间的加权差的条件均值恰是 $A(f)$。由 (3) 或对压缩行列式取两阶，其条件方差为 $\operatorname{tr}(\mathcal P D_{g^2}-\mathcal P D_g \mathcal P D_g)$。应用 $\mathcal P^2=\mathcal P$ 并作全方差分解得到 (5)。

## 总选取数的集中

记 $R_t=t(LL^*+tI)^{-1}$，$K=|I|=|J|$。在任意有限图上
$$
  \begin{aligned}
       \mathbb E_h\operatorname{tr} R_t
              &= \tfrac12 h\sum_i m_i,\\
       \mathbb E_h\operatorname{tr} R_t^2
              &=\tfrac h4\sum_i (m_i-h\partial_h m_i)
                         +\operatorname{Var}_h(\operatorname{tr}R_t).
  \end{aligned}                                                       \tag{6}
$$
事实上给定矩阵后，$K$ 的生成函数为 $\det(I+(z-1)R_t)$，由 (3) 在 $x_i=z,y_a=1$ 得到。故条件方差恰为 $\operatorname{tr}(R_t-R_t^2)$。未给定矩阵时由 (4) 得 $Z(h\sqrt z)/Z(h)$，在一处读取方差为 $h\sum_i(m_i+h\partial_hm_i)/4$。两者相减即得 (6)。因此当 $h$ 固定时，环境中每体积的 $\operatorname{tr} R_t$ 的方差至多 $h\sum_i m_i/(2V^2)$，其中用了总磁化率对纵场的标准上界 $\sum_i h\partial_hm_i\le\sum_i m_i$。
