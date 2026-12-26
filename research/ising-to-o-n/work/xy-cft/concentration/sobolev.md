# 任意阶的空间平方与固定的高频截断

**研究推导，待复核。** 用[双后验](replica.md)的非高斯伸缩协变自由 XY 子列，$1<q=2\Delta<3/2$。$|a|\le C_0$，$V=1+\int a^2<\infty$，$\mathcal Y$ 为 $a\Phi+W$ 的任意降级。这里不要求标准柱曲率、反演律、正边界或全格距极限。以下用任意阶的**空间二阶范数**代替逐点的任意阶范数。目标是[整张报告的固定光滑子空间](../isolation/project.md#整球面的光滑有限坐标)，使子空间的几何参数不依赖最后要得到的误差次数。

## 结论

任意边长 $L\ge1$ 的立方体 $\Lambda$、$p<\infty$、$0<\eta<3/4-\Delta$，有
$$
     \boxed{\qquad
       \| E[\Phi\mid\mathcal Y]\|_{L^p_\Pr(H^\eta(\Lambda))}
                         \le C_{p,\eta} V^C L^{3/2}.
     \qquad}                                                       \tag{1}
$$
$C$ 与 $p$ 及 $L$ 无关。空间范数含二阶积分和分数阶差商二阶积分。$C_{p,\eta}$ 至多按 $p$ 的固定幂增长。特别地[白噪声同伦](../isolation/white.md)及[有限投影的截断](../isolation/project.md)可在体积常数改为固定幂后使用。这里未证明关于创新导数的尾假设。

## 高频内积

在格距 $0<h\le1$ 的三维平移方格上取任意 $n$ 个不同位置，选一条坐标轴作时间方向。以每个位置为心，在同一时刻的切向平面取归一磁窗
$$
                     X_i=h^\Delta\Phi^c_{t_i}
                        (h^{-2}\psi((\cdot-z_i)/h)).
$$
窗在原尺度支于固定圆盘，二阶范数有界。令
$$
                  A_i=\prod_{\nu=1}^K(T_{b_\nu h}-1)X_i ,
                 \qquad K>3,\quad |b_\nu|\le 4
$$
其中 $T$ 沿时间轴作平移。先将每个 $X_i$ 截在 $[-B,B]$ 再取差，记为 $A_i^B$。由[法向有限差的三维估计](../isolation/normal.md#有向图求和)，
$$
                \left\|\sum_i w_i A_i^B\right\|_p
                         \le C_K B\sqrt p\left(\sum_i w_i^2\right)^{1/2}
                                        \qquad(p\ge2).              \tag{2}
$$
该文的 $K$ 阶差可取 $K$ 个不同步长，因为其[各自复时间圆盘](../isolation/normal.md#复时间可在孤立点各自移动)只要求单位尺度上各位移有界，逐次 Cauchy 及差分积分仍有 $C_K(h/r_i)^K$。允许支撑半径为 $h$ 的固定倍数。

取两份独立先验，第二份用撇号。给定第二份，在 (2) 用 $w_i=A_i'$，再用单窗 Wick 界，
$$
                 \left\|\sum_i A_i^B A_i'\right\|_p
                                      \le C_K B p\sqrt n.
$$
余量用 $\|A_i-A_i^B\|_p\le C_K\sqrt p\exp(-c B^2/p)$，这是先截裁原窗时的次高斯尾。取 $B=C\sqrt{p\log(2+n)}$，得到
$$
                \left\|\sum_i A_i A_i'\right\|_{L^p(\mu^{\otimes2})}
                            \le C_K p^{3/2}\sqrt{n\log(2+n)}.      \tag{3}
$$
若用同一份报告的后验独立抽取这两份样本，条件期望是 $\sum_i |E[A_i\mid\mathcal Y]|^2$。故由[换权式 (1)](replica.md#结论)，
$$
          \left\|\sum_i |E[A_i\mid\mathcal Y]|^2\right\|_p
                   \le C_K(2p+C V^A)^{3/2}\sqrt{n\log(2+n)} .      \tag{4}
$$
要点是右边的 $n$ 只付平方根及对数，不会因所取的后验矩阶增加而变差。

## 平移平均和空间差

记 $m=E[\Phi\mid\mathcal Y]$。将同一枚 $A$ 移到 $\Lambda$ 内一张 $h$ 方格的位置，平均方格平移。$n\le C(L/h)^3$，(4) 乘 $h^3$ 并用 Minkowski 得
$$
    \big\| E[A(x)\mid\mathcal Y]\big\|_{L^p_\Pr(L^2_x(\Lambda))}
       \le C_K(2p+C V^A)^{3/4}
                        (Lh)^{3/4}(\log(2+L/h))^{1/4}.             \tag{5}
$$
可先在稠密的有限平移表上使用，再以磁窗在真场二阶及各固定高阶的连续性取极限。

按[逐点重构式 (2)](reconstruct.md#只用同一轴上的差分)选择 $\chi_h$，仍取 $N=3K+1$。每一项都有一条坐标轴上至少 $K$ 个差。现在将该轴本身选作时间，$\varphi_h-\varphi_{2h}$ 先按该坐标切片，其余展开的位移只是改变方格平移量。对每个固定切片使用 (5)，再对切片高度及差分参数用 Minkowski，除去归一因子 $h^\Delta$。因此 $u_h=(\chi_h-\chi_{2h})*m$ 满足
$$
     \|u_h\|_{L^p(L^2(\Lambda))}
              + h\|\nabla u_h\|_{L^p(L^2(\Lambda))}
       \le C(2p+C V^A)^{3/4} L^{3/4}
                   h^{3/4-\Delta}(\log(2+L/h))^{1/4}.              \tag{6}
$$
梯度只落在最初的光滑窗。对 $\chi_1*m$ 及其梯度，直接用真场 Wick 得 $C\sqrt p L^{3/2}$。把 (6) 的两项用于分数阶差商，距离小于 $h$ 用梯度乘距离，其余用函数二阶范数。积分后至多多付 $C_\eta h^{-\eta}$，在凸立方体内即可。沿二幂 $h$ 求和给 (1)。所有测试先对原场取条件期望，故极限函数在分布意义下实现 $m$。

## 不随误差阶数改变的投影

令 $\beta=3-q>3/2$，$R\ge2$，固定 $\lambda>0$，读[径向振幅](../isolation/project.md#整球面的光滑有限坐标)
$$
                      a_R(x)=\lambda(1+|x|^2/R^2)^{-\beta/2}.
$$
此时 $V\le C_\lambda R^3$。对任意降级，(1) 给 $C_{p,\eta}R^{C_1} L^{3/2}$，$C_1$ 与 $p$ 无关。在半径 $L\ge R$ 至 $2L$ 之间乘 $a_R$，仅估二阶部分，其上盖变为 $C_{p,\eta} R^{C_1+\beta}L^{3/2-\beta}$。故取固定 $K_0$ 足够大，所有半径超过 $R^{K_0}$ 的部分在 $L^p_\Pr(L^2)$ 中至多 $C_p R^{-2}$。

在 $[-R^{K_0},R^{K_0}]^3$ 内以边长可比于 $\delta=R^{-P_0}$ 的立方格取有限表 $E_0$，每格使用一枚从一到零的光滑窗，仅在距离格面小于 $\delta^3$ 的区域改动，取两色后作普通二阶归一。$a_R$ 的上确界与 Lipschitz 常数一致有界，所以 $a_R m$ 的 $H^\eta$ 范数至多是 (1) 的固定倍。每次先用格平均近似，二阶平方误差至多为格内分数差商积分乘 $C\delta^{2\eta}$，这是把平均差写成格上二重积分。将格常数换成格平均乘上述光滑窗，另付二阶平方范数乘 $C\delta^2$。因此
$$
     \left\|\,\operatorname{dist}_{L^2(dx)}(a_Rm,E_0)\,\right\|_p
         \le C_p\left(R^{-2}
              + R^{C_1+3K_0/2}(\delta^\eta+\delta)\right)
         \le C_p' R^{-2}                                           \tag{7}
$$
只须取一个固定足够大的 $P_0$。两指数均可在所有概率矩阶之前选择。

每一份[有限投影式 (1)](../isolation/project.md#一个有限投影的条件密度)中的报告都是固定强度完整表的降级。给定其中的 $E$ 及精度不超过一的 $F$ 表，$E\supset E_0$，故 $F$ 上预测的二阶长度由 (7) 上盖。额外独立标准高斯也可补零。因此该式可用 $\epsilon_*=R^{-1}$，所用梯度 $dS$ 的高矩由[全表能量 (2)](replica.md#全空间能量)改为 $C_p R^{C_2}$。归一化截断平均及[四级补表](../isolation/extend.md#唯一需要求原函数的观测几何)相应只付 $R$ 的固定次幂，可由任意高阶小量吸收。此推导给的是这些报告分析步骤，不验证创新算子的尾、环屏蔽或局部原函数所需的其它输入。
