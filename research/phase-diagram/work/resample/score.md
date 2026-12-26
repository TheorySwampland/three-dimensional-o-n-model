# 第一阶真实热响应与两个扇区的谱差

研究推导，待复核。取[有限连通截面](transfer.md)的零场转移，允许沿一条光滑路径改变所有正键强。$T=T_\beta$ 始终等向，$P$ 表示用正首函数 $\psi_0$ 共轭的平稳转移，$\pi=\psi_0^2 d\sigma$。写
$$
  \ell=\lambda_1/\lambda_0,\quad r=\lambda_2/\lambda_0,\quad
  s=\|P|_{\mathcal S\ominus\mathbf1}\|,\quad
  \Delta=\frac1N+\frac{N-1}N r-\ell^2 ,
$$
其中 $\mathcal S$ 是整体 $O(N)$ 不变的标量空间。取第一阶首副本的协变向量 $F$，归一化为
$P F=\ell F,\ \pi |F|^2=1$。置 $G=|F|^2$，
$D=F F^{\mathsf T}-G I/N$。将相邻两层记作 $x,y$，以下期望用真空平稳链。

## 任意真实方向

置
$$
 U=\partial_\beta\log T_\beta(x,y),\quad
 W=U-\mathbb E U,\quad h(x)=\mathbb E(W\mid x),\qquad
 C=\mathbb E W^2+2\langle h,(I-P)^{-1}h\rangle_\pi .
$$
$\log T_\beta(x,y)$ 是实核的逐点对数，逆取在常数正交补。若各键强沿参数仿射变化，则 $C=\partial_\beta^2\log\lambda_0$，见[能量二阶式 (4)](../doubling/budget.md#单步热涨落与层内涨落)。任意固定有限 $N\ge2$ 有
$$
 \boxed{\quad
    \frac{(\ell')^2}{C}
        +\left(\ell^2-r+\frac{r-s}{N}\right)\operatorname{Var}_\pi G
        +\frac1N\langle G-1,(s-P)(G-1)\rangle_\pi
        +\langle D,(r-P)D\rangle_\pi
                     \le\Delta .
       \quad}                                                        \tag{1}
$$
矩阵内积取逐元实内积之和。$C=0$ 时首项取零，此时 $\ell'=0$。末两项均非负，第二项在 $N=2,3,4$ 也非负，并有
$$
          \ell^2-r+(r-s)/N>\ell^2-r>0
$$
由[偶空间的严格比较](walsh.md#结论)及[标量谱差下界](width.md)得到。因此三、四分量在全部正温度、任意有限连通截面都有 $|\ell'|^2\le C\Delta$，并可扣掉 (1) 的其余三项。[有序点上的变温比较](../doubling/budget.md#结论)只需大偶宽，本式还可在接近未定相界且宽度有限时使用。对 $N\ge5$ 的标量比较仍不能一般假定。

## 热响应的鞅增量

令
$$
      b=(I-P)^{-1}h,\qquad Z=W+b(y)-b(x),
      \qquad X=F(x)\cdot F(y),\qquad Y=X-\ell G(x).
$$
则 $\mathbb E[Z\mid x]=\mathbb E[Y\mid x]=0$。$Z$ 恰是对平稳转移概率密度的一步对数导数，因 $b=\partial_\beta\log\psi_0$，见[层转移的变温式](../../../ising-to-o-n/work/phase-diagram/mode.md#一压缩后真正要控制的两项)。由链可逆性和 $W$ 的对称性，
$$
       \mathbb E Z^2=C,\qquad
       \ell'=\mathbb E XW=\mathbb E YZ .                              \tag{2}
$$
中式可直接对第一阶首值在一根轴的反号奇空间内微分，再对 $N$ 根轴平均。简单性见[分块首值 (3)](walsh.md#指定哪些坐标为奇)。因此未用到可变的 $F$ 的导数。

再有
$$
 \begin{aligned}
   \mathbb E Y^2
       &=\mathbb E X^2-\ell^2\pi G^2\\
       &=\frac1N\langle G,PG\rangle_\pi
                         +\langle D,PD\rangle_\pi-\ell^2\pi G^2 .
 \end{aligned}                                                       \tag{3}
$$
$D$ 是无迹对称二阶张量，所以各元只在二阶球谐空间中，且
$\langle D,D\rangle_\pi=(N-1)\pi G^2/N$。将常数和 $G-1$ 分开，(3) 正好等于 (1) 右侧减去除首项外的三项。用 (2) 和 Cauchy 即证。

## 直接转动的正项

在通常三维最近邻正方周期截面，各处物理边强全部等于 $\beta$。取
$$
   K=\mathbb E[G(x)G(y)-X^2],\qquad
   w=(N-1)\ell/\beta,\qquad
   S=(N-2+\beta |B|)K+(N-1)\mathbb E X^2 .
$$
有同时保留 (3) 全部差额的
$$
 \boxed{\qquad
   \left|\ell'-K w/S\right|^2
       \le (C-w^2/S)\big(\mathbb E Y^2-K^2/S\big).
        \qquad}                                                      \tag{4}
$$
确实[层间相对转动](../doubling/budget.md#用层间相对转动扣掉一部分)的读数 $R$ 给定任一层均值为零，且
$\mathbb E RX=K,\ \mathbb E RW=w,\ \mathbb E R^2\le S$。因此
$\mathbb E RY=K,\ \mathbb E RZ=w$。把 $R$ 的范数补足至 $\sqrt S$，对 $Y,Z$ 同时扣掉该方向即得 (4)。例如在 $\ell'\le0$ 的点，(4) 还要求
$$
                  \mathbb E Y^2\ \ge\ \frac{K^2}{S-w^2/C}
$$
只要分母为正。这里的两侧不等式仍允许负响应。

## 只涉及标量的精确余项

当 $s<\ell^2$ 时，一步条件方差
$$
     V(x)=\mathbb E[\,|F(y)-\ell F(x)|^2\mid x\,]
                         =P G(x)-\ell^2 G(x)
$$
非负且 $\pi V=1-\ell^2$。于是
$$
        G-1=-\sum_{m\ge0}\ell^{-2m-2} P^m(V-\pi V)
$$
在标量的二阶范数中收敛，且
$$
 \boxed{\quad
  \ell'=-\operatorname{Cov}\!\left(\tfrac12|F(x)-F(y)|^2,U\right)
       -\sum_{m\ge0}\ell^{-2m-2}
                       \operatorname{Cov}(V(x_0),U(x_m,x_{m+1})).
        \quad}                                                       \tag{5}
$$
这是将 $X=(G(x)+G(y)-|F(x)-F(y)|^2)/2$ 代回 (2)，再用链的平稳和可逆性。两处方差代价都已转动不变。三、四分量此展开对所有宽度成立，不需在靠近相界时选择角向近似。级数绝对收敛的常数仍读标量谱差。为从 (5) 排除重入，还需要方差代价与真实能量的相关符号或按第一阶能量归一的统一积分估计。
