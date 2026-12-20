# Q1　对不同无限路径计数的精确源

沿用[无限配对图](infinite.md)的零场局部极限 $\mathbb P_\beta$ 和齐向纯态 $\nu$。$X$ 是磁化轴，$Y$ 是一条横轴，$z_i=X_i+\mathrm iY_i$。对每条格边 $d$，令 $k_d(P)$ 为双向无限路径 $P$ 使用的该边副本数。

## 一　有限支撑的恒等式

任取有限支撑的复边权 $t_d$，有
$$
 \boxed{\quad
 \nu\exp\left(\beta\sum_{d=ij}t_d z_i z_j\right)
   =\mathbb E_\beta\prod_{P\ {\rm infinite}}
        \left(1+\sum_d t_d k_d(P)\right).
 \quad}                                                            \tag{1}
$$
只有有限个非平凡因子。所有次数都可取系数，特别地
$$
 \beta^q\,\nu\prod_{j=1}^q z_{x_j}z_{y_j}
   =\mathbb E_\beta\sum_{P_1,\ldots,P_q\ {\rm 两两不同}}
          \prod_{j=1}^q k_{x_j y_j}(P_j) .                           \tag{2}
$$
边可重复，$P_j$ 为有标号的无限路径。固定一条边重复 $q$ 次，左边只涉及两个点，右边的非零性就检验是否有至少 $q$ 条不同的无限路径过这条边。

**证明。** 先在有场有限图取 $u=e_X+\mathrm i e_Y$，$Q=uu^{\mathsf T}$，转置不共轭。$Q^2=0$ 且 $\operatorname{tr}Q=0$。把耦合矩阵从 $I$ 换成 $I+t_d Q$，按边副本和球面配对展开。在每个闭环上收缩指标给沿途矩阵乘积的迹，仍是 $N$。开链则由两个纵场腿夹住，给
$$
 e_X^{\mathsf T}\left(I+Q\sum_d t_d k_d(P)\right)e_X
      =1+\sum_d t_d k_d(P).
$$
矩阵对称，沿边方向任意。除以原配分即为 (1) 的开链版本。

撤场时需要支撑内所有开标记副本的同链关系。由[开链不丢段](strand.md#二两次访问之间的开链段不会丢失)，固定两处配对若同属开链，则中段趋于无穷长的贡献消失。两处在同一点且为不同访问时，直接拆开两配对，将中段两个半边接回成为闭环，余下半边相接。局部度数有界时重数有界，权比仅改变一个闭环因子，故同样成立。对固定格边副本选端点处的配对即可，若同一配对则无需估计。先截断有限支撑内的度数，再取有限对的并集。因此开链分组收敛到真正的无限路径分组。乘积模至多 $\exp(\sum_d |t_d|k_d)$，局部副本数有任意固定阶指数矩且沿撤场序列一致，故可取极限并逐阶求导。

## 二　一个盒遇见多少条路径

设 $Q_R=[-R,R]^3$，$E_R$ 为两端均在 $Q_R$ 的键，
$$
 K_R(P)=\sum_{d\in E_R} k_d(P),\qquad
 D_R(u)=\#\{P:K_R(P)\ge R^2/u\}.
$$
以下只计无限路径，$R\ge2$ 为整数。对 $1\le u\le R^2$，
$$
 \boxed{\quad
 \log\mathbb E_\beta(1+u)^{D_R(u)}
     \le C\beta R(1+\log^2 u),\qquad
 \mathbb E_\beta D_R(u)\le C\beta R\log(2+u).
 \quad}                                                            \tag{3}
$$
常数可取绝对常数。在有序点，令 $D_R$ 为经过盒内至少一个顶点的不同无限路径数，则
$$
                  c_\beta R\le\mathbb E_\beta D_R\le C\beta R\log(2+R).
                                                                        \tag{4}
$$

证明 (3)。在 (1) 中 $t_d=t\ge0$ 于 $E_R$，其余为零。选实函数 $f$ 在 $Q_R$ 等于 $L$，在 $Q_{2R}$ 外为零，近邻差至多 $L/R$，$0\le L\le R$。对有限窗 DLR 条件积分，在 $XY$ 平面将每个角 $\theta_i$ 平移 $\mathrm i f_i$。给定其余坐标，角参考律均匀，积分函数整且周期，故逐点平移合法。$z_i$ 乘上 $e^{-f_i}$，边点积实部的增量至多 $\cosh(f_i-f_j)-1$。取模后原权的额外代价至多 $C\beta R L^2$，得到
$$
 \log\mathbb E_\beta\prod_P(1+t K_R(P))
 \le C\beta R\left[L^2+tR^2 e^{-2L}\right].                           \tag{5}
$$
取 $t=u^2/R^2,\ L=\log u$，有 $L\le R$。每条被计的路径贡献至少 $1+u$，即得 (3)，第二式用 Jensen。每条过 $Q_R$ 的路径至少使用一条 $E_{R+1}$ 中的边，故取 $u=(R+1)^2$ 并放大盒一格得 (4) 上界。下界见[同一路径的访问关联](strand.md#四无限路径的条数)。

## 三　单条路径在盒内所占的份额

常数以下可依赖 $N$ 和正紧逆温区间。对 $u\ge1$，
$$
 \begin{aligned}
 \mathbb E_\beta\sum_{0<K_R(P)<R^2/u} K_R(P)
     &\le C R^3\frac{\log(2+u)}u,\\
 \mathbb E_\beta\sum_{K_R(P)>u R^2} K_R(P)&\le C R^3/u .               \tag{6}
 \end{aligned}
$$
第一式按 $R^2/(2^{j+1}u)\le K_R(P)<R^2/(2^j u)$ 用 (3)，最后一层若左端小于一就改取一。乘各层上界后用 $\sum_j2^{-j}\log(2+2^j u)\le C\log(2+u)$。

为证第二式，先证对 $x\ne y$，
$$
 \mathbb E_\beta\sum_P n_x(P)n_y(P)\le C/(1+|x-y|).                    \tag{7}
$$
有限有场图用[带访问权的开链公式](strand.md)式 (3)。写 $A=\sum_{P\ {\rm open}} w_xn_x(P)w_yn_y(P)$，$w_x=(N+2n_x)^{-1}$。去掉访问权后的量至多 $C_N\mathbb E[e^{2n_x+2n_y}A]$。把接触 $x,y$ 的作用强度按每个端点乘 $e$，场腿也如此，若直连则该边乘 $e^2$。所得配分比一致有界。新图上 $A$ 的均值至多新横向二点，由[单点改强比较](length.md#三去掉第二点的访问权)同样的条件符号论证，至多为原横向二点的常数倍。取撤场极限并用反射正性轴向界得 (7)。同点用局部二阶矩。每条内边副本在盒内有两个端点，故 $K_R(P)\le\sum_{x\in Q_R} n_x(P)$。于是
$$
                 \mathbb E_\beta\sum_P K_R(P)^2\le C R^5 .
$$
这给出 (6) 第二式。

若 $m_*>0$，从[有向访问律](prefix.md)取根，$P_0$ 为所见无限路径，则
$$
 \boxed{\quad
 \Pi_\beta\{K_R(P_0)\notin [R^2/u,uR^2]\}
     \le C_\beta\frac{\log(2+u)}u \qquad(u\ge1).
 \quad}                                                            \tag{8}
$$
为见下尾，在 $Q_{\lfloor R/2\rfloor}$ 平均取根位置 $x$，每次都用以 $x$ 为中心、半径 $R$ 的盒。若在此盒中 $K<R^2/u$，则在公共小盒 $Q_{\lfloor R/2\rfloor+1}$ 也成立。后者包含所有触及小盒根点的边，故一条路径能给出的有向根数至多为其中副本数的两倍。上尾则用公共大盒 $Q_{2R}$。两处使用 (6) 并按半径比调整 $u$，最后除以 $6\beta b\,|Q_{\lfloor R/2\rfloor}|$。半径比调整后若 $u$ 不足一，直接放大常数即可。

由 (8) 可知，典型有向根所见路径的盒内副本数在概率上有双侧二次量级。这控制整条路径在盒内的占用，尚未给出首次出盒时间的同阶下界。$C_\beta$ 中含 $1/(\beta b)$，所以这些估计本身不保证向更大逆温移动时 $b$ 保持严格正。
