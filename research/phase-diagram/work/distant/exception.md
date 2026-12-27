# 按异常位置个数分配二次场，保留可和的四次幂

研究推导，待复核。取[一处远标记](record.md)的 $m,U,s,n=s^3,\alpha>0$ 及单表量 $L_{ij},P_j(i),d_{ij}$。固定一座边长 $s$ 的格胞 $J$，点 $i\in D'$ 距 $J$ 为 $r\ge s^{1+\alpha}/2$。以下只对 $j\in J\cap D'$ 操作，允许只留其中任意子集。参数 $\theta>0$ 可任意小地预定，取表精度、辅助胞指数 $\zeta$ 随后选取。

## 结论

记 $A_{ij}=L_{ij}/U^2,\ p_{ji}=P_j(i)/(mU)$。有
$$
 \boxed{\quad
   \frac1n\#\{j\in J\cap D':
          A_{ij}>s^{-\theta}+s^\theta(d_{ij}+p_{ji})\}
                     \le C s^{8\theta}(b_r/U)^4 .
       \quad}                                                        \tag{1}
$$
只在给定的多项式区域内使用。和[体窗横向二荷](../../../ising-to-o-n/work/xy-cft/surplus/distance.md)的不同处在于额外平方。若对全部 $j$ 使用同一剂量，会只保留 $b_r^2$，它按三维体积不一定可和。这里对每个 $i$ 在选出异常表以后重定一次剂量。

## 变化的剂量

取 $E\subset D'\cap J$ 非空，$k=|E|$。按[扩充横向端](../../../ising-to-o-n/work/xy-cft/surplus/quadratic.md)加负纵向平方 $-\sum\epsilon_j X_j^2$，
$$
                    \epsilon_j=\frac{s^{-\gamma}}{b_s\sqrt{n k}}
                                    \,\mathbf1_E(j),
       \qquad 0<\gamma\ll\theta .
$$
对期望加下标 $\epsilon$。$X_i,Y_i$ 带初始半径，故倾斜与相同角图的单位自旋版本完全相同，只要在后者的单点势把 $\epsilon_j$ 改成 $\epsilon_j r_j^2$。有
$$
 \begin{aligned}
 L_{ij}&\le C\langle S_i S_j\rangle_\epsilon+O_M(s^{-M}),\\
 k_i(Y_z)&\ge c K(i,z),\qquad k_i(Y_h)\le C m_i+O_M(s^{-M}),\\
 k_i(S_j)&\le C P_j(i)+O_M(s^{-M}),\\
 D_i(Y_h,Y_z)&\le C P_i(z)+O_M(s^{-M}),\\
 D_i(Y_j,Y_j)&\le C B_i(j,j)+O_M(s^{-M}),\\
 D_i(Y_z,S_j)&\le C m U^2 d_{ij}+O_M(s^{-M}).
 \end{aligned}                                                       \tag{2}
$$
这里 $M$ 可任意固定，$k_i(F)=\langle Y_iF\rangle_\epsilon$，$D_i$ 用所引文的两枚指定 $Y_i$ 各自接出之式。$z=z_I$ 是 $i$ 所属格胞的共同辅助窗。

说明 (2)。对正负两种二荷指数及按点削弱后的同一量，[任意平方和权 (1)](weight.md)可用在 $s^{\gamma/2}\epsilon$ 上。首行先给定 $|X|$，有两张符号图，$S_i S_j$ 的条件均值非负且不超过一，倾斜只读 $|X|$。去掉 $|\sum_j\epsilon_j \Re P_j^2|>1$ 的部分只损指数小量，剩下密度代价有界。

其余各行用[回到纵向的实路 (4)–(5)](../../../ising-to-o-n/work/xy-cft/surplus/quadratic.md#回到原纵场的路)。对于普通开路，保留的配分比 $\mathcal R$ 满足
$$
          c\le \mathcal R\le C\exp\{\tfrac12\sum_j\epsilon_j T_j\}.
$$
确实从两张图各自提出 $\exp(-\sum\epsilon_j r_j^2/2)$，余图将 $r_j^2$ 换成 $r_j^2-T_j$，其余两份二荷指数期望均与一可比。余图的磁化还可从倾斜后换回未倾斜的上盖。指数在总时间权 $\sum\epsilon_jT_j\le1$ 时直接去掉。相反区域任一所用的规定开路或规定配偶，其指数加权损失不超过 $O_M(s^{-M})$。由[真实配偶的偶数标记](../../../ising-to-o-n/work/xy-cft/pulse/tilt.md#真路上的偶数枚切口)取 $s^{\gamma/3}$ 倍剂量，所余上盖只须绝对常数。有标号端时保留端腿至最后，复模至多一。若用 $T_i$ 或 $T_iT_j$ 加权则各自至多一；$m_j^p$ 附加的一条路可先接回再用整程时间上盖。软端 $z$ 取概率平均。场端无须另付一个全图体积，另一端为普通标签的链已经允许指定接场而在记号中保留场系数。这样得到 (2)。全部先在有限图实施，所用平方和指数界对任意实际有限删弱图成立，因为其有正系数的上盖可取未删角图。

## 使用横向二次型

置 $c_j=\mathbf1_E(j)$，$S_c=\sum c_j S_j$。取
$$
       a=\frac{k_i(Y_h)}{k_i(Y_z)},\qquad
       b=\frac{k_i(S_c)}{k_i(Y_z)},\qquad
       E_c=2\sum_{j\in E}\frac{D_i(Y_j,Y_j)}{\epsilon_j}.
$$
由[一枚普通端作中介 (2) 及旋转 (3)](../../../ising-to-o-n/work/xy-cft/surplus/quadratic.md#一枚普通端作中介)，
$$
   \langle S_i S_c\rangle_\epsilon
     \le 4aD_i(Y_z,S_c)+4bD_i(Y_h,Y_z)
           +2\sqrt{2a D_i(Y_h,Y_z)E_c}
           +4\sum_{j\in E}D_i(Y_j,Y_j).
$$
相同式在非单位半径成立，因 $\partial Y_i^2=2X_iY_i$ 且两个普通标签始终带各自原始或剩余半径，接触项和新增势中的系数均与此相配。由 (2) 及[远标记 (1)](record.md#一枚普通端)，对 $0<\kappa\ll\theta$，先取 $\gamma,\zeta$ 足够小，再取次幂误差充分小，得到
$$
 \begin{aligned}
   a&\lesssim s^\kappa/m,\qquad
       b\lesssim s^\kappa (U/m)\sum_{j\in E}p_{ji}+O_M(s^{-M}),\\
   D_i(Y_h,Y_z)&\lesssim s^\kappa mU,\qquad
    E_c\lesssim s^\kappa b_s\sqrt n\, k^{3/2} b_r^2 .
 \end{aligned}
$$
故在缩小上面 $\kappa$ 后，
$$
       \sum_{j\in E} A_{ij}
           \le C s^\kappa\left[\sum_{j\in E}(d_{ij}+p_{ji})
                 +n^{1/4} k^{3/4} b_r/U\right]+O_M(s^{-M}).
$$
一次的接触和项已用 $k\le n,\ b_r\lesssim U$ 吸收。现在取 $E$ 为 (1) 中的集合，若非空，左侧吸去第一项后余量至少 $k s^{-\theta}$。相除后取四次幂即证 (1)。
