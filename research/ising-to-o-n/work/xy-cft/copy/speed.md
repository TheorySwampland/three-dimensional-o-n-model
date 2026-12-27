# 以真格散度矢量控制实际尺度速度

**原格推导，待复核。** 接[未取格距极限的 Ward 式](ward.md)及[真实格点模板](stress.md)。下文关键是只用无迹应力 $\mathcal T_R$ 和其格点散度 $\mathcal V_R$，不先在格上构造局部的迹。格长 $R=e^t$ 可为正实数，充分大。写
$$
       h=\zeta_R,\quad A_R=m_{\lfloor R\rfloor}(\mathcal V_R),\qquad
       H_\nu(t)=\sup_{s\ge t_0} e^{-\nu|t-s|} A_{e^s}.
$$
$A_R$ 取各坐标的一阶预测之和，按[应力 (3)](stress.md#逐尺度的自由壁界)一致有界。取 $\nu>0$ 充分小。令
$$
             \rho(t)=\exp\big(-t^{\xi}\big),\qquad
                0<2\xi<\alpha\kappa/4000 .
$$
$\alpha,\kappa$ 如[原格旋转](rotation.md)和[应力网距](stress.md)。于是每个固定 $\delta,C>0$ 都有 $h^\delta=o(\rho^C)$。

## 实际磁坐标

保留一份固定的单位格胞常值自旋分布 $s(y)$。取非负径向光滑紧支概率窗 $\psi$，记 $\psi_\rho(x)=\rho^{-3}\psi(x/\rho)$。置
$$
     X_R^a(x)=\int \psi_{\rho(t)}(y-x)s^a(Ry)\,d^3y,\qquad
        N_R=E[X_R^1(0) X_R^1(e_1)],\qquad
        G_R(\mathbf x)=N_R^{-p/2} E\prod_{i=1}^p X_R^{a_i}(x_i).
$$
对给定互离点表，$G_R$ 是真实的连续可微函数，且与同一归一下的真格互离点矩之差为 $O_{\mathbf x}(\rho)$。在归一因子中亦可用真格距离 $[R]$ 的二点作该比较。此处先平滑位置是为使**速度**有意义。对任一固定点表，
$$
          \boxed{\quad
        |\partial_t G_{e^t}(\mathbf x)|
                    \le C_{\mathbf x}\big(H_\nu(t)+\rho(t)^{c_p}\big)
                     \quad(c_p>0).
             \quad}                                                 \tag{1}
$$
常数可在任一固定互离紧集上一致，故允许再按固定互离光滑窗积分。以下还给出右侧小量下的归一响应公式。

## 一枚无散速度

暂以冻结的盒和系数 $a_R^{-1}$ 乘每个磁点，$\phi^a(x)=s^a_{[Rx]}/a_R$。分别记 $F$ 为所测点表的这一乘积，$Y$ 为参照对 $0,e_1$ 的第一分量乘积。写
$$
             M=E F,\qquad n=E Y\asymp1.
$$
对各表选光滑紧支 $U$，使 $v=\operatorname{curl}U$ 在第 $i$ 个磁点附近恒等于位置矢量 $x_i$。可在各个不交小球用 $\tfrac12 x_i\times(y-x_i)$ 乘上小球截断求和。记
$$
                       W_F(y)=y-v(y).
$$
它在第 $i$ 点附近为 $y-x_i$，在大球外为 $y$。取光滑径向截断 $\chi_{F,\delta}$，等于一处是删去各点半径 $2\delta$ 邻域后的半径 $1/\delta$ 球，零处是各点半径 $\delta$ 邻域及半径 $2/\delta$ 球外。每枚孔用同一缩放函数，在孔内匀等于零，外截断同样按固定函数缩放。$Y$ 同法。以下 $\delta=\rho^\tau$，$\tau>0$ 在给定阶数后取充分小。置
$$
        J_R(F)=R^{-3}\sum_{z\in\mathbb Z^3}
         \chi_{F,\delta}(z/R)\,W_F(z/R)\cdot E[\mathcal V_R(z) F].
$$
则
$$
  \boxed{\quad
    \partial_t G_{e^t}(\mathbf x)
       = n^{-p/2}\left\{J_R(F)-\frac{p M}{2n}J_R(Y)\right\}
                                                +O_{\mathbf x}(\rho^{c_p}) .
        \quad}                                                     \tag{2}
$$
在孔中心和 $W$ 的定义中，可将 $x_i$ 换成 $[R x_i]/R$，使其恰由格点平移取得。下文就是如此取，且在 $Y$ 的第二点也这样做，令近点公式与第一点相同。


## 从动窗到分部求和

对 $X_R^a(x)$ 换回单位格步的积分变量。微分时中心速度在当刻物理单位中为 $x$，窗宽的对数速度为 $1+\partial_t\log\rho=O(1)$。窗宽导数给一枚质量零的小窗；其与其余固定正距磁腿的配对按每腿乘 $a_R^{-1}$ 后为 $O(\rho)$。确实对该窗支撑在一枚固定小壁预测，逐格差分相加，[真预测 (3)](../aperture/kernel.md#完整外部预测)给相对于中心点的误差至多 $C(\rho+R^{-1})$，一阶或二阶均成立。其余每腿用自己不交小球的全正有界预测即可。同样给出普通点表和二点参照的 $O(\rho)$ 撤窗误差。速度 $x$ 改为取整中心只付 $O(R^{-1}\rho^{-C_p})$，由普通 Wick 及光滑窗导数即得。冻结的 $a_R$ 不作微分，因它只在对归一化比值求导**之后**同时乘到分子分母的对应各腿。

于是对分子未归一的中心移动使用[真格 Ward 式 (1)](ward.md#结论)，其中的 $K$ 可取 $\rho^{-C_p}$，所有 $\zeta_R$ 的固定正幂误差可吸收。用 $F_\rho$ 表冻结单位下的动窗乘积。因 $\mathcal T_R$ 无迹，
$$
      \sum_{ij}\mathcal T_{R;ij}(z)\partial_i v_j(y)
        =-\sum_{ij}\mathcal T_{R;ij}(z)
                       \chi_{F,\delta}(y)\partial_i W_{F,j}(y)
$$
作缩并时成立：在各孔及远端截断处，$\partial W_F$ 为单位阵。将乘积 $\chi W_F$ 的梯度换成中心差分再作分部求和，就得到 $J_R(F_\rho)$ 和
$$
     B_R(F_\rho)=R^{-3}\sum_z
            E[\mathcal T_{R;ij}(z)F_\rho]\,
           (\partial_i\chi_{F,\delta})(z/R)\,W_{F,j}(z/R).
$$


离散乘积法则在此只作一次整体梯度逼近，误差至多 $C R^{-1}h^{-C}\rho^{-C_p}$。由[格上模板的局部矩界](stress.md#格差与单镜的基本估计)和有限支撑的梯度估计即够。对参照对同样处理。

在 $J_R,B_R$ 中均可把 $F_\rho$ 换为 $F$，误差至多 $C \rho\,\delta^{-C_p}$。确实改动一腿时取半径 $c\delta$ 的内预测，按[位置差分 (3)](../aperture/kernel.md#完整外部预测)在其四倍自由盒内至多 $C \rho\,\delta^{-1-\Delta_0}$，$\Delta_0<3/4$ 用两点比的共同上幂。若该腿在更大格距的取整跨过一格，多付 $C R^{-1}\delta^{-1-\Delta_0}$ 亦可。应力或散度在自己 $c\delta$ 的自由盒作预测，各付 $C\delta^{-3},C\delta^{-4}$；证明见下节。其余磁腿保留有界预测，按[多盒切出](../stress/volume.md#一张切口的代价)将各一阶费用相乘。窗支撑在相应内盒。再计体积、$W$ 及梯度的固定次幂即可。同理各总和均至多 $\delta$ 固定负幂，故未微分的 $M,n$ 在取比值时也可撤窗。只需在最后取充分小的 $\tau$。

## 相对尺寸上的两份预测

以下 $r\in[c_0\delta,C_0/\delta]$，$c_0,C_0>0$ 任意固定。则
$$
 \begin{aligned}
       m_{\lfloor rR\rfloor}(\mathcal T_R)&\le C r^{-3},\\
       m_{\lfloor rR\rfloor}(\mathcal V_R)
             &\le C r^{-4}
                    \min\big(1,D(t)\max(r^\nu,r^{-\nu})\big),
       \qquad D(t)=H_\nu(t)+h^{\epsilon/2}.
 \end{aligned}                                                       \tag{3}
$$


确实，$\log(1/\delta)=o(\log(1/h))$，$\zeta_{rR}/\zeta_R\to1$ 一致，从 $\log(1/\zeta_R)$ 是取整后的小次对数幂即得。故在单位 $rR$，两个原格模板的相对网距在 $h^{1+o(1)}$ 上，裁剪常数仍符合[应力网距 (1)](stress.md#网和原格模板)。用该页 (3) 在此同一单位内比较两份不同网距，取 $\epsilon$ 为那里的正指数。再用定义的包络即得 (3)。

## 单腿的共同消去

设 $X_R$ 暂表 $\mathcal T_R$ 或 $\mathcal V_R$ 的一枚实分量，次数记 $d=3$ 或 $4$。令 $r=|z/R-x_i|$，$x_i$ 是取整后的中心。在 $r$ 充分小且 $\ge\delta$ 时，记
$$
       L_3(r)=1,\qquad L_4(r)=D(t)r^{-\nu}.
$$
有一枚只依赖该插入分量及**相对格位移**的数 $b_i(z)$，与所测磁词和该腿颜色无关，使
$$
 \boxed{\begin{aligned}
      |b_i(z)|&\le C L_d(r),\\
      |r^d E[X_R(z)F]-b_i(z)\,M|
                         &\le C_{\mathbf x}L_d(r) r^{\kappa_0}
 \end{aligned}}                                                     \tag{4}
$$
对某个固定 $\kappa_0>0$ 成立。

把 $i$ 腿换成复正一荷自旋。在它和 $X_R(z)$ 各自的半径 $c r R$ 处预测，再同时切出两只四倍盒。由 (3)，以该磁点为中心、半径 $l\asymp rR$ 充分大的壁上，读数
$$
                r^d X_R(z)\,(s^1_{R x_i}+i s^2_{R x_i})/a_R
$$
的 $m_l$ 至多 $C L_d(r) a_l/a_R$。$X_R$ 内部 $O(2)$ 不变，故这仍是一荷。


其余点在各自固定小盒可用有界预测，故以远端半径为 $R$ 的固定小比例应用[一荷自由盒版本 (4)](../pulse/response.md#一荷读数的自由盒版本)即得 (4)。读数和色共轭相容，可将系数与其共轭平均取实。具体地，对给定相对位移在原点取一次系数，作格平移后使用同一个。它可以同时用于参照对的任一腿，因引文对任意有界外测给同一系数。

在 $B_R(F)$ 每枚小孔的环带上，$W_F=y-x_i$，$|\nabla\chi|\le C/\delta$。对每一腿用 (4) 的三次情形。把该段与 $M/(2n)$ 乘 $B_R(Y)$ 的两枚孔段相减。三份求和的相对位移、权及应力分量完全相同，故 $b_i M$ 逐项消去。总误差为 $O_{\mathbf x}(\delta^{\kappa_0})$。在 $J_R$ 中同样处理从 $\delta$ 到任一小固定半径 $\eta$ 的近点积分，用四次情形，误差至多
$$
                  C_{\mathbf x}D(t)\,\eta^{\kappa_0-\nu}
                        \qquad (0<\nu<\kappa_0).
                                                                    \tag{5}
$$
因 $W_F$ 多给一份距离，每个二进环带只余所写的正幂，格点计数上盖在 $\delta R\to\infty$ 时一致。

## 远端与完成

在固定大球外记 $r=|z|/R$，$r\le2/\delta$。有
$$
       |E[X_R(z)F]|
             \le C_{\mathbf x}\, r^{-d-1-\epsilon_1} L_d(r),
       \qquad L_3(r)=1,\quad L_4(r)=D(t)r^\nu                      \tag{6}
$$
对某个固定 $\epsilon_1>0$ 成立。奇数腿时为零。对偶数腿，$X_R$ 已中心化，故可把磁词在固定小盒上先换成有界代表再减真均值。


对中心化表用[原格偶预测 (4)](../pulse/direction.md#原格的一个偶读数估计)传到半径 $c r R$ 的自由壁。以 (3) 处理 $X_R$ 所在的另一只自由盒，再同时切出两只四倍盒即得 (6)。所以 $B_R$ 的远界面仅付 $O_{\mathbf x}(\delta^{1+\epsilon_1})$。$J_R$ 中 $r\ge T\gg1$ 的尾部至多 $C_{\mathbf x}D(t)T^{-1-\epsilon_1+\nu}$。

这样已经消去 $B_R$ 的全部项。取 $\tau$ 充分小，所有误差均可写为 $\rho^{c_p}$ 乘固定常数，得 (2)。在离开近点及远端的余下紧区域，(3) 直接给 $C_{\mathbf x} D(t)$，结合 (5)–(6) 得 (1)。

## 归一极限的接口

若 $t_j\to\infty,\ R_j=e^{t_j}$，且 $H_\nu(t_j)\le C a_j$，$a_j>0$ 比任意固定正幂的 $\rho(t_j)$ 衰减都慢，即 $\rho(t_j)^c/a_j\to0$ 对所有 $c>0$ 成立，则可在 (2) 中先除 $a_j$，再只取插入位置在固定互离紧集上的极限。近点误差由 (5) 控制，远尾由 (6) 控制。对 $t_j$ 的任一有界偏移，仍用同一 $a_j$。若 $\mathcal V_{R_j}/a_j$ 在分离磁配对上趋于一枚三次标量 $z$ 的梯度 $\partial z$，则 (2) 右端的极限为
$$
                      \mathcal V_{-3z}(G) .                        \tag{7}
$$
此处右边 $\mathcal V$ 是[单位距二点的连续响应](../pairsector/orbit.md#绝对可积的归一响应)，基场须为不动场。


确实在每腿的相对球和远球之间分部积分，$\operatorname{div} W_F=3$。近端边界由[三次标量碰磁腿的单项](../isolation/insertion.md#单磁腿附近)按相同计数消去，远端由反演趋零；其余体积分正是对 $-3z$ 的参照扣除。外磁腿的归一 $n^{-p/2}$ 换为基场的单位距归一即可，$z$ 本身不随磁整体正倍率改变。这里按原格散度取正号，因而连续迹 $\theta=-3\Theta^E$ 的负号必须保留。
