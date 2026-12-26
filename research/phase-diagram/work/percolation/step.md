# 留盒开路的实际步数给出冻结磁化率的倒数阶下界

研究推导，待复核。三维零场最近邻铁磁球面，固定有限 $N\ge2$，$m_*(\beta)=0$。沿用[留盒开迹](bridge.md)的单实轴归一，$\pi$ 为平移不变参考态。写
$$
    C(i,j)=\pi(X_i X_j),\qquad X_l=\sum_{x\in Q_l}C(0,x).
$$
固定维数 $a=1,2$ 的活动块，其中 $a<N$。按 $\pi$ 抽取投影长度 $r_i$，在给定表上用自由号图或圆周图，实际边强为 $(\beta-\delta)r_i r_j$。在盒 $B$ 中的单实轴二点（含长度）记为 $K^r_{B,\beta-\delta}$，全格自由核写作 $K^r_{\beta-\delta}$。令
$$
                \Xi_\delta=\sum_x \pi K^r_{\beta-\delta}(0,x).
$$

## 结论

对 $R\ge4l,\ 0\le\delta<\beta$ 有
$$
 \boxed{\begin{aligned}
  0\le \sum_{x\in Q_l}
    \big[C(0,x)-\pi K^r_{Q_R,\beta-\delta}(0,x)\big]
        &\le C_0 X_l\left(\frac lR+\delta X_l\frac Rl\right),\\
  0\le \sum_{x\in Q_l}
    \big[C(0,x)-\pi K^r_{\beta-\delta}(0,x)\big]
        &\le C_1 X_l\min\{1,\sqrt{\delta X_l}\}.
 \end{aligned}}                                                     \tag{1}
$$
特别在任一 $\beta\in\mathcal D_N$ 且 $m_*=0$，
$$
             \boxed{\qquad \Xi_\delta\ge c/\delta
                           \qquad(0<\delta<\beta).\qquad}             \tag{2}
$$
这解除了[温差积分](span.md)中 $3/2$ 的例外以及必须取上极限的限制。关键是**先只给留盒的开路收费，再在原模型求步数和**。不需要控制可见 FK 簇在接通两端后是否还触远壁，也没有改变记录律的温度。

## 单边的费用

在任意有限零场球面图上取原边强 $J$，在诱导子图 $B$ 上取 $0\le J'\le J$。让 $f$ 为支于 $B$ 的非负窗，$C_f(i)=\langle X_i X_f\rangle_J$，$z=X+\mathrm iY$，其中 $Y$ 是另一根实轴，不要求它属于活动块。令 $\mathcal P_f$ 为原图两端加权的普通开迹测度，总质量 $\langle X_f^2\rangle_J$。对一条路 $\eta$ 记 $n_e$ 为它在无向边 $e$ 上的实际步数，回头和重复均计。有
$$
 \begin{aligned}
   \mathbb E_J K^r_{B,J'}(f,f)
      &\ge \int_{\eta\subset B}
          \prod_{e\in E(B):J_e>0}(J'_e/J_e)^{n_e}\,d\mathcal P_f(\eta),\\
   \int n_{ij}\,d\mathcal P_f
      &=\frac{J_{ij}}4\langle z_i z_j\bar z_f^2\rangle_J
          \le 2J_{ij} C_f(i) C_f(j).                               \tag{3}
 \end{aligned}
$$
第一行左边的期望按 $J$ 的真实记录取。给定长度表后，用[单路的剩余配分比](bridge.md#按原记录只改盒内最后才删边)。改变边强后，步列本身恰乘所示乘积。每个剩余配分比是额外缩短投影长度后的真空配分除以未缩短的真空配分。对任何边求对数导数，得到缩短图中的角二点乘缩短因子减去旧图的角二点，依 Griffiths 或 Ginibre 非正。因此改弱盒内边和删掉盒外边都只会使这份比值增大。对原强度的条件开路按表求平均，球面半径的 Beta 积分接回 $\mathcal P_f$，并保留完整步列。这里没有对 $N$ 分量的剩余配分比作单调性假设。

第二行是[标记真步 (1)](../dilation/retain.md#两个读数)的双窗版本。直接沿路剪开一次 $i\to j$ 的有向步，前后两段用两根不同实轴。恢复此步时标记选择抵消阶乘变化，所得权为 $J_{ij}\langle X_f X_iY_j Y_f\rangle_J$。反方向相同，由[四阶缩并](../dilation/access.md#从矩阵到边数和行数)即得等式。上界用[双窗式 (1)](../doubling/twin.md#结论)的末对角，复二点为 $2C_f$。这一步适用于原来的全部分量数。

特别地，由 $1-\prod_e(1-t_e)^{n_e}\le\sum_e t_e n_e$，
$$
   \langle X_f^2\rangle_J-\mathbb E_J K^r_{B,J'}(f,f)
       \le \mathcal P_f(\eta\not\subset B)
          +\frac14\sum_{ij\in E(B)}(J_{ij}-J'_{ij})
                                    \langle z_i z_j\bar z_f^2\rangle_J .
                                                                    \tag{4}
$$
右侧第二项只在 $B$ 内求和。若需保留开路的实际长度，可直接在 (3) 第一行保留权。

## 全格的求和

先在大偶周期上取 $f=\mathbf1_{Q_{2l}}$，$B=Q_R$，$R\ge 8l$。在 (4) 送周期趋于无穷。左侧只读有限窗，右侧的开路出盒质量按[触面反射与两窗估计](bridge.md#留盒分子的比较)上估为 $C l^3 X_l(l/R)$，其余项均可先在有限周期用 (3) 再对固定有限和取极限。因格度有界，第二项至多 $C\delta\sum_{i\in Q_R} C_f(i)^2$。在 $|i|_\infty\le4l$ 时有 $C_f(i)\lesssim X_l$，在二进环带 $s<|i|_\infty\le2s$、$s\ge4l$ 上由[点值与盒平均](../../../ising-to-o-n/work/periodic-threshold/chord.md)有 $C_f(i)\lesssim l^3 X_s/s^3$。所以
$$
  \sum_{i\in Q_R} C_f(i)^2
       \lesssim l^3X_l^2+l^6\sum_{s=2^j l,\ l\le s\le R}X_s^2/s^3
       \lesssim l^3 X_l^2(R/l).                                     \tag{5}
$$
末步由[滑动红外界](../doubling/critical.md#每个尺度区间保留一定比例的尺度)
$X_s\lesssim(s/l)^2 X_l$，二进和为几何和。

由[原温度的全格条件核识别](../resample/mass.md#无磁化发散点)和增图比较，左侧每对端点的损失非负。取 $u,x\in Q_l$，两端 $u,u+x$ 的盒损失不小于改用 $u+Q_{R+l}$ 的损失。对两端求和再除以 $|Q_l|$ 即得 (1) 首行在 $R+l$ 上的版本，换回 $R$ 时固定倍范围用平凡界。全格取 $R/l\asymp(\delta X_l)^{-1/2}$ 即得次行。

在发散集上 $X_l\to\infty$，且 $X_{2l}\le C X_l$。对小 $\delta$ 取二进尺度使 $c_2/\delta\le X_l\le C c_2/\delta$，固定 $c_2$ 充分小，次行左边至多 $X_l/2$，证得 (2)。较大温差只用原点对角。冻结全格行和无穷时同样成立。
