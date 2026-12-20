# 整格振幅的同一耦合与平方和

取[远处极限](escape.md)的 XY 模型，$m_*=0$，$\pi$ 为参考态，$\eta\ne\pi$ 为极端 Gibbs 态。固定正交坐标，记 $t_i=X_i^2$。本页假定
$$
 B=\limsup_n R(Q_n)/(m_{\lfloor n/2\rfloor}^+)^2>0 .
$$
记 $q_0$ 为两色正边界冻结磁化与两振幅在原点的乘积。允许先换成任意振幅概率律 $\lambda$，只要
$$
                d\lambda\le C_0 q_0\,d\eta .
$$
特别地可对 $q_0$ 大于一个固定正数的事件条件化，只须该事件有正概率。以下用 $\pi$ 也表示其振幅平方推前。令
$$
 G(x)=\pi(s_0\cdot s_x),\qquad K(x)=\pi(\cos(2\theta_0-2\theta_x)),
 \qquad \mathcal B_R=\sum_{x\in Q_R}G(x)^2 .
$$

## 耦合结论

存在 $\lambda,\pi$ 的**一份整格耦合** $(t,t')$ 和一列确定的非负数 $d_x=\mathbb E|t_x-t'_x|$，同时对所有有限支撑 $w\ge0$ 有
$$
 \boxed{\quad
   \sum_x w_x d_x
    \le C\left(\sum_x w_x G(x)+
                       \sqrt{\sum_{x,y}w_xw_y K(x-y)}\right).
 \quad}                                                              \tag{1}
$$
常数只需 $\beta,B,C_0$。将 $\mathcal B_R$ 的下标取整时默认向上取整。由此
$$
 \begin{aligned}
    \sum_{x\in Q_R}d_x^2&\le C\mathcal B_{2R}\le C'R,\\
    \sum_{x\in Q_R}d_x&\le C R^{3/2}\sqrt{\mathcal B_{2R}}\le C' R^2 ,
    \qquad d_x\longrightarrow0\quad(|x|\to\infty).
 \end{aligned}                                                       \tag{2}
$$
平方落在均值外面。对每个固定的振幅平方 Lipschitz 柱函数 $F$，还有
$$
    \sum_{x\in Q_R}|\lambda(F_x)-\pi(F)|^2\le C_F\mathcal B_{2R+C_F},
          \qquad F_x=F\circ\theta_x .
                                                                         \tag{3}
$$
因此在 $R$ 至 $2R$ 间可选一个完整立方壳，使其上这些平方差之和至多为 $C_F\mathcal B_{4R+C_F}/R$；对有限个测试可同时选择。若 $G(x)=o(1/|x|)$，该上界趋零。这里没有预设这个额外衰减。

## 从单侧控制到全部测试

取 $0<b<B$。由[单轴加权的两个方向](escape.md#两种单轴加权律)的 (3)–(5)，有有限测度 $\nu^+,\nu^-$，质量至多一。对非负递增柱测试 $A$，$\lambda(A)\le(C_0/b)\nu^+(A)$，并且
$$
      \nu^+(A)\le\nu^+(1)\pi(A)+C\sum_x L_x G(x)
$$
其中 $L_x$ 是逐坐标 Lipschitz 常数。保留 $G(x)$ 是因为[单轴输运 (7)](palm.md#振幅及其互补的输运恒等式)在最后一步前给 $\nu^+(2t_x-1)\le G(x)$。对非负递减测试，$\nu^-$ 满足对称的上界。

固定 $w\ge0$，取任意实柱函数 $F$，逐坐标 Lipschitz 常数至多 $w_x$。置 $L(t)=\sum_xw_x t_x$，则 $F_\pm=(L\pm F)/2$ 和 $L-F_\pm$ 都递增。对每个 $F_\pm$ 的中心化取正负部，分别用上段的递增、递减估计，得
$$
 \lambda(|F_\pm-\pi F_\pm|)
     \le C\left(\sqrt{\operatorname{Var}_\pi F_\pm}+\sum_x w_x G(x)\right).
$$
由[振幅格条件](../../ising-ii/prism/quadrant.md#同一盒两种符号)及自由盒极限，$\pi$ 下 $F_\pm$ 与 $L-F_\pm$ 非负关联。因此
$$
       \operatorname{Var}_\pi F_\pm\le \operatorname{Var}_\pi L
                 =\tfrac18\sum_{x,y} w_xw_y K(x-y)
$$
最后一步用共同旋转不变性。相减得 (1) 的右侧也控制 $\lambda(|F-\pi F|)$。注意这个界适用于一个任意的联合测试，不需要它本身是局部项之和。

## 同时满足所有权重

先固定有限点集 $D$。对代价 $\sum_{x\in D}w_x|t_x-t_x'|$，最小耦合代价是上述函数类中 $\lambda F-\pi F$ 的上确界。这里可直接用有限运输的线性规划对偶。先把两份边缘放在同一有限网格上。对偶可行对 $a(t)+b(t')\le c(t,t')$ 中，用 $F(t)=\inf_y(c(t,y)-b(y))$，有 $a\le F$、$b\le-F$ 且 $F$ 的 Lipschitz 界为 $w$。同一公式也延拓到连续立方体。网格化在两个边缘各改变代价至多网格直径乘 $\sum w$，再送网格趋细即可，零权重亦允许。每份有限耦合可以按两个边缘的正规条件律补成全格耦合。

令 $K_D$ 为矩阵 $K(x-y)$，它是协方差矩阵的八倍。全格耦合在 $D$ 上给出的均值差向量全体是紧凸集 $\mathcal C_D$，由紧空间上的弱紧性和代价连续性得到。它必与下列闭凸集相交，
$$
        C\,(G|_D+K_D^{1/2}\{v:\|v\|_2\le1\})
                            -[0,\infty)^D .
$$
否则严格分离给出一个 $w$，使 $\mathcal C_D$ 上的最小内积大于后一集合的最大内积。后者有限迫使 $w\ge0$，而此时该最大内积正是 (1) 的右侧，与固定权重的上界矛盾。故有一份耦合使 (1) 对 $D$ 上的所有权重同时成立。递增穷竭并取弱聚点，得到同一全格耦合。

## 平方和与单个远点

由[两端荷比 (1)](../../os/terminal.md#两个方向的比较)，$0\le K\le G^2$。在 (1) 中取 $w=d\,\mathbf1_{Q_R}$，第一项用 Cauchy–Schwarz，第二项中矩阵行和至多 $\mathcal B_{2R}$，即得 (2) 前两式。$\mathcal B_R\le CR$ 由[最大相关](../../continuity/maximal.md)的单点界。若沿一列逃逸点 $d_x$ 不趋零，取一条两两距离增长的子列，将 $w$ 取为前 $n$ 点的均匀分布，(1) 右端因 $G,K$ 趋零而趋零，矛盾。用 $|\lambda(F_x)-\pi(F)|\le\sum_{i\in\operatorname{supp}F} L_i d_{x+i}$ 得 (3)。

## 去掉权后的路径性质

在相邻边上取电导 $c_{xy}=|t_x-t'_x|+|t_y-t'_y|$。对上述同一耦合，几乎处处该网络上任一有限点集到无穷远的电导为零。事实上取截断 $f$ 在固定 $Q_k$ 上为一，至 $Q_R^c$ 按半径的对数线性降到零。距离为 $2^l$ 至 $2^{l+1}$ 的一带，期望总电导由 (2) 至多为 $C\,4^l$，而单边差至多 $C/(2^l\log(R/k))$。所以整个 Dirichlet 能量的期望至多 $C/\log(R/k)$。取下确界再对可数个 $k$ 合并即得结论。这个过程对电导另加任意有限多个固定平移的差，或者把相邻改为固定有限范围，仍然成立。

由于 $q_0>0$ 几乎处处，可以按 $2^{-l-1}<q_0\le2^{-l}$ 对 $\eta$ 分组，每组取条件概率作 $\lambda$。按组质量混合所得整格耦合，第一份边缘恰为未经加权的 $\eta$ 振幅律，第二份仍为 $\pi$。因此上段的**几乎处处常返性对原来的两份律也成立**。在这个耦合下还有
$$
   \left\{R^{-2}\sum_{Q_R}|t_x-t'_x|:R\ge1\right\}
                     \quad\text{一致依概率紧}.
$$
先留下任意高概率的有限组，再在这些组中用 (2) 和 Markov 即可。这里不要求 $q_0^{-1}$ 可积。没有把各组随 $C_0$ 变化的数值界 (1)–(3) 直接用于无权平均。

这份耦合只约束振幅。它没有逐点耦合两色符号，也没有证明两份振幅律有非零重叠。
