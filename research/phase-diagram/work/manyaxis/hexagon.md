# 六边形上单列判据的二维障碍

**研究推导，待复核。** [单列平方公式](column.md#只读一根轴)的条件曲率 $3W-V$ 即使在普通圆周图上也能为负。给出不依赖浮点计算的六点例子。本单元要用的判据从 $d=4$ 起，本反例不涉及这些维数。它也不反驳[圆周能量的逐项比较](../../../ising-to-o-n/work/embedding/energy.md#精确比较)。

取六点普通圈，点标为 $j=0,\ldots,5$，边强同为 $J$。设 $a_j=e^{\mathrm i\pi j/3}$，
$$
       A=aa^{\mathsf T}+\bar a\bar a^{\mathsf T},
           \qquad D=\operatorname{diag}(A_{jj}),
           \qquad A_J=A-2D/J .
$$
$A$ 为实对称矩阵，$A\mathbf1=0$。$T,Y$ 是圆周的两根坐标列，$V,W$ 取测试 $A_J$。有
$$
                 \lim_{J\to\infty}J^3(3W-V)=-7 .
$$

## 低温极限

循环平移给 $E[T^{\mathsf T}A_J T]=E[Y^{\mathsf T}A_J Y]=0$，因为 $A$ 的两项在平移下分别带非平凡相位，取对角后仍然如此。共同旋转给
$$
        3W-V=E[(T^{\mathsf T}A_J Y)^2-
                            (T^{\mathsf T}A_J T)(Y^{\mathsf T}A_J Y)] .
$$
被积式是一个二阶矩阵的负行列式，对共同转动不变。故可在全体角度接近时减去其平均角，写成 $\theta_j=y_j/\sqrt J$，$\sum y_j=0$。这样 $y$ 在所有多项式矩下趋于零和空间内的高斯，密度正比于 $\exp(-\sum_j(y_{j+1}-y_j)^2/2)$。确实先固定第一角为零，其余角在一个固定的小邻域外有指数小权，邻域内移去平均并缩放后由高斯密度的固定倍支配。原被积式一致有界，乘 $J^3$ 后仍可舍去邻域外。

用 $w_j=y_j^2$，$b_j=A_{jj}$。展开 $T_j=\cos\theta_j$、$Y_j=\sin\theta_j$，使用 $A\mathbf1=0$ 和 $\sum b_j=0$，所求极限的四倍为高斯平均
$$
     E\left[(w^{\mathsf T}A y+4b\cdot y)^2
       -(w^{\mathsf T}Aw+8b\cdot w)(y^{\mathsf T}Ay)\right].
$$
各展开余项按高斯矩受控。

## 三个 Fourier 模式

记
$$
     X=a\cdot y,\quad B=a^2\cdot y,\quad H=a^3\cdot y,\qquad
     P=a\cdot w,\quad Q=a^2\cdot w .
$$
列幂均逐点取。$X,B,H$ 独立，前两个是旋转对称复高斯，最后一个实高斯，二阶绝对矩分别为 $6,2,3/2$。乘 Fourier 级数得
$$
      P=(\bar X B+\bar B H)/3,\qquad
      Q=(X^2+2\bar X H+\bar B^2)/6 .
$$
置 $L=PX+\bar P\bar X$，$M=P^2+\bar P^2$，$R=X^2+\bar X^2$。独立性及非零空间频率的均值为零给
$$
 \begin{gathered}
     E L^2=2E|PX|^2=36,\qquad E M R=0,\\
     E[(B+\bar B)L]=8,\qquad E[(B+\bar B)^2]=4,\qquad
                 E[(Q+\bar Q)R]=24 .
 \end{gathered}
$$
代入上式得 $36+64+64-192=-28$，证毕。这里否定的是任意有号测试下条件图的逐表二阶非负性，未由此断言积分后的标量算子没有谱隙。
