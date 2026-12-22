# 余核非零时保留一阶条件均值

**研究推导，待复核。** 取[一轴正耦合](balance.md)的 $N\ge3$、W、可积纪录、单轴删量 $S$ 和新旧磁场 $Y,X$。这里**不要求二荷余核为零**。代价是要在未删图上使用一次小的实张量倾斜，仍只在极限内取指数。

对每个坐标置 $A_i=e_i e_i^{\mathsf T}-I/N$，$\kappa=N/(N-1)$，$Q$ 仍含 $\alpha$。记
$$
  D_i=D_{A_i}=Q_{X_i}-N^{-1}\sum_k Q_{X_k}+E_i,\qquad
  D'_i=Q_{Y_i}-N^{-1}\sum_k Q_{Y_k}+E'_i .
$$
撇号在删后物理自旋上取。$\sum E_i=\sum E'_i=0$。由[余项的定义](../scalar/orbit.md#扣除磁场的部分)，这些关系可保留全部 $N$ 根轴，因磁平方逐轴定义，所有无迹方向都只需两轴线性组合。有限图真实平方差给 $D_1-D'_1=S/\kappa$，其它磁轴不动，从而
$$
                \boxed{\quad
                  Q_{X_1}+\kappa E_1=Q_{Y_1}+\kappa E'_1+S .
                         \quad}                                      \tag{1}
$$

## 仍可得到旋转不变律

给第一轴施加 $uv$ 的删除核，$v\ge0$ 光滑紧支，$u>0$。假设
$M=\mathbb E e^{u D_1(v)}$ 在 $u$ 的开邻域中有限。原来的[小指数矩](../frequency/residual.md#阶乘增长)给一个正长度区间。还可取
$u\alpha\|\sqrt vG\sqrt v\|<\kappa$，
因为 $A_1=N^{-1}\sum_{j>1}(e_1e_1^{\mathsf T}-e_je_j^{\mathsf T})$，用凸性和[平面尖锐半径](../rotation/radius.md#结论)即可。

置
$$
        d\widehat{\mathbb P}=M^{-1}e^{uD_1(v)}d\mathbb P,
                 \qquad b=u/N .
$$
在这份新律下有三条性质。

* 旧磁轴相互独立，第一轴有律 $\mathcal G_{b-u}$，其余轴有律 $\mathcal G_b$。全部旧余项与旧磁场独立，按 $e^{u E_1(v)}$ 重新加权。这直接由[独立余场](../frequency/residual.md#等式)。
* $(Y,D',S)$ 关于新磁轴及新张量同时旋转不变，$S$ 不动。事实上权可写为 $e^{u D'_1(v)+u S(v)/\kappa}$，前一项恰消去[换轴密度比](../scalar/orbit.md#换轴)。特别任意 $N-1$ 根正交新轴有独立 $\mathcal G_b$ 律。
* 对任意真子集 $B$，新余项差 $(E'_i-E'_j)_{i,j\in B}$ 与 $(Y_i)_{i\in B}$ 独立。用旋转将 $B$ 置于未动的轴即可。此时 $D'_i-D'_j=D_i-D_j$，磁平方差也未动，故这些余项差等于旧余项差。它们的均值为零，因为若 $1\notin B$，旧余项的倾斜保留 $B$ 内置换对称。

## 删量的条件均值

给定任意至多 $N-2$ 轴 $Y_A$，有
$$
                   \widehat{\mathbb E}[E'_i\mid Y_A]=0
                       \qquad(1\le i\le N).
$$
确实若 $i,j$ 至少一根在 $A$，则 $A\cup\{i,j\}$ 是真子集，第三条性质给出余项差的条件均值为零。若都在外部，用互换这两根轴的对称性即可。故各条件均值相同，用无迹性即证。读数的可积性也由真子集上的差及旧张量的小指数矩保证。

取任意 $A$ 如上。由于 $S$ 在新旋转下不变，可以先将 $A$ 放到不含第一轴的位置。此时 $Q_{X_1}+\kappa E_1$ 与 $Y_A$ 独立，$Q_{Y_1}$ 亦与 $Y_A$ 独立，由 (1) 得到
$$
 \boxed{\qquad
        \widehat{\mathbb E}[S(w)\mid Y_A]
            =m_{b-u}(w)-m_b(w)+\kappa\widehat{\mathbb E} E_1(w)
            =\widehat{\mathbb E} S(w).
                  \qquad}                                            \tag{2}
$$
对任意光滑紧支 $w$ 都成立。特别右端是未删图倾斜后只用一份磁平方和一份余张量即可求出的常数。这里只是给定磁场的均值结论，不要求 $S$ 与磁场独立。

## 密度的显式上下界

如[余核消失时的下界](balance.md#任意有限势的下界)，在 $Y_1$ 的条件律上撤去权。记 $D_u=d\nu_u/d\mathcal G_u$，$\nu_u$ 是原删后第一轴的磁律。则
$$
 \begin{aligned}
    D_u(Y_1)
      &=\frac{M Z(u)}{Z(b)}\,\widehat{\mathbb E}
           \left[
            e^{b\sum_{j>1}Q_{Y_j}(v)-u E'_1(v)-u S(v)/\kappa}
                                      \ \middle|\ Y_1\right]\\
      &\ge\frac{M Z(u)}{Z(b)}
            \exp\left((N-1)b\,m_b(v)-\frac u\kappa\widehat{\mathbb E}S(v)\right)
           >0 .                                                     \tag{3}
 \end{aligned}
$$
第一式将 $Y_1$ 的高斯密度从 $\mathcal G_b$ 改到 $\mathcal G_u$。第二式用 Jensen、(2) 和 $E'_1$ 的条件均值。

若 $uR_*<1$，另有有限的一致上界。令
$$
      c=\frac{(N-1)b}{N-2},\qquad
      A_*=u A_2+c\sum_{j=3}^N(A_j-A_1).
$$
则
$$
          \boxed{\qquad
           D_u\le \mathbb E e^{D_{A_*}(v)} .
                        \qquad}                                     \tag{4}
$$
确实在 (3) 第一式去掉 $S$ 项，将剩余指数写成漏去第 $l$ 轴的 $N-1$ 项的平均，$2\le l\le N$。第 $l$ 项是
$$
         c\sum_{j\ne1,l}\big(Q_{Y_j}(v)+E'_j(v)-E'_1(v)\big).
$$
用条件 Hölder，只须计算每一项取指数后给定第一轴的均值。将遗漏的第 $l$ 轴换到原来的删除轴，所读读数都在旧图未动的部分。由旧磁独立及余项差的独立性，条件均值为常数。乘 $M$ 后，按原轴编号把倾斜放在遗漏的第 $2$ 轴，得到
$$
    \mathbb E\exp\left\{u D_2(v)
             + c\sum_{j=3}^N(Q_{X_j}(v)+E_j(v)-E_1(v))\right\}.
$$
上式指数等于 $D_{A_*}(v)+c(N-2)Q_{X_1}(v)$。$A_*$ 在第一轴的系数为 $-u$，由高斯独立性，上式等于 $\mathbb E e^{D_{A_*}(v)}$ 乘 $Z(b)/Z(u)$，与 (3) 的前因子消去。最后 $A_*$ 只有一枚负特征值 $-u$，将其按正特征值分配写成平面平方差的正组合，总系数为 $u$，由凸性及平面指数半径即知该上界有限。

(3) 和 (4) 的剂量门槛只看算子范数，常数本身仍依赖于完整的窗。它们没有使[小剂量的 $N$ 阶误差](density.md)消失，也未给硬杀极限的一致下界。
