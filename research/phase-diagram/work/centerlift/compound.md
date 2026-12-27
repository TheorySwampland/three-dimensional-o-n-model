# 单列判据与升两维后的一张特征多项式

**研究推导，待复核。** 接[单列平方公式](../manyaxis/column.md)和[一条路擦圈另一条避开](../dilation/avoid.md#一条路擦圈另一条避开它)。把所需的二阶符号化到原图升两维后的一次行列式平均。能逐表处理的测试包括把任意有号列接到一张非负窗，后者不必是单个顶点。一般有号矩阵的判据仍缺。

## 两个轴上的外积

用[单列判据](../manyaxis/column.md#一列可见时的平方公式和消除剩余信号的二次型判据)的 $d$ 分量有限零场铁磁图，$d\ge3$，各点单位长度。非单位固定模长可乘入矩阵和边强。自旋为 $n$ 行 $d$ 列实矩阵 $U$，取两列 $T,Y$，$A$ 为任意实对称 $n$ 阶矩阵。记
$$
     C=\operatorname{tr}(U^{\mathsf T} A U),\qquad
     V=\operatorname{Var}(T^{\mathsf T} A T),\qquad
     W=E(T^{\mathsf T} A Y)^2,\qquad
     K=E TT^{\mathsf T}.
$$
令
$$
        D_A=(T^{\mathsf T} A T)(Y^{\mathsf T} A Y)-
                                     (T^{\mathsf T} A Y)^2 .
$$
则旋转公式给
$$
 \boxed{\quad
        3W-V=(\operatorname{tr} AK)^2-E D_A
             =\frac{d(d+2)W-\operatorname{Var} C}{d^2}.
       \quad}                                                        \tag{1}
$$
第一等式也可把 $D_A$ 看成 $T\wedge Y$ 在 $\bigwedge^2 A$ 上的二次型。所以当 $A$ 至多各有一个严格正和严格负的本征值时，逐样本 $D_A\le0$，有非严格的 $3W\ge V$。这只是一个没有余量的结论。

## 非负窗的有号接线有统一余量

取实表 $p\ge0$，$q$ 任意有号，令
$$
           A=(p q^{\mathsf T}+q p^{\mathsf T})/2 .
$$
在全部有限图上
$$
              \boxed{\qquad V\le2W,\qquad
                         \operatorname{Var} C\le2dW .\qquad}       \tag{2}
$$
允许两个窗重合。事实上写 $z=T+\mathrm iY$，在[单侧荷源对数凹性](../../../ising-to-o-n/work/phase-diagram/charge.md)中固定反荷 $p$，正荷为零，沿 $q$ 取二阶对数导数。先在严格正的正荷表上取导再送零。平衡性给
$$
           \tfrac12 E z(q)^2\overline{z(p)}^{\,2}
                         \le \big(E z(q)\overline{z(p)}\big)^2 .
$$
右端为 $4(E T(q)T(p))^2$。左端为 $4 E T(q)T(p)Y(q)Y(p)$，因为两窗同时转动 $\pi/4$ 并用交换对称性给
$$
 E[(T(q)^2-Y(q)^2)(T(p)^2-Y(p)^2)]
                           =4E[T(q)Y(q)T(p)Y(p)] .
$$
这就得 $\operatorname{Cov}(T^{\mathsf T} A T,Y^{\mathsf T} A Y)\le0$。由 (1)，协方差恰为 $V-2W$，得 (2)。尤其在不变点集上取任意线性窗的 Hessian 若始终为上述形式，就不损失单列判据的常数。该类矩阵线性张成全部对称矩阵，但 (2) 对矩阵为二次，并不能据此相加。

还可取任意一族这样的 $A_j$，令 $A=\sum_j A_j$。若 $W(A)\ge c \sum_j W(A_j)$，并且 $\operatorname{Cov}(C(A_i),C(A_j))\le0$ 于不同下标，则直接有 $\operatorname{Var} C(A)\le 2dW(A)/c$。这里需要 $c>2/(d+2)$ 才有判据的严格余量。只是将该用法中缺的两个交叉比较写明。

## 升两维后的行列式

记 $\alpha=d/2$，$B_{ij}=J_{ij}/2$ 于普通无向边，对角为零。取**同一张图在 $d+2$ 分量时**的[无色圈](../manyaxis/loop.md#无色圈、标签及长度)，记其期望为 $E_+$，点 $i$ 的配对数为 $m_i$。考虑单变量多项式
$$
          P_A(u)=E_+\det\big(\operatorname{diag}(\alpha+m_i)-B+u A\big).
$$
有
$$
       \boxed{\qquad P_A(0)>0,\qquad
            (\log P_A)'(0)=2\operatorname{tr} A K,\qquad
            (\log P_A)''(0)=4(V-3W).\qquad}                        \tag{3}
$$
这里 $V,W,K$ 全在原来的 $d$ 维图上。特别，只需在零点比较对数曲率与原 $W$，不需要完整实根性。$P_A(0)$ 的正性是在平均之后。

为证 (3)，以 $r_i$ 表每点半径平方，记
$$
 M=\operatorname{diag}(t_i)-B,\quad R=M^{-1},\qquad
 U_\gamma(r)=Z_{2\gamma}(\sqrt r)\prod_i r_i^{\gamma-1}/\Gamma(\gamma),
$$
配分采用单位球面概率和边强 $J_{ij}\sqrt{r_i r_j}$。由[主子式的径向变换](../inequality/erase.md#主子式的变换)，在各 $t_i$ 足够大时 $\mathcal L U_\gamma=\det(M)^{-\gamma}$。于是
$$
 \det(M+u A)\det(M)^{-\alpha-1}
     =\mathcal L\!\left[
          \det\big(\operatorname{diag}(\partial_{r_i})-B+u A\big)
                    U_{\alpha+1}(r)\right].                         \tag{4}
$$
每处至多一次微分，$r_i^\alpha$ 在零点消失，无边界项。右端括号在 $r=\mathbf1$ 等于 $U_{\alpha+1}(\mathbf1)P_A(u)$。确实将球面配分按圈展开，每项对 $r_i$ 的次数恰为 $m_i$，再加上先验的 $\alpha$。有限图上各半径在正紧区间时按小幅增边得到一致可微。

左端等于 $\det M^{-\alpha}\det(I+u R A)$。零至二次系数分别为 $\det M^{-\alpha}$ 乘以
$$
         1,\quad \operatorname{tr} R A,\quad
             \big((\operatorname{tr} R A)^2-\operatorname{tr}(R A R A)\big)/2 .
$$
按 $d$ 维高斯两列独立、每列协方差 $R/2$，取逆到 $r=\mathbf1$ 后分别为 $U_\alpha(\mathbf1)$ 乘以
$$
                       1,\qquad 2 \operatorname{tr} A K,\qquad 2 E D_A .
$$
这个取逆也只需先对真实两列同时乘回各点的 $\sqrt{r_i}$，再作球坐标高斯积分，利用 Laplace 变换唯一性。故 $P_A(0)=U_\alpha(\mathbf1)/U_{\alpha+1}(\mathbf1)$，对数求两次导数并用 (1) 即得。

作为检验，若只选一个对角方向，$D_A=0$，对数曲率就是负的对数斜率平方。取任意多个对角方向后，$C$ 恒为常数，仍由 (1) 有 $(\log P_A)''(0)=-4(d+2)W/d$。另一方面，若 $A$ 非对角，则不宜把 $P_A$ 看成任意正定矩阵的特征多项式平均。对单边 $J>2\alpha$，即使 $A=0$，无边副本事件上行列式已为负。

## 只测行列式的两个实二阶方向

最后也可把 $W$ 从 (3) 右端改成同一张升维图的二阶量。在 (4) 左端分母的 $M$ 同时换成 $M-v A$，分子保留 $M+u A$，定义取逆到 $r=\mathbf1$ 的结果为 $H(u,v)$。为明确该定义，右端只要将 $U_{\alpha+1}$ 的配分额外乘入作用 $v\,\operatorname{tr}(U^{\mathsf T}A U)$，这里 $U$ 用 $d+2$ 根轴并乘回模长，仍对 $r$ 微分。允许有号的附加耦合，因为只取零点的导数。记 $h=\log H$。则
$$
       h_{uu}(0,0)=4(V-3W),\qquad
       h_{uv}(0,0)=4(\alpha+1)(V-2W).
$$
第二式来自分子一阶项 $\operatorname{tr}(RA)$ 和分母一阶项 $(\alpha+1)\operatorname{tr}(RA)$ 相乘，再取两根独立高斯列的逆变换。故
$$
                 W=\tfrac14\big(h_{uv}/(\alpha+1)-h_{uu}\big).
$$
更直接的检验是对某个 $0<\delta<1$ 使
$$
          (1-\delta)h_{uu}+\delta\,h_{uv}/(\alpha+1)\le0
$$
在零点对所有实对称 $A$ 成立；它与 $V\le(3-\delta)W$ 等价。此式在上述非负窗接线方向可取任意这样的 $\delta$，一般图一般方向尚未解决。
