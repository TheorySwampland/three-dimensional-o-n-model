# 全部槽的开路边权为零时的一列差额

**研究推导，待复核。** 在[固定真空的矩阵路径和](../onset/slot.md#两种开路权)里只取开路边权 $F=0$。一列差额由给定一处高斯半径后的凹响应控制。得到逐项两侧界、一个非负锥上的二次型比较，以及把全部实列的比较化到逆协方差非对角符号的充分条件。这里没有解决一般 $F$。

## 结论

设 $\alpha=N/2$，$N\ge2$ 为整数，$G$ 是实对称正定矩阵，$G^{-1}$ 的非对角元非正。用所引稿的 $P,H$，简记
$$
          H=H(G),\qquad D=H(0)=\operatorname{diag}(H_{ii}),
         \qquad U=(I+HG)D-H .
$$
在本页 $U$ 一般不对称。有逐项比较
$$
        \boxed{\qquad 0\le U_{ij}\le H_{ij}/\alpha ,
                    \qquad U_{ii}=H_{ii}/\alpha .\qquad}            \tag{1}
$$
令 $\Delta=D-H(I+GH)^{-1}$。因此任意非负列 $f,g$ 满足
$$
            \boxed{\quad f^\top(I+HG)\Delta g\ge0 .\quad}          \tag{2}
$$
特别在 $(I+GH)\mathbb R_+^n$ 上有二次型比较。还可在一边用单位列，另一边不必受局部支撑限制。

置 $C=G+GHG$。若在此图上另有
$$
          (C^{-1})_{ij}\le(G^{-1})_{ij}\qquad(i\ne j),              \tag{3}
$$
则 $\Delta\succeq0$。事实上 $S=H(I+GH)^{-1}=G^{-1}-C^{-1}$ 半正定，由 (3) 还逐项非负。因此 $D^{-1/2}S D^{-1/2}$ 的最大特征值 $\lambda$ 有非负特征向量，即存在非负非零 $g$ 使 $Sg=\lambda Dg$。代回 (2)，取 $f=g$，有
$$
          0\le (1-\lambda)g^\top(I+HG)Dg .
$$
右端最后的二次型严格正，故 $\lambda\le1$。这里 (3) 是一份额外假设，其方向与[零场 Ising 的三次残差条件](../cascade/precision.md#有限图命题)所需的逆阵符号相似。

不使用 (3) 时，另一个充分条件是
$\|D^{-1/2}H D^{-1/2}\|_{\rm op}\le2$。由 (1)，$\alpha D^{-1/2}U D^{-1/2}$ 对角为一，去对角后的绝对二次型由 $D^{-1/2}H D^{-1/2}-I$ 控制，其最大特征值至多一。所以 $U$ 的对称部分半正定。若 $H\succ0$，用
$$
        U=H(H^{-1}+G-D^{-1})D
$$
及 $D^{-1/2}U D^{-1/2}$ 的非负实谱即得 $H^{-1}+G-D^{-1}\succeq0$。具体地该矩阵是 $D^{-1/2}H D^{-1/2}$ 乘 $D^{1/2}(H^{-1}+G-D^{-1})D^{1/2}$，故与正定平方根作的合同矩阵相似。$H\succ0$ 在当前 $G\succ0$ 下自动成立，见下段。上述范数条件例如在 $n\le\alpha+1$ 成立，因为 $H_{ij}\le\sqrt{D_iD_j}/\alpha$ 于 $i\ne j$。

## 以真实平方半径表示

取 $n\times N$ 实高斯表 $X$，其各列独立，协方差 $G/2$。记 $r_i=|X_i|^2$，$\mathbb E$ 表用 $\prod_i r_i$ 倾斜后归一的期望。分母恰为 $P(I)$。有
$$
  D_i:=D_{ii}=\mathbb E(1/r_i),\qquad
    H_{ij}=\alpha^{-1}\mathbb E\frac{X_i\cdot X_j}{r_i r_j}
                                      \quad (i\ne j),\qquad
   (HG)_{ij}=\alpha^{-1}\mathbb E\frac{X_i\cdot X_j}{r_i}.
                                                                    \tag{4}
$$
前两式用[槽平方的平移](../onset/slot.md#一套高斯槽同时读两份二点)，把前两实列写成 $Z_i=X_i^1+\mathrm i X_i^2$，用旋转不变性即可。第二式也说明 $H$ 是场 $X_i/r_i$ 的内积矩阵乘 $1/\alpha$ 再加非负对角阵 $(1-1/\alpha)D$，满支撑给严格正定。第三式在未倾斜的高斯下对 $\bar Z_j$ 与 $Z_i\prod_{k\ne i} r_k$ 作分部积分，导数击中 $Z_i$ 给 $D_iG_{ij}$，击中 $k\ne i$ 给 $H_{ik}G_{kj}$。再作一次同样的分部积分得 $C_{ij}=\alpha^{-1}\mathbb E X_i\cdot X_j$，所以 (3) 只读这张带径向权的高斯图。

固定 $j$，条件于 $X_j=\sqrt r\,e_1$，去掉倾斜时其余各列的协方差是
$$
           B/2,\qquad B=G_{-j,-j}-G_{-j,j}G_{j,-j}/G_{jj},
$$
均值只在第一列，为 $\sqrt r\,a$，$a=G_{-j,j}/G_{jj}\ge0$。$B^{-1}$ 是 $G^{-1}$ 相应主子阵，仍满足相同符号。以 $Y$ 表该中心化的高斯表，$W=Y^1+\mathrm iY^2$，设
$$
       P(x,y)=\mathbb E_0\prod_{k\ne j}
              \Big((W_k+x_k)(\bar W_k+y_k)+
                       \sum_{d=3}^N (Y_k^d)^2\Big),
         \qquad p(r)=P(ra,a).
$$
下标零表示不倾斜。按荷平衡，$P(\sqrt r\,a,\sqrt r\,a)=p(r)$。在倾斜以后，$r_j$ 的密度正比于
$$
                       r^\alpha e^{-r/G_{jj}}p(r) .
$$
对 $i\ne j$，继续写
$$
       L_i(r)=\mathbb E[X_i\cdot X_j/r_i\mid r_j=r]
              =r\,\partial_{x_i}\log P(ra,a) .                     \tag{5}
$$
在两列平移都为 $\sqrt r\,a$ 时，先乘 $\sqrt r$ 再取关于 $x_i$ 的对数导数给出左端。将两列作互逆缩放即得 (5)。

## 一列的凹响应

由[平移稳定性](../onset/slot.md#起点的切线)，$P(x,a)$ 是非负系数实稳定多项式，且 $p(0)>0$。所以 $p(r)$ 只有负实根或为常数，并有
$$
           L_i(r)=c r+\sum_l c_l\,\frac r{r+t_l},
                 \qquad c,c_l\ge0,\quad t_l>0 .                     \tag{6}
$$
事实上当 $\Im r>0$ 时，$P(ra+s e_i,a)$ 关于 $s$ 的全部根在闭下半平面，零坐标可取极限。故在 $s=0$ 的对数导数虚部非正。实极点都是简单极点且留数非负，多项式部分至多一次，若有一次项则系数非正，由正轴非负排除。乘以 $r$ 即得 (6)。

因此 $L_i$ 不减而 $L_i(r)/r$ 不增。由 (4) 可见
$$
 \begin{aligned}
  \alpha U_{ij}
       &=D_j\mathbb E L_i(r_j)-\mathbb E[L_i(r_j)/r_j]\ge0,\\
   \mathbb E L_i(r_j)
       &\le\mathbb E r_j\,\mathbb E[L_i(r_j)/r_j].
 \end{aligned}
$$
又因 $(\log p)'$ 不增，对上述 $r_j$ 密度分部积分得
$$
            \alpha(\mathbb E r_j\, D_j-1)
                 =1+\operatorname{Cov}(r_j,(\log p)'(r_j))\le1 .
$$
这给 $U_{ij}\le(\mathbb E r_j\,D_j-1)H_{ij}\le H_{ij}/\alpha$。对角用 $(HG)_{ii}=1/\alpha$ 即得 (1)。若 $j$ 的高斯行实际重复 $m$ 次，$r$ 密度中的幂改成 $\alpha+m-1$，故另一位置的 $i$ 满足 $U_{ij}\le H_{ij}/(\alpha+m-1)$。同一行的两个不同副本给 $L_i(r)=1$，故 $U_{ij}=0$。此处重复时可直接在条件表中去掉全部重复的 $j$ 行，其余行的重复用小正对角正规化再取极限。

(1) 控制的是经过左乘的差。一般情况下，非负矩阵 $I+HG$ 的逆未必逐项非负，因而没有由 (2) 直接去掉这份乘子。
