# 实纵场中的二荷倾斜与实际配偶的局部时间指数矩

**原格推导，待复核。** 取三维最近邻临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)，用一荷和二荷的零场点单位 $a_s,b_s$，$g_s=a_s^2$，$\Gamma_s=s^3 b_s$。用到 $1/2<\Delta$ 和 $2\Delta<D_2<3/2$，见[二荷严格端点](../endpoint/coincidence.md)。本页的时间是单份实色路的绝对时间。

## 局部输入

取有限铁磁 XY 图，非负实纵场 $h$，$z_j=X_j+\mathrm iY_j$。取一座或固定多座边长 $s$ 的立方体的并 $A$，相互距离不限。普通标签是一枚 $z_i$ 或 $\bar z_i$，双荷是同址两枚同号标签，各自算一个中心。给任一有限表 $P$ 记
$$
  d_i=\min\{s,\min_{j\ne i}(1\vee|x_i-x_j|_\infty)\},\qquad
  W(P)=\prod_{\rm 普通}a_{d_i}\prod_{\rm 双荷}b_{d_i}.
$$
单中心取 $d_i=s$。允许指定不同中心同址。写 $z^P$ 为标签乘积。要求在 $A$ 中有下列输入，亦可在一份上盖全部荷矩的图上满足。

* 对至多两枚双荷及至多两枚普通标签，$\langle z^P\rangle_h\le C_* W(P)$，包括奇数标签。
* 若 $i,v$ 同在一座所取立方体，$v=i\pm l e_1$，则 $\langle z_i\bar z_v\rangle_h\ge c_* g_l$。

可以先在无穷体积的上盖图检查这两项。固定 $s,A$ 时只需有限张表，在充分大自由盒把常数放宽两倍即可。[内区的上盖](local.md#局部磁矩的上盖)给出下文使用的版本。在同一座小盒，场仅在远处时亦可直接用[内区点态矩 (1)](../amplitude/external.md)及增边增场的全格上盖。

## 加一枚补奇偶的标签

令 $0\le v_i\le \Gamma_s^{-1}$ 支在 $A$，$M=\sum_i v_i\cos(2\theta_i)$。存在与图、$s$ 无关的 $c>0$，使所有固定有限表 $P$ 都有
$$
   \boxed{\quad
     0\le\left\langle z^P e^{tM}\right\rangle_h\le C_{|P|} W(P)
                    \qquad(0\le t\le c).
   \quad}                                                         \tag{1}
$$
这里 $|P|$ 只计标签总数。常数可依赖局部输入及盒数。由 Fourier 正性，正倾斜的未归一矩可在上述上盖图作估计，原图和任何逐点余振幅 $p$ 均适用，余图中的二荷含 $p_i^2$。把 $t v_i$ 换成任意模长不超过它的复系数时，逐阶绝对值仍由 (1) 控制。

说明如何在[纯二荷指数矩](../../non-gaussianity/radiallaw/charge.md#任意标号同时换表)中允许真实纵场。因为
$$
                    tM=t\sum_i v_i-2t\sum_i v_iY_i^2 ,
$$
[实锥稳定性](../../continuity/cone-source.md#实铁磁图)仍允许给全部标签分别添加源变量。给每枚标签只留零次及一次，用[多仿截断](../../non-gaussianity/reconnect/exchange.md#全体标号的齐次多仿式)，得到实系数右半平面稳定多项式 $P_0$。在严格正实场上作，允许零分量时用极限。每个系数是带原纵场和二荷取向的一张荷矩，按 Fourier 展开非负。

写 $P_0=P_e+P_o$ 分偶、奇总次数，引进共同的虚设标签 $\star$，源变量为 $u$。则
$$
                           P_e+uP_o
$$
仍右半平面稳定。确实对 $z=x+\mathrm i y$、各 $x_j>0$，多项式 $f(w)=P_0(wx+\mathrm i y)$ 的根都在闭左半平面，故 $|f(-1)|\le |f(1)|$。由实系数性得 $|P_0(-z)|\le |P_0(z)|$，于是 $\Re(P_e\overline{P_o})\ge0$，且 $P_e,P_o$ 不会同时消失。这正给出所说稳定性。现在偶表不添腿，奇表添一枚权一的 $\star$。若两表都含 $\star$ 就作为公共标签冻结。若只一表含有，它也可像一根普通标签一样移动。由所引[换表式 (3)](../../non-gaussianity/radiallaw/charge.md#任意标号同时换表)的多仿证明，两表的积开根至多为指定未冻结标签与另一枚未冻结标签同时换表所得各乘积开根之和。使用的是**一个**多仿多项式，多份同址真实标签按编号区分。

对照所引[三端退到两端](../../non-gaussianity/radiallaw/charge.md#从三端退到两端)的证明，以下列出所用初值和连续估计。令 $F(t)=\langle e^{tM}\rangle_h$，$C_t(P)=\langle z^P e^{tM}\rangle_h/F(t)$。取 $D_2<\rho<3/2$。在
$$
     F(t)\le2,\qquad C_t(P)\le 2 C_* W(P)
            \quad(\text{至多两双荷及两普通标签，普通数含 }\star)
$$
的区间内，普通表配空表用换表式逐对抽出。与 $\star$ 配对的普通端 $i$ 付 $C a_s\le C a_{d_i}$，同一输出最多含一枚 $\star$。实际普通标签与双荷标签的短偶极仍可在各自的盒内选取，距离 $\lfloor\kappa d_i\rfloor$，$\kappa>0$ 固定充分小。有界 $d_i$ 时双荷可拆成两根普通腿，费用只变固定倍。长偶极的单个分母有 $c_* g_{\lfloor\kappa d_i\rfloor}$ 下界，多对分母用[完整偶极 (7)](../../non-gaussianity/radiallaw/charge.md#辅助偶极的选择)的同一归纳。跨中心两对普通腿总费用与两短偶极之积的比因正规变化可取任意小，正倾斜未归一值又只增。分母表不含 $\star$。

其余去荷逐次把每个长双荷的一枚腿留在第一表，另一枚指定移动，第二表放各自完整偶极并冻结共有腿。输出第二表至多有两枚带辅助腿的双荷，或一枚裸双荷，按所引计价。带辅助腿的双荷再移动时，若伙伴为 $\star$，所得第二表恰是一双荷、一根普通辅助腿和 $\star$，属于上述连续估计的表。普通标签移动所需的权在两表中只付一次。因而其余递推不变，先得到三双荷及两普通标签的界。新添一枚双荷距最近旧中心为 $r$（截至 $[1,s]$）时，权至多增加 $C b_s(s/r)^{2\rho}$。仅最近旧中心的权可能增加超过固定倍。按 $v_i$ 求和由 $2\rho<3$ 一致有界，给 $|(\log F)'|\le C,\ |\partial_t C_t(P)|\le C W(P)$。首次到达即得固定 $c$。再为任意固定标签数另选 $\kappa$ 递推，[固定高阶](../../non-gaussianity/radiallaw/charge.md#固定高阶及已有的倾斜)的证明不用进一步缩小 $c$。这就证明 (1)。

## 真路上的偶数枚切口

指定表 $P$ 中各枚真实标签配到另一枚标签或实际纵场腿。要求普通互配时异号，两根同号腿不能直配。用 $\Omega$ 表指定的这些路的未归一正测度，除以原真空配分，每对直接配偶按实色单位，每条到场的路带实际场强。换成复标签直接互配时会另乘二，此处可丢。各条路都至少有一个指定端，条数记为 $k$。可以事先要求每个场端从某一子表中选取。令 $T_i^\gamma$ 为第 $\gamma$ 条路在 $i$ 的绝对时间，$T_i=\sum_\gamma T_i^\gamma$。有
$$
  \boxed{\qquad
      \int e^{\sum_i \epsilon_i T_i}\,d\Omega
                         \le C_{|P|} W(P)
                \quad(0\le\epsilon_i\le c/(4\Gamma_s),\,
                               \operatorname{supp}\epsilon\subset A).
  \qquad}                                                         \tag{2}
$$

先用 $e^u\le2\cosh u$ 在每条路上各付二，故每条路只取偶数枚新增标记。取总共 $n$ 枚有编号的标记，记其位置为 $i_1,\ldots,i_n$。按原路分配编号，只留每条都取偶数枚的分配。所有分配共同的系数仍为 $1/n!$。对每条指定路定向，先端为一枚真实标签。依路序切开各个带号标记，放两枚同号复腿，第一处的符号与该路起点相反，往后交替。于是所有新开段均有合法端色，最后一段到指定异号端时用到标记数是偶数，到实际纵场时亦合法。原标签 $P$ 上所有端色不动。

说明重访和重合标记时的计数。在一点有 $m$ 对接合、其中第 $\gamma$ 条路占 $l_\gamma$ 对。给定配对后，各次绝对时间与余量在该点按[单纯形份额](../amplitude/share.md)分配，每个接合参数一，余量参数一，见[真实时间密度](../../os/vector/suffix.md#时间密度)。因此在该点各路分到 $n_\gamma$ 枚标记，总数 $n_0=\sum n_\gamma$ 时，时间矩是
$$
               \frac{\prod_\gamma l_\gamma^{\overline{n_\gamma}}}
                         {(m+1)^{\overline{n_0}}},
       \qquad a^{\overline j}=a(a+1)\cdots(a+j-1).
$$
分子正是把有号标记分到各自路的接合、每个接合内按时间排序的方式数。每多一枚标记，切口两边各一根新腿，点配对分母总共多出 $2^{n_0}(m+1)^{\overline{n_0}}$。同一接合内允许连续多切，形成零步段。固定每对标腿哪一枚接在先端一侧，用这一种接法即可。把各枚标记的两根腿逐对接回，能从新表恢复原配偶、各路标记分配及其顺序。故无需对各路次序另付阶乘。所有新段的内积至少为一。于是合计代价至多 $2^n$ 乘所有标记符号的复荷矩之和，同一点上所有标记仍有不同编号。去掉配偶及偶数限制后用 Fourier 非负性求和，得
$$
       \int e^{\sum_i\epsilon_i T_i}\,d\Omega
              \le 2^k\left\langle z^P
                     e^{4\sum_i\epsilon_i\cos(2\theta_i)}
                            \right\rangle_h .
$$
应用 (1) 即得 (2)。

例如对 $i,j$ 相距 $l\ge s$，真实横向路的各项 $B_i(j,j)$、$\int T_i T_j\,d\mu_{hh}$ 在乘 (2) 的指数后仍至多为 $C b_s^2$。前者给两枚同号 $i$、两枚反号 $j$；后者在标记处先切开两次，给一条 $i,j$ 直配、另两枚各到场，按[两点切口 (2)](../antibubble/remote.md#一条实色路)计费。[绝对时间加法](path.md#在一个标记切开)保证切开以前的总时间就是各段相加。单标记 $\int T_i\,d\mu_{jh}$ 可用 $C b_s a_s$，只一条 $\mu_{ij}$ 可用 $C g_s$。这些上盖保留任一事件或非负子测度。对 $\mu_{hh}$ 本身须先有一个时间标记才能使用这个结论。

## 负纵向平方

在原作用上加 $-\sum_i\epsilon_i X_i^2$，每点 $0\le\epsilon_i\le \delta/\Gamma_s$，支在 $A$，其中 $\delta>0$ 充分小。写 $p_i^2=1-T_i$。相对于原图，一份规定开路**不经过新增二次项**时余配分比的改权为
$$
   \mathcal R_\epsilon(p)=
         e^{\frac12\sum_i\epsilon_i T_i}
      \frac{\left\langle
            e^{-\frac12\sum_i\epsilon_i p_i^2\cos(2\theta_i)}
                                  \right\rangle_{p,h}}
           {\left\langle
            e^{-\frac12\sum_i\epsilon_i\cos(2\theta_i)}
                                  \right\rangle_h}.
$$
这里余配分里的点为单位圆角，振幅显式写在二次项中。分子、分母两者各自介于 $1-C\delta$ 与 $1+C\delta$。确实 (1) 的未归一正倾斜界与 Fourier 正性在缩小剂量后给非常数 Taylor 项之和至多 $C\delta$，对余图先在每个系数补回振幅。故
$$
          \mathcal R_\epsilon(p)=(1+O(\delta))
                                    e^{\frac12\sum_i\epsilon_i T_i}.
                                                                    \tag{3}
$$
任意一张固定读数表 $D$ 插在余图中也有
$$
     \left|\langle z^D\rangle_{p,h;-\epsilon X^2}
                        -\langle z^D\rangle_{p,h}\right|
                          \le C_D\delta W(D).
                                                                    \tag{4}
$$
标签振幅含在读数中。确实展开分子、分母后同样由 (1) 逐项控制。该式为绝对误差，不把某份余图上的小读数当作相对单位。

给定 $0<\eta<1$，取 $\delta\le c\eta/4$。对 (2) 所列任一测度及 $0\le H\le1$，由 Hölder 得
$$
  \boxed{\quad
        c'\Omega(H)\le\int H\mathcal R_\epsilon\,d\Omega
        \le C_{|P|,\eta}\,\Omega(H)^{1-\eta}\, W(P)^\eta .
  \quad}                                                           \tag{5}
$$
若在余图中还要保留指定实际磁腿的连接，可先把这些连接并到规定的路中，只要总表和原配偶相容，同一估计适用。若只保留固定表的矩，可用 (4)。这里读数没有改成包含路在二次项内折转的全模型配偶。

对一张边长 $s$ 的面片 $J$，取 $c_i=1/|J|$、$\epsilon_i=\delta/\Gamma_s$ 支于面片，(1)–(5) 均可用。若另有误差 $\sum_{i\in J} c_i^2 b_l^2/\epsilon_i$，它只有 $C\delta^{-1}s b_s b_l^2$ 量级，因 $D_2>1$ 比 $b_l^2$ 小。这里仍用体积剂量，未增至 $1/(s^2 b_s)$。

## 非均匀剂量

(1)–(5) 中的剂量条件均可改用
$$
             \left(\frac1{s^3}\sum_{i\in A}
                   |\Gamma_s v_i|^p\right)^{1/p}\le1,\qquad
             p>\frac3{3-2D_2} .                                   \tag{6}
$$
对 $\epsilon$ 则相应令左侧至多为该处所用的小常数。条件 $v,\epsilon\ge0$ 不变。为证 (1)，取 $D_2<\rho<3/(2p')$，$p'=p/(p-1)$。在连续估计的导数中，最近旧中心距 $r$ 的权上界仍为 $C b_s(s/r)^{2\rho}$。在 $A$ 以 $s^{-3}$ 倍计数测度作 Hölder，$(s/r)^{2\rho}$ 有有界的 $p'$ 阶范数，故关于 $v_i$ 求和仍至多为常数。这是唯一需要剂量条件的地方，其余各步照旧。固定倍的剂量放大可在开始时把常数缩小。该结果允许先给一处**指定的**读数端选剂量，常数不随该选取而变。

## 保留纵色路时逐对撤去倾斜

现指定若干实际横色或纵色路，纵色路可接到实际场腿。其余仍用原纵场。要求每条被指定的路都有至少一个外标签，总表有相容的复标签赋号，即同路两枚显式腿可取异号，且要求作为双荷计价的同址两腿取同号。在诸指定配偶上令 $T_i^X,T_i^Y$ 是两色的合计时间，$p_i^2=1-T_i^X-T_i^Y$。则对 $-\sum\epsilon_i X_i^2$ 的倾斜，可以保留原图的同一正测度 $\Omega$，逐份乘以
$$
      \boxed{\quad
      \mathcal R_\epsilon^{X,Y}
         = e^{\frac12\sum_i\epsilon_i(T_i^Y-T_i^X)}
           \frac{\left\langle e^{-\frac12\sum_i\epsilon_i
                             p_i^2\cos(2\theta_i)}
                                      \right\rangle_{p,h}}
                {\left\langle e^{-\frac12\sum_i\epsilon_i
                                      \cos(2\theta_i)}
                                      \right\rangle_h}.
      \quad}                                                       \tag{7}
$$
这里先在普通边和实际场中按实色展开，到每个点时按色均匀配对。倾斜作为局部函数保留，不对它添加需计入指定路的配偶。于是这份倾斜后测度仍按真实纵横色的配对项相加得到相应读数。

事实上固定完整的有色表及配偶，某点有 $n_X,n_Y$ 对纵横接合。局部半径平方 $X^2,Y^2$ 在该项下为参数 $n_X+1/2,n_Y+1/2$ 的 Dirichlet 律。把每个已读接合在相应轴下单独取一个参数一的格，其余部分仍留两轴，各带剩余接合数再加 $1/2$。按 Dirichlet 合并与条件分割公式，给定已读诸格的时间后，剩余部分按比例 $p^2$ 缩放，恰为余配对在同一点的原角积分。因此
$$
                    X_i^2=T_i^X+p_i^2(X_i')^2,\qquad
                    Y_i^2=T_i^Y+p_i^2(Y_i')^2
$$
在这一条件律下成立，其中撇号为余图的单位角分量。对余表再求和及除以原图的倾斜期望，就给 (7)。这一论证同时说明为什么只读横路时 (3) 的时间指数取正号，而另有纵路时不能把新增的时间也取正号写成等式。

对任意 $0<\xi<1$，若 (6) 左侧对 $\epsilon$ 至多是充分小的 $\delta_\xi>0$，则对 $0\le H\le1$ 有
$$
    \int H\,d\Omega
         \lesssim_{|P|,\xi}
           \left(\int H\mathcal R_\epsilon^{X,Y}\,d\Omega\right)^{1-\xi}
                                   W(P)^\xi .                       \tag{8}
$$
确实 (7) 的分式仍为 $1+O(\delta_\xi)$。$\int(\mathcal R_\epsilon^{X,Y})^{1-1/\xi}d\Omega\lesssim W(P)$ 由 (2) 及 (6) 取得，再用 Hölder 即可。正向的 (5) 上界同样适用。因每次只涉及给定的真实标签表，无须取对全部随机路径自选剂量的一致上确界。

特别对 $S_i=2X_iY_i$ 与 $|i-j|_\infty\ge s$，
$$
 \boxed{\qquad
      \frac{\langle S_i S_j\rangle_h}{b_s^2}
           \lesssim_\xi \left(
                 \frac{\langle S_i S_j\rangle_{h;-\epsilon X^2}}
                                      {b_s^2}\right)^{1-\xi}.
      \qquad}                                                       \tag{9}
$$
两横腿直配，纵腿互配或分别到实际场。两类均能在 $i,j$ 分别取正、负二荷，故 (8) 中用 $W(P)=b_s^2$。只用每一固定对的比较，剂量可随 $i,j$ 选取，不损单点磁单位。
