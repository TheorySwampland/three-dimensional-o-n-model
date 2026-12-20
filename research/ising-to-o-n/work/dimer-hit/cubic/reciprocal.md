# 倒数核与首根的混合导数

## 倒数核的一个过强版本

取[平面两荷多项式](../orthogonal.md#同向导数确有切向符号) $P(z,w)$，路径乘子为 $-z_i w_j$，每个圈乘 $\alpha$。令 $F(x)=P(\sqrt x\mathbf1,\sqrt x\mathbf1)$。在正根以前，
$$
 -\partial_z\partial_w^\mathsf T\log P
       =\frac{R-x T}{F}+\frac{xMM^\mathsf T}{F^2},\qquad
 T_{ij}=\sum_{\gamma:i\to j}L_\gamma w_\gamma F_{S\setminus\gamma}.
                                                                    \tag{1}
$$
诸矩阵用[路径定义](first-delete.md#插入标记的公式)，这里 $C=\alpha R-xT$。

一种想法是证明 $1/P(z,\overline w)$ 在首根以前给出正定核。这会使 (1) 半正定，因为正定核的值及一阶导数组成的分块矩阵半正定，取其常数块的 Schur 补即可。首根为单根时，乘 $F$ 后在极限的 $M^\perp$ 上就得到 $R-xT$ 半正定。注意 $\alpha>1$ 时仍与 $C$ 有别。以下说明连倒数核的原点局部正定性都可能失败。

## 两点计算

置
$$
 A=\begin{pmatrix}1&r\\r&1\end{pmatrix},\qquad
   0<r<1,\qquad p=\alpha^2+\alpha r^2 .
$$
这是逆 $M$ 矩阵，且 $A^{-1}\mathbf1>0$。两组变量同时乘 $\sqrt{p/\alpha}$，多项式除以 $p$ 后等于
$$
 1-z^\mathsf T B w+d\,z_1z_2w_1w_2,\qquad
 B=\begin{pmatrix}1&c\\c&1\end{pmatrix},
 \quad c=r/\alpha,\quad d=1+\alpha c^2 .
$$
假设 $\alpha\ge1$。其倒数的二次对二次齐次块为
$(z^\mathsf T B w)^2-d z_1z_2w_1w_2$。若倒数在原点附近为正定核，把 $w$ 取共轭后此块的系数矩阵必须半正定。可取二阶偏导的差商极限得到这一必要条件。

用基 $z_1^2,z_1z_2,z_2^2$ 写出矩阵
$$
 \begin{pmatrix}
      1&2c&c^2\\
     2c&2(1+c^2)-d&2c\\
     c^2&2c&1
 \end{pmatrix}.
$$
消去第一、三行列给必要条件
$$
                 d\le\frac{2(1-c^2)^2}{1+c^2}.
$$
取 $\alpha=5/2,\ r=19/20$，则 $c=19/50$，左侧 $1.361$，右侧小于 $1.28$。故倒数核正定的要求过强。该计算没有排除 (1) 本身的半正定性，也没有排除对充分大的指数 $\theta$ 使用 $P^{-\theta}$。

## 迹形式

对 $0\le x<r_S$ 还可考虑
$$
       \mathcal T(x)=\frac{C(x)}{F(x)}+
                         \frac{x M(x) M(x)^\mathsf T}{F(x)^2}.        \tag{2}
$$
于是 $V^\mathsf T\mathcal T(x)V$ 是[虚场迹的记号](../leaf.md#虚场下的等价读法) $T_{\mathbf1}(V;x)$。首根为单根时，若 (2) 在首根以前的邻域半正定，则 $C(r_S)$ 在 $M(r_S)^\perp$ 半正定。因固定该超平面上的向量 $v$，$v^\mathsf T M(x)=O(r_S-x)$，所以乘 $F(x)$ 后第二项消失。[最大值原理](../orthogonal.md#用最大值原理消去重复标记)随即适用。

在零点，(2) 的导数正好给出[径向一阶余子式](minor.md#一个只涉及标记行的不等式)里的矩阵，
$$
                            \mathcal T'(0)=Q_A(\mathbf1)/\alpha .
$$
为核对记号，置 $p=F(0),\ P_0=\partial_A\log p$，以有向元素独立求导。路径展开给 $C=\partial_A F$ 及 $C(0)=\alpha R(0)=p P_0$。又 $F'(0)=-\mathbf1^\mathsf T R(0)\mathbf1$，故
$$
    \left.\frac{d}{dx}\frac{C(x)}{F(x)}\right|_{x=0}
           =-\frac1\alpha D_{\mathbf1\mathbf1^\mathsf T}P_0 .
$$
配上 $M(0)=pP_0\mathbf1/\alpha$ 即得。一般阶数下，(2) 在首根附近的半正定性和零点导数的半正定性都尚未证明。
