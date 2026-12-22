# 径向响应的平方和由磁四阶亏损支付

**研究推导，待复核。** 固定有限连通球面铁磁图，度数和边强有界，$N\ge4$。用[整点方程](vector.md)的 $k=N-2$ 维横色 $Y$、正窗 $f$、$M=X_f$ 及 $\delta$。定义全图局部场和径向导数
$$
 \begin{aligned}
       h_i&=\sum_{j}K_{ij}\sigma_j,\qquad \sigma=\sqrt2\,s,\\
       D_i&=\operatorname{Cov}(M^2,\sigma_i\cdot h_i)
                                   +2 f_i\,\mathbb E[X_iM].
 \end{aligned}
$$
把第 $i$ 点的自旋乘以 $\sqrt u$，作用和外腿都改，$D_i$ 正是 $\mathbb E M^2$ 在 $u=1$ 的导数的两倍。若所有 $K$ 正比于 $\beta$，则
$\sum_i D_i=2(V_0+\beta\,\partial_\beta V_0)$。不要求单项导数有符号。

## 结论

将位置分成有界个独立集，逐个独立集作一次试验。在每次试验中，把该集的所有点排在最后，其内部次序任意预定。每点 $i$ 只从它所在集的这次试验取
$$
       R_i=\mathbb E[r_i\mid Y_{\text{早于 }i}],\qquad
       J_i=\mathbb E[I_i\mid Y_{\text{早于 }i}],\qquad
                         \mathcal W_i=\mathbb E[R_i^2/J_i].
$$
$R_i$ 及 $J_i$ 是看过前面全部横色后、尚未看到该点时的两腿和一访。它们都只用有限图的通常条件矩。

当 $N\ge8$ 时，
$$
                \boxed{\qquad
                       \sum_i\frac{D_i^2}{\mathcal W_i}
                                     \ \le\ C\delta .
                     \qquad}                                      \tag{1}
$$
在任意 $N\ge4$ 及整数 $d\ge1$ 下有
$$
 \boxed{\begin{aligned}
      \sum_i\frac{(|D_i|-\epsilon_d V_0)_+^2}{\mathcal W_i}
              &\le C\,\delta\,\Lambda_N(d),\\
      \Lambda_N(d)&=
      \begin{cases}
          (1+d)^{7-N},&4\le N\le6,\\
          1+\log(1+d),&N=7,\\
          1,&N\ge8,
      \end{cases}\qquad
      \epsilon_d=C^{d+1}/d! .
 \end{aligned}}                                                     \tag{2}
$$
常数只依赖 $N$、度数及边强上界。取 $d$ 为 $\log R/\log\log R$ 的足够大常数倍，任何固定负幂的精度都够用。若只测部分位置，也只需为这些位置指定最后读取的独立集。这里仍有 $\mathcal W_i$，没有把它换为原图二点与一访的比。

## 选择与当前局部场垂直的实方向

在 $i$ 开始前，所有邻点已读。记 $P_i$ 为 $Y$ 空间内垂直于 $h_i^Y=\sum_j K_{ij} Y_j$ 的投影，秩 $\ell=N-3$。$h_i^Y=0$ 时取任意固定同秩投影。令
$$
               T_i=\tfrac12|P_iY_i|^2,\qquad
                         \nu=\operatorname{Beta}(\ell/2,3/2).
$$
给定其它各点，单点无场先验中的 $T_i$ 就服从 $\nu$。对任意实多项式 $\psi$，有
$$
         \sum_i\frac{|\operatorname{Cov}(M^2,\psi(T_i))|^2}
                           {\mathcal W_i}
                       \le C\delta\,\|\psi\|_{L^2(\nu)}^2 .
                                                                    \tag{3}
$$
每点的多项式还可不同，只要把其范数平方放入各自的分母。

先说明前缀的散度积分不产生误差。用[整点方程 (2)](vector.md#光滑三角场)，先取该页光滑三角逼近。对未读的其它点 $j$，测试与 $Y_j$ 无关。对于已读点 $j$，先积掉 $Y_i$，此时 $c_j$ 与 $Y_i$ 无关。给定其余横色，
$p(Y)r_j(Y)$ 作为 $Y_i=y$ 的函数为
$$
               e^{h_i^Y\cdot y} B_j(|y|^2,Y_{\ne i})
$$
乘与 $y$ 无关的因子，$B_j$ 光滑。故在对 $Y_j$ 的分部积分中，投影 $P_i$ 的微分部分平均后为零。具体地，在垂直于 $h_i^Y$ 的方向同时反号，$T_i$ 不变，$y^\top(\partial P_i)y$ 变号，因为投影导数在像和核的两个对角块上均为零。零场退化处也没有额外分布项。事实上先把 $e^{h_i^Y\cdot y}$ 展开，在固定的投影上作积分，每阶只剩 $|h_i^Y|^{2j}$ 的光滑倍数，级数在紧集可微。故先积分后再对过去微分的等式整体成立。在所有过去项上作球内分部积分，边界的 $r_j$ 为零。

只剩当前点自身的导数。由此在光滑逼近极限有
$$
        \operatorname{Cov}(M^2,\psi(T_i))
                   =\mathbb E[r_i c_i\cdot\nabla_i\psi(T_i)] .
                                                                    \tag{4}
$$
对固定过去，第 $i$ 点的 $r_i$ 加权密度 $\rho_i(y)$ 满足
$$
             \rho_i(y)\le C R_i q(y),\qquad
                  |\nabla\rho_i(y)|\le C R_i,\qquad
                         q(y)=1-|y|^2/2 .
$$
第一项见[整点两个幂次](rank.md#证明)。核实第二项时可先给出其它横色。除去 $e^{h_i^Y\cdot y}$ 后是 $q(y)$ 的非负幂级数，常数项为零。一阶导数在 $0\le q\le1$ 受把 $q$ 取二的级数值控制。该值仍是原来单点积分的固定倍数上界，由[一根外腿的符号展开](before.md#单点权的两个幂次)允许在该点将 $|X_i|,|Z_i|$ 的范围扩大到二。之后收回附加条件即可。$I_i$ 加权密度有下界 $c J_i q(y)^2$。

在 (4) 右侧减去[预测均值](rank.md#结论) $b_i$ 不改变积分，因为 $\nabla_i\psi(T_i)$ 在投影方向反号时变号。再在 $y$ 上把梯度移回 $\rho_i(c_i-b_i)$，得该条件积分的绝对值至多
$$
        C R_i\,\|\psi\|_{L^2(\nu)}
            \left(\int [\, |c_i-b_i|^2+q^2\|D_i c_i\|_{\rm HS}^2\,]dy
                                                   \right)^{1/2}.
$$
此处 $D_i c_i$ 表本点微分矩阵。用[闭球末项估计](vector.md#顺序求解及取极限)及[单球式 (3)](rank.md#证明)，括号内积分至多
$C J_i^{-1}\mathbb E[I_i\|D_i c_i\|_{\rm HS}^2\mid Y_{\text{早于 }i}]$。
先取期望用 Cauchy，按每个独立集求和用[整点平方 (1)](vector.md#结论)，得到 (3)。

## 由一维多项式读出温度导数

对 $0\le m\le d$，选一个次数至多 $d$ 的多项式满足
$$
        \int\psi_d(t)(1-t)^m d\nu(t)
                            =2m\int(1-t)^m d\nu(t).                 \tag{5}
$$
左边是有限维正定内积，故存在唯一。下面先用 (5)，最后给出范数。

给定其它全部真实自旋，在点 $i$ 对 $e^{\sigma_i\cdot h_i}$ 展开。$X_i$ 和场方向均垂直于 $P_i$ 的像。故对任何 $a\in\{0,1,2\}$，将
$X_i^a(\sigma_i\cdot h_i)^j$ 乘 $\psi_d(T_i)$ 再作单点均匀球面平均，相当于乘 $a+j$，只要 $a+j\le2d$。奇次时两边都是零，偶次时固定 $T_i$ 后正交补向量的半径平方为 $2(1-T_i)$，用 (5) 即可。因而作用于 $M^2 e^{\sigma_i\cdot h_i}$ 时，$j$ 的贡献是乘 $\sigma_i\cdot h_i$，$a$ 的贡献是把 $M^2$ 换成 $2 f_i M X_i$。作用于纯配分时只余第一种贡献。

对尾部，$|\sigma_i\cdot h_i|\le C$。在 $M^2$ 中分别展开 $M-f_iX_i$ 与 $f_i X_i$，绝对余量在单点积分后至多
$$
   C\,\frac{C^{2d}}{(2d-2)!}
         (1+\|\psi_d\|_{L^2(\nu)})
            \big[(M-f_i X_i)^2+f_i^2\big].
$$
固定其它点时 $M-f_iX_i$ 已固定，单点配分的倒数也有界。外层平均时 $\mathbb E(M-f_iX_i)^2\le V_0$ 且 $f_i^2\le N V_0/2$，用磁二点非负。纯配分项同样处理，故
$$
         |\operatorname{Cov}(M^2,\psi_d(T_i))-D_i|
                                                \le \epsilon_d V_0
$$
成立，允许增大常数以吸收下述多项式因子。代入 (3) 即证 (2)。

## 多项式范数

令 $\lambda=\ell/2,\ \beta_0=3/2$，$w=t^{\lambda-1}(1-t)^{\beta_0-1}$。除去归一化，(5) 表示线性泛函
$$
             p\longmapsto -2\int (1-t)p'(t) w(t)\,dt
$$
在次数至多 $d$ 的 Riesz 向量。取移位 Jacobi 多项式
$$
       P_j=\frac1{j!\,w}
             \frac{d^j}{dt^j}
                   [t^{j+\lambda-1}(1-t)^{j+\beta_0-1}] .
$$
反复分部积分可知正交，且
$$
 \int P_j^2 w=
     \frac{\Gamma(j+\lambda)\Gamma(j+\beta_0)}
          {(2j+\lambda+\beta_0-1)j!\Gamma(j+\lambda+\beta_0-1)}
                       \asymp (1+j)^{-1}.
$$
确实把导数移到另一份 $P_j$，乘上最高次项系数
$(-1)^j\Gamma(2j+\lambda+\beta_0-1)/(j!\Gamma(j+\lambda+\beta_0-1))$
和 Beta 积分即可。对 $j\ge1$，泛函在 $P_j$ 的值为
$$
         \frac{2\Gamma(\lambda)\Gamma(j+\beta_0)}
                          {\Gamma(j+\lambda+\beta_0-1)} .
$$
先对 $\lambda>1$ 分部一次，常数项由正交消掉，只剩 $2(\lambda-1)\int t^{-1}P_j w$。再用定义分部 $j$ 次即可，其余 $\lambda>0$ 按实解析性延拓。故 $\|\psi_d\|_2^2\lesssim 1+\sum_{j=1}^d j^{3-2\lambda}\lesssim\Lambda_N(d)$。这也完成了 (2) 的范数估计。$N\ge8$ 时令 $d\to\infty$ 得 (1)，对应的精确函数为
$(N-5)/t-(N-2)$。
