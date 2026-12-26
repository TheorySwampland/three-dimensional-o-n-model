# 沿铁磁增边对全部逐键条件响应作平方求和

**格点推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假设标准柱曲率一致有界。取[局部增边](edgepath.md)的观测和环带几何，固定 $\gamma>1/2$ 为[小接线严格幂](../smoothing/pin.md)。有限图的边强沿一条绝对连续路径 $J(\lambda)$ 同时逐键非减，总保持在 $[0,\beta_\chi]$。用 $B$ 表所有变动键的端点并。可以取以下任一方向，留一格取整余量
$$
        P\subset Q_R,\ B\subset Q_{4R}^c,\qquad
        \text{或}\qquad P\subset Q_{4R}^c,\ B\subset Q_R .
$$
令 $e=xy$，$V_e=s_x\cdot s_y$，$p_\lambda$ 为 $P$ 上的真角边缘。取期望均按当时的真实场。则
$$
 \boxed{\qquad
    \int\sum_e \dot J_e(\lambda)
        \operatorname{Var}_\lambda
               \big(E_\lambda[V_e\mid s_P]\big)\,d\lambda
                    \le C R^{-2\gamma}\log(2R).
       \qquad}                                                      \tag{1}
$$
不要求变动键只在二维面中。全体键可以同时变动，也可以每一步只动一条键。与[细分的平方 Hellinger 上界](edgepath.md)不同，这里是对**偏导数**的平方先求和，沿任意路径取积分。两种情形都允许把 $P$ 换成任意共同私有读数。只估计沿路径确实发生变化的键，没有对指定端点温度给出 (1) 的被积式上界。

## 从对齐端扣去每一份真角

取中间 $A=Q_{2R}$ 或 $Q_{2R}^c$。以 $E_\lambda^+$ 表将 $A$ 全部钉至第一轴正向。对每一枚变动键记
$$
             D_e(s_A)=E_\lambda^+ V_e-E_\lambda[V_e\mid s_A].
$$
由[全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，$0\le D_e\le2$。令 $L$ 读 $A$ 内所有第一色实际值与第二色 FK 开闭。则有
$$
   0\le E_\lambda[D_e\mid L]\le
            2(E_\lambda^+ X_x)(E_\lambda^+ X_y)\le \eta,
                \qquad \eta=C_0 R^{-2\gamma}.                     \tag{2}
$$
事实上[单轴磁词亏损 (4)](../risk/axis.md#磁词亏损)给第一步，允许再给出另一色开闭是因[横色符号的允许改权](../risk/uncolored.md#横色符号的允许改权)保留横向下界，任意角上界仍可先给全角再平均。末步各点至 $A$ 距离至少 $c R$，用该点到对齐端的接线点积及小接线幂即可。所有图都是零场自由子图。

沿用[单轴表的活跃标签](edgepath.md#在给定单轴表后求和)，将活跃第二色簇的号表也给出，记正号集为 $H$。给定 $L,H$ 后，接触 $P$ 而不触壁的其余第二色内簇号独立公平，故与 $V_e$ 条件独立。置
$$
        b_{e,H}(L)=E_\lambda[D_e\mid L,H].
$$
由全方差和上述独立性，
$$
      \operatorname{Var}_\lambda(E_\lambda[V_e\mid s_P])
                              \le E_\lambda\,b_{e,H}(L)^2 .          \tag{3}
$$
这里 $s_P$ 一般不是 $L,H$ 的函数。实际先把那些公平号加入，再作条件平均。

## 沿真实律积分

令 $a_\lambda$ 为 $A$ 的全对齐角型密度与起点该密度的比，$1\le a_\lambda\le C$，由固定比例的[自由角接线](../stress/hole.md#自由角的接线)。用起点 $L$ 的律 $\mu$ 作参考，写
$$
        z_H(\lambda,L)=\frac{d\Pr_\lambda(L,H)}
                                 {a_\lambda\,d\mu(L)},\qquad
                         z=\sum_H z_H .
$$
因 $L,H$ 的生成只用未变的内部边，微分配分函数即得
$$
          -\partial_\lambda z_H
                     =z_H\sum_e\dot J_e b_{e,H},\qquad z\le1 .
$$
有限图上所涉测度可取共同严格正的密度版本，忽略共同零质量的记录。由 (2) 及 $b_{e,H}\ge0$，
$$
        z_H b_{e,H}\le\sum_{H'}z_{H'}b_{e,H'}\le\eta z\le\eta .
$$
所以对每个固定 $L,H$，
$$
 \begin{aligned}
    \int z_H\sum_e\dot J_e b_{e,H}^2\,d\lambda
       &\le\int(-\partial_\lambda z_H)
                                 \min\{2,\eta/z_H\}\,d\lambda\\
       &\le\int_0^1 \min\{2,\eta/u\}\,du
                         \le C R^{-2\gamma}\log(2R).
 \end{aligned}                                                      \tag{4}
$$
再对 $H$ 求和及 $\mu$ 积分只付 $E_{\rm 初}2^M\le C$，$M$ 为活跃簇数，按[截断穿越尾](../risk/truncated.md#三维的窄层)。放回 $a_\lambda$ 并用 (3) 给 (1)。这个积分避免了在每个场值上单独估计罕见号表的倒概率。

## 局部温度及任意线性组合

例如在 $Q_R$ 的全部内键上同给 $t\in[0,\beta_\chi]$，其余键固定，外面读 $Q_{4R}^c$。任给区间 $I\subset[0,\beta_\chi]$，$|I|>0$。由 (1) 的迹上界，
$$
   \frac1{|I|}\int_I
         \sup_{\sum_e c_e^2\le1}
        \operatorname{Var}_t\big(E_t[\sum_e c_e V_e\mid s_P]\big)\,dt
                       \le C\,\frac{R^{-2\gamma}\log(2R)}{|I|}.
$$
上确界只计这些内键，允许随 $t$ 选系数。因此即使 $|I|\ge R^{-1}$，平均预测算子范数平方仍有一个严格负幂。这也适用于内外对调、全部外键同给 $t$，先在有限图上计算，再在自由极限中取各个有限的观测及有限的键表。有限表的方差可写成对有界连续外测函数的变分上确界，故沿自由穷尽用下半连续性和 Fatou 即可，最后对键和观测作递增穷尽。
