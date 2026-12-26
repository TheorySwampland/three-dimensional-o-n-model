# 条件圆周图上带两臂权的分区与整面行和

研究推导，待复核。三维最近邻铁磁球面，固定 $N\ge3$，$\beta\in\mathcal D_N$，$m_*=0$，用[停场估计](stopping.md)的零场极限。下文在实际条件角图上选择一个负源，同时处理一张分隔面上的全部二进半径。只用已知的一荷盒和作退火输入，不要求给定振幅的边强有正下界。这里没有在振幅固定后假设任何反射正性。

## 记号

以 $R$ 为充分大整数，
$$
    \alpha=\sqrt{X_R/R^3},\quad u=X_R/R,\quad
    w_\pm=\frac{\mathbf1_{\pm 3Re_1+Q_{\lfloor R/4\rfloor}}}
                       {\sqrt{R^3X_R}},\qquad w=w_++w_- .
$$
给定全格平面外坐标 $V$，令 $r_y$ 为所留平面半径，$z_y=r_y e^{\mathrm i\theta_y}$。记
$$
  K(i,j)=\langle z_i\bar z_j\rangle_V,\quad
  A=K(w_+,w_-),\qquad U_y=K(y,w),\qquad
  W_y=\frac{\langle z_y^2\bar z_{w_+}\bar z_{w_-}\rangle_V}{r_y^2}.
$$
此页的 $K$ 是[条件单分量核](stopping.md)的两倍。给定 $V$ 的角律是零场铁磁圆周自由极限。所有 $r_y>0$，$U_y>0$ 几乎处处同时成立。令 $P$ 为 $Q_R$ 的整个内顶点边界平移到 $3Re_1$ 后所得的六面，分隔两窗。写
$$
  Q_y=\sum_{x\in P}\frac{K(y,x)W_x}{U_y U_x},\qquad
        \chi_y(d)=\sum_{x\in y+Q_d} K(y,x) .
$$
左式的 $Q_y$ 下标是点，和以整数为下标的格盒区分。

## 结论

有常数 $C,c>0$。按给定 $V$ 的角图定义
$$
     P_* = \left\{ y\in P:\,
         Q_y+\frac1{L_R}\sum_{d}\frac{\alpha\chi_y(d)}{d U_y}
                                      \le C u^4\right\},             \tag{1}
$$
其中 $d$ 取从一到 $R$ 的二次幂，$L_R$ 为其个数。则
$$
      \boxed{\qquad
         \mathbb E\sum_{y\in P_*} W_y\ge c/u,\qquad
         \left\|\left(\frac{\sqrt{W_y W_x}K(y,x)}{U_y U_x}
                        \right)_{x,y\in P_*}\right\|_{2\to2}
                                              \le C u^4.
             \qquad}                                               \tag{2}
$$
若 $u\le R^\eta$ 且 $0\le\eta<1/18$，在至少 $9/10$ 的振幅概率上，可对该角图选有限诱导图 $D$，使
$$
       K^D(w_+,w_-)\ge c/u,\qquad
                \sum_{y\in D\cap(P\setminus P_*)}W_y\le c/(2u).
                                                                    \tag{3}
$$
这里 $K^D$ 是保留原来各点半径的自由二点，图外延零。于是至少 $c/(2u)$ 的真实删图桥质量要在 $P_*$ 上过面。放大常数可将 $9/10$ 换成任意小于一的固定数。第一式 (2) 不限 $u$。

还有一个不选二进表的结论。在 (3) 所用的同一批振幅上，有非负表 $\mu$ 支在 $P$，满足
$$
  \boxed{\quad
      0\le\mu_y\le W_y,\quad \sum_y\mu_y\ge c/u,\qquad
      \sum_{y\in P} K(x,y)\frac{\mu_y}{U_y}\le C u^2 U_x
                                 \quad( x\in\mathbb Z^3).
          \quad}                                                    \tag{4}
$$
$\mu$ 还可取为保留 $c/u$ 质量的各有限诱导图上过面点质量表的凸组合极限。单点 $y$ 的过面质量可以只数桥从正窗出发首次触及 $P$ 的点。

## 退火输入

由[轴向上界](interval.md#零场输入与选管径)及[全方向旋转](../neutrality/rotation.md#结论)有
$$
      \mathbb E A\ge c_0/u,\qquad
      \mathbb E U_y\le C_0\alpha\quad(\text{全格}),\qquad
      \mathbb E \sum_{y\in P} W_y\le C_0 u .                         \tag{5}
$$
第一式在两窗间用 $G(i-j)\gtrsim R^{-2}$ 并按 $R^3/X_R$ 定标。第二式是整盒行和。末式先对每个 $y\in P$ 给出 $\mathbb E W_y\lesssim\alpha^2$。确实，在给定其余半径时，$W_y$ 是各非负项之和，逐项为 $r_i r_j$ 乘 $2y-i-j$ 的角荷矩，$i,j$ 在两窗中。由 Ginibre 随 $r_y$ 不减，且在 $r_y\ge1/2$ 时可按真空插入恢复 $r_y^2$。给定其余半径后该事件概率有正底，所以
$$
       \mathbb E W_y\lesssim
       \langle z_y^2\bar z_{w_+}\bar z_{w_-}\rangle
          \lesssim \mathbb E U_y^+\,\mathbb E U_y^- ,
            \qquad U_y^\pm=K(y,w_\pm).
$$
末步用[同号抽对](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)。这是对单个半径的估计，不使用整张表的格条件。

记 $P_d=P+Q_d$，令
$$
            b(x)=\frac1{L_R}\sum_d
                           \frac{\mathbf1_{P_d}(x)}{\alpha|P_d|},
              \qquad T=K(w,b).
$$
$\mathbb E T\le C_0$。若 $u\le R^\eta$ 如上，则[条件方差 (8)](stopping.md#全部外平面记录的协方差涨落)给
$$
         \Pr\{A<c_0/(2u)\}\le C u^2 R^{-1/5} u^{8/5}\log R=o(1).
$$
故通过放大 $C_1$，至少九成概率上同时有
$$
         A\ge c_0/(2u),\qquad T\le C_1,\qquad
                           M:=\sum_{P}W_y\le C_1 u.                 \tag{6}
$$

## 负源与一次分区

先逐张固定振幅。每个有限诱导图 $D$ 上将同窗普通桥按权 $w_+\otimes w_-$ 加起来。记从正窗出发首次触及 $P$ 的质量为 $\rho_y^D$，桥必触及 $P$。由[一访恒等式](../../../ising-to-o-n/work/large-charge/visitresponse.md#四枚外腿的拆点恒等式)在给定半径的圆周图上对两窗极化，及 Ginibre，
$$
           \rho_y^D\le\mathbf1_D(y) W_y,\qquad
                   \sum_y\rho_y^D=K^D(w_+,w_-).
$$
这里只用单访上界。也可在 $y$ 外完成全部配对，两个外标签若都连到 $y$ 就在该点接成一条访问桥；在场点另插 $z_y^2$ 时，$y$ 处回线的内积仍为一，角平均给同一质量乘 $r_y^2$。

取任意有限非负表 $h$。按[带号最优分区 (2)](../../../ising-to-o-n/work/xy-cft/kelvin/bond.md#有号源的最佳分区上界)在实际角图取一次分区，同[加权板](../../../ising-to-o-n/work/xy-cft/kelvin/weighted.md#分区和总代价)可先取充分大的有限盒逼近，得某个有限 $D$ 使
$$
  2[A-K^D(w_+,w_-)]+\sum_{y\in D}h_y(Kh)_y
                               \le 2K(w,h)+\epsilon .              \tag{7}
$$
事实上正源和负源的主式分别是 $K(w,w)-K^D(w,w)$ 与 $K(h,h)-K^{D^c}(h,h)$，第一式按两窗展开，各项的下降量非负；第二式丢失的第一端在 $D$ 内的质量至少是所列和。给定半径时只须把端点半径吸入所有源，内部作用用真实角边强度。$\epsilon>0$ 可任意小。

取 $b_1(y)=\mathbf1_P(y) W_y/(u U_y)$，置
$$
             h=\lambda(b_1+b),\qquad \lambda=\gamma/u .
$$
其中 $\gamma>0$ 取固定小常数，$K(w,h)=\lambda(M/u+T)$。又 $|P_d|\lesssim R^2 d$ 以及 $\alpha^2 R^2=u$ 给
$$
       \sum_{y\in D} h_y(Kh)_y\ge
               c\lambda^2 u^{-2}
          \sum_{y\in D\cap P}W_y\left(
                 Q_y+\frac1{L_R}\sum_d\frac{\alpha\chi_y(d)}{d U_y}
                              \right).
$$
给 (1) 的门槛暂记为 $H_0 u^4$。由 (7) 及过面质量上界，令 $\epsilon\downarrow0$ 后逐表有
$$
    A\le\sum_{P_*}W_y+C_2 (M/u+T)\,u^{-1}
                              (\gamma+\gamma^{-1}H_0^{-1}) .
$$
先取 $\gamma$ 充分小，再取 $H_0$ 充分大，(5) 给 (2) 的第一式。同样的选择可在 (6) 上把删图损失和坏点占用压到 $c_0/(10u)$，得到 (3)。算子界在 (1) 上将矩阵作用于向量 $\sqrt W$ 后直接用 Schur 检验，零权位置先删去。

## 任意负源的同时检验

在 (6) 上，另给任一有限概率表 $p$，把 $b$ 换成 $p/U$ 保留 $b_1$。此时 $K(w,p/U)=1$。由 (7) 再得一个 $D$，仍使 $K^D(w_+,w_-)\ge c/u$，且
$$
       \sum_x p_x\sum_{y\in P}
               \frac{K(x,y)\rho_y^D}{U_x U_y}
            \le \frac{u}{\lambda^2}[2\lambda(M/u+1)+\epsilon]
            \le C u^2 .
$$
最后取 $\epsilon$ 充分小。将全部保留 $c/u$ 质量的 $\rho^D$ 在 $\mathbb R^P$ 中取闭凸包，这是紧集。对 $p$ 支撑限于任意一个给定有限集，用有限维线性极小极大得到同一凸组合极限对该集内全部 $x$ 成立。再由有限交性质即得 (4)。

例如在 (4) 上对每点取 $x$ 遍历 $P_d$ 再相加，得到
$$
            \sum_{y\in P} \mu_y\frac{\chi_y(d)}{U_y}
                       \le C u^2\sum_{x\in P_d}U_x .
$$
[有限管的乘积](interval.md#结论)在 $d=\lfloor R^{0.9998}\rfloor$ 给全图 $X_d/d\gtrsim R^{0.0002}/u$。式 (1) 强迫若干实际过面位置有相反方向的限制，比较时还须保留 $U_y/\alpha$。正是这张依赖振幅的低行和位置表，以及它承载的过面质量，尚待排除。用固定位置的平均不能直接作此步。
