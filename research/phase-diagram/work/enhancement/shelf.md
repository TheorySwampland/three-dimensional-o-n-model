# 无序平面内的冻结升温必须极度平坦

研究推导，待复核。四分量最近邻模型，$\beta>0$。真实抽表用
$$
            \sum_{ij}\left(\beta P_i\cdot P_j+(\beta-q)Q_i\cdot Q_j\right),
             \qquad P=(X,Y),\quad Q=(Z,W).
$$
令 $m_P(q)$ 为 $X$ 轴体压强在零场的右导数。$\lambda_q$ 为真实无场半径平方 $a_i=|P_i|^2$ 的任意偶周期局部聚点。抽表以后冻结 $a$，另作自由穷竭的圆周图，指数为
$$
     \gamma\sum_{ij}P_i\cdot P_j+\sum_i(u X_i^2+h X_i),
             \qquad P_i=\sqrt{a_i}e^{\mathrm i\theta_i}.
$$
记这个图的 $X_0$ 均值为 $g(a;\gamma,u,h)$。先给定 $h>0$。

## 结论

假设某一 $q_*\in(0,\beta)$ 有 $m_P(q_*)=0$。对任意固定 $0\le q<q_*$，存在 $c,\rho>0$，使充分小 $h>0$ 时
$$
 \boxed{\quad
    \lambda_q g\left(a;\beta+c\,\frac{\log\log(1/h)}{\log(1/h)},0,h\right)
                              \le h^\rho .
         \quad}                                                      \tag{1}
$$
于是对充分小的 $b>0$，
$$
 \boxed{\quad
   \lim_{h\downarrow0}\lambda_q g(a;\beta+b,0,h)
                      \le \exp\!\left(-c'\,b^{-1}\log(1/b)\right).
       \quad}                                                        \tag{2}
$$
式 (2) 取 $h=\exp[-\epsilon b^{-1}\log(1/b)]$，$\epsilon$ 充分小，利用场及角键单调性。结论对可能的不同周期聚点一致。不要求 $\beta\in\mathcal D_4$。反用 (2)，若在原 $\lambda_0$ 上撤掉易轴后能获得一个严格慢于该速率的冻结磁化下界，就能推出所有 $q_*>0$ 的真实平面有序。现有[冻结易轴有序](order.md)尚未给出该下界。

## 冻结圆周的角键预算

先在有限偶周期上记真实表律为 $\lambda_q^\Lambda$。在任一固定子图 $D$ 上作冻结角图，取 $\beta\le\gamma\le\beta+1$，$0\le u,h\le1$。读数 $T$ 取任一点的 $X$ 均值或零场两点的 $X_x X_y$ 均值。在 $u=h=0$ 时可取 $P_x\cdot P_y$ 均值。对 $M\ge2$ 有
$$
            0\le \partial_\gamma\lambda_q^\Lambda T
                 \le C M\partial_q\lambda_q^\Lambda T
                       +C |D|\exp[-M\log M+C M]                    \tag{3}
$$
一致于 $0\le q\le q_*$。$\gamma$ 只在读数中改变，$q$ 只在抽表律中改变。

给任意 $ij\subset D$，令 $A_{ij}=\partial_{\gamma_{ij}} T$，对这条边的底系数求导。显式半径及圆周 Ginibre 给
$$
                 A_{ij}\ge0,\qquad
                 a_i\partial_i T\ge(\gamma/2) A_{ij}.
$$
固定其余 $a$。把 $A_{ij}$ 乘回冻结角配分平方，再除以取 $a_i=0$ 时的同一配分平方，所得函数关于 $z=\sqrt{a_i}$ 有非负 Taylor 系数。理由同[单点非负展开 (4)](../disorder/sprinkle.md#辅助的径向权)。其在复圆 $|z|=L\ge1$ 上的模至多 $C L^3 e^{C(L+L^2)}$，因为只改动本点星边、场、单点势以及显式插入。此处 $u=0$ 时上盖可直接用 $C L^3 e^{C L}$，一般 $u$ 时取到 $2M$ 次，选 $L=\sqrt M$，余项也至多 $\exp[-M\log M+C M]$。在 $0\le z\le1$ 配分比上下有界，真实 $a_i$ 的条件密度与均匀律一致可比。由于 $z^k$ 在该均匀平方律下积分时多乘 $1-a_i$ 只损失 $1+k/2+1$ 倍，得到
$$
       \lambda_q^\Lambda A_{ij}
            \le C M\lambda_q^\Lambda[(1-a_i)a_i\partial_i T]
                            + C\exp[-M\log M+C M].
$$
在固定余表下，右侧积分中的导数项至多为 $C$ 倍的 $T,a_i$ 条件协方差。对阈值函数检验时即 $t(1-t)$ 与上下段概率乘积的比较。去掉固定余表增加协方差，由格条件即可。最后用[被动减键 (2)](passive.md#不动活动平面的上尾比较)并对所有键求和得到 (3)。

以下取 $R=\lceil h^{-3}\rceil$，$D=Q_R$。写 $L=\log(1/h)$，取 $M=\lceil 40L/\log L\rceil$。沿 $\gamma$ 减少、$q$ 以速度 $CM$ 增加的直线积分。在任意预定的固定 $q$ 增量 $\delta>0$ 内，只要 $b_0=c\log L/L$ 的 $c$ 足够小，对全部 $0\le b\le b_0$ 有
$$
          \lambda_{q_0}^\Lambda T(\beta+b)
                     \le \lambda_{q_0+\delta}^\Lambda T(\beta)+h^{10}
                      \qquad(0\le q_0\le q_0+\delta\le q_*).         \tag{4}
$$
同样适用于 $D$ 的任意子图及平移。

## 无场的空间平均

在 $q_*$ 的真实偶周期律，令 $G^\Lambda(z)$ 为 $P_0\cdot P_z$ 的均值。对固定 $n$ 有
$$
          \limsup_\Lambda \frac1{|Q_n|}\sum_{z\in Q_n}G^\Lambda(z)
                                                   \le C/n.         \tag{5}
$$
说明所用的红外界。写指数为两块负梯度平方加上平移不变的单点势，$P$ 块的系数是 $\beta$。对该块的 $X,Y$ 分别作通常的反射高斯支配。具体地，向 $X$ 的差分加入实函数 $f$ 的差分。按对边镜像的 Cauchy 不等式，上下半盒将 $f$ 复制到对方得到的两份配分之积至少为原扰动配分平方。镜面相交边可将相应坐标换成 $X_i+f_i$，因高斯差核正定，单点势不受影响。对 $Y$ 同理。先按去常数的 $f$ 取最大值，梯度趋于无穷时配分趋零，故最大值存在。在最大点中令扰动不等的邻点对数最少。若有这样的邻点对，过这条键的镜面反射所得两份扰动仍是最大点，且两份的该对数之和比原来的两倍至少少二，因为穿面扰动差全部消失。矛盾。故最大配分在常数扰动处达到。二阶微分即得非零频谱上盖 $C/|k|^2$，$k$ 取在 $[-\pi,\pi]^3$。

零模除以体积趋零，因为 $m_P(q_*)=0$。对任意固定 $\epsilon>0$，用体压强右导数为零，取小的固定齐场使每点增压低于场乘 $\epsilon/2$，再用指数 Markov，即得周期 $X$ 平均超过 $\epsilon$ 的概率趋零。其余方向由旋转。故 $Q_{2n}$ 内 $P$ 的平均平方模在周期上极限至多为 $C/n$，低频 $|k|\le1/n$ 对红外界求和，高频用 Parseval。由 $G^\Lambda(z)\ge0$ 以及 $Q_{2n}$ 与其平移 $z\in Q_n$ 的交叠比例有正下界，即得 (5)。

在 $u=h=0$ 的冻结 $D$ 上，以 $C^0_{ij}$ 表示 $\langle\cos(\theta_i-\theta_j)\rangle$。由 (4)、增图及给定全表后恰为真实角图，只要 $q_2<q_*$ 固定且 $c$ 足够小，
$$
   \lambda_{q_2}^\Lambda\big[\sqrt{a_i a_j}C^0_{ij}(\beta+b)\big]
                       \le G^\Lambda(i-j)+h^{10}
                            \qquad(0\le b\le b_0).                 \tag{6}
$$
此处及以下周期总在 $h$ 固定后取充分大。

## 有场的路径比较

固定 $q<q_1<q_2<q_*$。反设 (1) 左侧对于某个充分小的 $h$ 大于 $h^\rho$，$\rho$ 在下文选定。在所取聚点对应的充分大周期上，冻结全周期在 $\gamma=\beta+b_0$、$u=0$、场 $h$ 的均值平均至少是 $h^\rho$。确实先取达到该严格不等式的有限自由盒，再用增图。按[截断 (3)](frozen.md#送到自由图)对场 $2h$ 及半径 $\lfloor R/3\rfloor$ 的盒，再按 (4) 用 $q_1-q$ 的增量，得到
$$
      \lambda_{q_1}^\Lambda g_i(a;\beta,0,2h)\ge h^\rho/2
                                  \qquad (i\in Q_{\lfloor R/2\rfloor}).
$$
这里和下文的 $g_i$ 改在 $D$ 读取。截断误差为 $O(h^2)$。

现在 $\gamma$ 在 $[\beta,\beta+b_0]$ 上均匀独立取样，按 $\lambda_{q_2}^\Lambda$ 抽表，记平均为 $\mathbb E$。取 $g_i=g_i(a;\gamma,0,2h)$。由[正负矩 (1)](negative.md#结论)有固定 $0<d<1$ 使
$$
           \mathbb E g_i^{-d}\le 2 h^{-\rho},\qquad
                  \mathbb E g_i\ge h^\rho/2
                              \qquad(i\in Q_{\lfloor R/2\rfloor}).
$$
这里在 $q_1$ 用 $g_i^d\ge g_i$，且增加 $\gamma$ 使均值上升。写 $C^1_{ij}$ 为同一表同一 $\gamma$ 的有场角差余弦均值。冻结图增压对 $\gamma$ 的导数是全部边的两场差，增压至多 $2h |D|$，故
$$
             \sum_{i\sim j}\mathbb E \Delta_{ij}
                   \le 2h|D|/b_0,\qquad
                 \Delta_{ij}=\sqrt{a_i a_j}(C^1_{ij}-C^0_{ij})\ge0 .
$$
给定表和 $\gamma$ 后取 $x$ 至 $y$ 的任意最近邻路 $\mathcal P$。由[两张有序圆周图 (4)](../thermal/segment.md#两张有序圆周图)，取 $U_i=C^0_{xi}/C^1_{xi}$，$U_x=1$，沿路求和并用 $C^1_{xy}\ge g_xg_y/\sqrt{a_x a_y}$，有
$$
       g_xg_y\le \sqrt{a_xa_y} C^0_{xy}
                   +2\sum_{ij\in\mathcal P}
                                   \sqrt{\Delta_{ij}/(g_i g_j)} .   \tag{7}
$$
这一步两次使用同一套半径，低场为零。

取 $n=\lceil h^{-\kappa}\rceil$，$x$ 在 $Q_{\lfloor R/4\rfloor}$ 均匀，$z$ 在 $Q_n$ 均匀，$y=x+z$，路取固定坐标次序。每条路至多 $3n$ 步。若其上有 $g_i<h^{1/8}$ 则直接对 (7) 左侧取上界一，该事件概率至多 $C n h^{d/8-\rho}$。其余情形的步项平均至多为 $C n h^{-1/8}\sqrt{h/b_0}$，因为对固定 $z$ 每一步是起点的平移，起点盒与 $D$ 体积可比。对 (7) 左侧先用表的 FKG 及角键单调性取下界，右侧用 (5)、(6)，送周期趋于无穷，得到
$$
               h^{2\rho}/4\le
                   C/n+h^{10}+C n h^{d/8-\rho}
                              + C n h^{3/8}/\sqrt{b_0}.
$$
取 $\kappa=d/32,\ \rho=d/128$ 即矛盾。证毕。
