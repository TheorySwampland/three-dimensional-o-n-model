# 边上的酉伸缩与单点二次读数的梯度

**研究推导，待复核。** 取任意内部维数的单位球面自旋、任意共同单点先验、任意维偶周期长方图、常数最近邻键强 $\beta>0$。共同单点势和齐次实场均可并入先验，方向不限。

## 结论

任取次数至多二的实多项式 $F$，每条正向边 $e=ij$ 取任意实数 $b_e$。则
$$
       \boxed{\qquad
        \log\mu\exp\left[\sum_{e=ij} b_e(F(s_i)-F(s_j))\right]
                              \le C_{F,\beta}\sum_e b_e^2 .
        \qquad}                                                       \tag{1}
$$
常数与周期、单点先验无关。可同时用有限个多项式及各自的边表，直接用 Hölder 即可。特别地，对零和点表 $w$ 有
$$
       \log\mu\exp\sum_i w_i F(s_i)
                                \le C_{F,\beta}(w,(-\Delta)^{-1}w),
$$
因为可以取所有散度为 $w$ 的边表中平方和最小者。$-\Delta$ 为每边一次的图 Laplace 矩阵。

## 边特征

在 $L^2(\mathbb R^N,du)$ 上取实单位向量
$$
      \psi_x(u)=\pi^{-N/4}\exp[-|u-\sqrt{2\beta}\,x|^2/2],
             \qquad x\in S^{N-1}.
$$
故 $e^\beta\langle\psi_x,\psi_y\rangle=e^{\beta x\cdot y}$。实对称矩阵 $D$ 定义一参数正交群
$$
       (U_b f)(u)=e^{b\operatorname{tr}D/2} f(e^{bD}u),
       \qquad C_b(x,y)=e^\beta\langle\psi_x,U_b\psi_y\rangle.
$$
核逐点严格正且 $C_b(x,y)=C_{-b}(y,x)$。在 $b=0$ 的对数导数是
$$
 \frac{\operatorname{tr}D}2-
    \mathbb E[(u-\sqrt{2\beta}\,y)\cdot Du]
       =-\frac{\beta}2(x^{\mathsf T}Dx-y^{\mathsf T}Dy).
$$
此处期望为均值 $\sqrt{2\beta}(x+y)/2$、协方差 $I/2$ 的高斯。故任意纯二次型的两端差都可实现。线性部分用平移 $f(u)\mapsto f(u+bv)$ 也可实现，因为同样的导数为 $-\sqrt{2\beta}(x-y)\cdot v/2$。分开两次估计即可。

对 $|b|\le1$，两次导数可逐项在高斯积分中求出，核在所用紧集上有正下界。因而选好 $D$ 或 $v$ 后有
$$
     \log C_b(x,y)\ge\beta x\cdot y+b(F(x)-F(y))-C b^2 .
$$
对 $|b|>1$ 直接取原核 $C_0$，仍有此界，常数只须再放大固定量。

## 反射的上界

允许各边任取上述同一类参数 $b$ 或取零，将配分记为 $Z(b)$。有 $Z(b)\le Z(0)$。确实沿任意一对平行半整周期反射面切成两半，跨缝边的公共内积用上节的 Gram 表示。两边各自作积分得到缝上所有边空间张量积的两个向量，配分是它们的内积，其中插入了各边正交算子的张量积，若边向相反则取伴随。Cauchy 右侧的两个平方范数各对应把一半原样反射到另一半，并把全部跨缝边参数置零，方向相反的内部边把参数反号。

为把这个比较用到任意表，可在每条边仅允许零和原表中出现过的各参数及其相反数，同一个有限集用于所有边。在使配分最大的表中选非零边数最小者。若有非零边，则取经过它的跨缝切口。两份反射表都达到相同最大值，而其非零边数的平均严格小于原来的数目，矛盾。这就得到配分的上界，与逐边的对数下界合并即证 (1)。

## 后验均值

在三维偶周期立方体取共同单点势
$$
        h X+s(X^2+W^2),\qquad 0<h\le1,\quad 0\le s\le1 ,
$$
$Y$ 为垂直该平面的另一根轴，系数 $h,s$ 均齐次，$M=\mu X_i$。$F$ 取 $X$ 或 $XY$。各点独立以概率 $p\in(0,1/2]$ 加入 $S$，读出 $S$ 和 $U_i=Y_i+\xi_i$，$\xi_i$ 独立标准实高斯。用帽号表示给定记录后的均值。记 $V$ 为体积。则对 $F=X,XY$ 均成立
$$
      \boxed{\qquad
              \mathbb E|\widehat F_i-\mu F_i|^2
                           \le C p^{1/3}+C/(hV).
      \qquad}                                                        \tag{2}
$$
当 $F=X$ 时还可使用[带尾的后验估计](../anisotropy/posterior.md#带噪记录及带权平方和)。两式在额外要求 $i\notin S$ 后右端至多乘二，因为该事件的概率至少为一半。

事实上全图后验对原律的平均相对熵为互信息，至多 $C p V$，给定抽样集后以独立标准噪声为参考立即得到。由 (1) 的零和点表式及熵变分，
$$
       \mathbb E\sum_{i\sim j}(\widehat F_i-\widehat F_j)^2\le C p V .
$$
在频率 $|k|\ge p^{1/3}$ 的部分，平方和除以体积因而至多 $C p^{1/3}$。其它非零频率用条件 Jensen 和 (1) 的二阶项，每频率贡献至多 $C/|k|^2$；按壳求和给出同样的界。对 $X$ 的常数模式用[实场协方差](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)在空轴 $W$ 处的比较，$\operatorname{Var}\sum_i X_i\le VM/h$。单点势的二次项已写成常数减去平面外各轴的平方乘 $s$，故空轴比较适用。

对 $XY$，给定全部绝对值后 $X,Y$ 的符号仍分别为非负场和零场的独立铁磁 Ising，故
$$
       0\le\mu(X_iY_i X_jY_j)\le\mu(Y_iY_j).
$$
在 $X,Y$ 平面共同转动，用 $Y_i$ 分部可得
$$
       M=h\sum_j\mu(Y_iY_j)+2s\sum_j\mu(Y_iY_j X_j).
$$
最后一项同样非负。因此零频也只付 $C/(hV)$。由平移不变性得到 (2)。
