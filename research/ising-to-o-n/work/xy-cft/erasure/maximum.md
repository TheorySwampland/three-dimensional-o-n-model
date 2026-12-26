# 各向异性余图上的异色二点势

**有限图推导，待复核。** 对[开窗后余图](positive.md#余图)，取 $Y=\cos\theta$，$X=\sin\theta$，作用为

$$
     \sum_{ij}(J_{ij}Y_iY_j+B_{ij}X_iX_j)+\sum_i t_iY_i^2,
         \qquad 0\le B_{ij}\le J_{ij},\quad t_i\ge0 .
$$

允许纯 $Y$ 符号点。下文的异色估计只用两层正半定式，不必将同号余弦边当作普通保荷边。记

$$
              G_{ij}=E[Y_iY_j],\qquad K_{ij}=E[X_iX_j].
$$

有 $0\le K\le G$ 逐项成立，因固定振幅的两色符号是独立零场铁磁 Ising，而 $G_{ij}-K_{ij}=E\cos(\theta_i+\theta_j)\ge0$。允许读数同时乘任意非负确定因子，作用的系数已包含相应振幅。

## 一个带标位置的正半定式

任取非负 $a,b,f$。有

$$
   \boxed{\qquad
      \left(\sum_i f_i(Ga)_i(Kb)_i\right)^2
       \le 4 (a^{\mathsf T}G b)
                    \sum_{i,j} f_i f_j (Ga)_i G_{ij}(Gb)_j .
      \qquad}                                                       \tag{1}
$$

先取无额外读数因子和有限 $t$。令两份独立角为 $\theta=\alpha+\delta,\ \theta'=\alpha-\delta$。用

$$
     \langle F,H\rangle=E[F(\alpha)H(\delta)] .
$$

这个双线性形式为正半定。事实上作用只含非负系数的整数余弦，故双份作用是对应的 $\cos(l\cdot\alpha)\cos(l\cdot\delta)$ 的非负线性组合，展开指数即为平方和。两份新变量在底测度下仍取独立 Haar。沿用[双层份额的乘积](../conductance/partner.md#一枚场端)中正弦插入的办法，这里直接取两个函数的正交直和。

先固定两点 $x,y$。在任一层写 $c_j=\cos\alpha_j,\ s_j=\sin\alpha_j$，并定义

$$
       U=(c_x c_y,s_x s_y),\qquad
       V_i=(c_x s_y,s_x c_y)\sin(2\alpha_i).
$$

直接计算有

$$
 \begin{aligned}
 \langle U,U\rangle&=G_{xy},\\
 \langle V_i,U\rangle&=G_{xi}K_{yi},\\
 \langle V_i,V_j\rangle
    &=K_{ij} E[Y_xY_yY_iY_j]-G_{ij}E[Y_xY_yX_iX_j].
 \end{aligned}                                                      \tag{2}
$$

第一式展开 $Y_xY_y$，去掉对某一层反射为奇的项。第二式由

$$
      G_{xi}K_{yi}
      = E[Y_x X'_y Y_i X'_i]
      = E[Y_x X'_y\sin(2\alpha_i)]
$$

得到，末步用 $Y_i X'_i=(\sin(2\alpha_i)-\sin(2\delta_i))/2$ 和换层。第三式中，正弦以外的两项和为 $(Y'_xY'_y-Y_xY_y)/2$，另有 $\sin(2\alpha_i)=X_iY'_i+Y_iX'_i$，$\sin(2\delta_j)=X_jY'_j-Y_jX'_j$。用两份独立性及各自的反射对称即可。所有点允许重合。

因为 $Y_iY_j+X_iX_j=\cos(\theta_i-\theta_j)$，而 $Y_xY_y$ 是两项整数余弦的平均，Ginibre 给

$$
    -\operatorname{Cov}(Y_xY_y,X_iX_j)
                         \le\operatorname{Cov}(Y_xY_y,Y_iY_j).
$$

对右侧有同色 Wick 上盖 $G_{xi}G_{yj}+G_{xj}G_{yi}$。确实可按[实色抽路](positive.md#任意强场的分拆)从标签 $x$ 读到其配偶，余图按同一组 $p_i\le1$ 削弱两色与读数，各整数余弦系数只降。余下两腿的同色矩由 Ginibre 至多为原值，第一条路求和恰给相应二点。因此

$$
           \langle V_i,V_j\rangle
                    \le 2G_{ij}(G_{xi}G_{yj}+G_{xj}G_{yi}).
$$

以 $a_x b_y$ 为直和权，对 $U,\sum_i f_i V_i$ 用 Cauchy 不等式得到 (1)。有确定读数振幅 $p$ 时，只需在无额外因子的 (1) 中代入 $p_xa_x,p_yb_y,p_i^2f_i$。最后可令指定的 $t_i$ 趋于无穷。

## 极大值

令 $P=Gb,\ Q=Kb$，$w\ge0$。若在 $w$ 的支撑上

$$
                   Gw\le D P,\qquad Q\ge\kappa P>0 ,
$$

则全图上有

$$
                       \boxed{\quad Gw\le 4D\kappa^{-2}P .\quad}   \tag{3}
$$

在 (1) 取 $f_i=w_i/P_i$，支撑外填零，$a$ 取单点。左侧至少为 $\kappa^2(Gw)_x^2$，右侧至多为 $4D P_x (Gw)_x$，即证。此处只在支撑上用两个方向的比较。若 $b$ 本身支在纯符号点，$Q=0$，不能直接取它为参考源。
