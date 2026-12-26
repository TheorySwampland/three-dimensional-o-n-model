# 无磁接触时由一次短边排除分离流消失

**原格推导，待复核。** 采用[总方向闭迹](../current/loop.md)的一阶一致可积和[两套配对](probe.md#一张图上保留两种配对)。下面去掉磁矩的高斯性、复返性和小盒行和的幂次要求。核心是在带一条总方向闭迹的二阶矩中，只对**两条不同触面迹**应用 Wick。二阶矩中的另一项只须在取格距极限前截断。

## 结论

三维最近邻零场铁磁 XY，$R\to\infty$，$0<\beta_R\le\beta_\chi$，每个温度取全格自由态。记
$$
 \begin{gathered}
     G_R(v)=\langle z_0\bar z_v\rangle,\quad z_x=e^{i\theta_x},\quad
     g_R(l)=G_R(le_0),\quad b=g_R(\lfloor R\rfloor),\\
     X_s=\sum_{|v|_\infty\le s}G_R(v),\qquad
     N_R(l)=-\langle j_0(0)j_0(le_0)\rangle .
 \end{gathered}
$$
假设
$$
 \boxed{\quad
    g_R(\lfloor cR\rfloor)\asymp_c b\quad(c>0),\qquad
    X_R\lesssim R^3 b,\qquad
    \lim_{h\downarrow0}\limsup_R X_{hR}/(R^3 b)=0 .
       \quad}                                                       \tag{1}
$$
则有固定 $d>0$ 和 $a>0$，使沿此列所有充分大的 $R$ 有
$$
                 \boxed{\quad R^4 N_R(\lfloor dR\rfloor)\ge a .\quad} \tag{2}
$$
同距离的切向下界由[同温两轴比较](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)得到。这里只给出一个正比例距离，不将下界沿单调性向外传播。无需柱曲率、流方差或分离流矩的上界。

## 反设与磁点极限

若 (2) 失败，按正时间轴值单调性，可用 $d=1/j$ 取对角列使
$$
               R^4 N_R(\lfloor tR\rfloor)\longrightarrow0
                          \qquad(t>0).                              \tag{3}
$$
在此列上每枚磁腿除以 $\sqrt b$，按[分离磁矩的解析图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)取二、四、六点的共同局部一致极限。确实原格任一固定比例盒的点积行和均为 $O(R^3 b)$，较大盒可用轴值单调性补齐。所引反射和插值只要求当前温度在各空间位置相同，常数在上述温度段一致。下文 $G(x-y)$ 是分离二点极限，$F_{a_1\ldots a_n;b_1\ldots b_n}$ 是分号前正腿、后负腿的相应复磁矩极限。有限盒的同一记号加上标 $\mathrm{box}$。只在互异点上用连续密度。由[位置比较](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，正距上 $G>0$。沿轴有
$$
                  G(t e_0)\gtrsim 1/t,\qquad 0<t\le 1 ,              \tag{4}
$$
用[逐点比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)及 $G(e_0)=1$。因而本证明不需要先识别连续质量谱。

## 带闭迹的 Cauchy 不等式

用过格点镜面 $H=\{x_0=0\}$，左侧点的镜像记 $x'$。在负半空间内先取三个**固定**互离小盒 $X,Y,Z$，均与镜面正距分离。各自用非负概率窗 $f,h,l$，在格点上取归一质量 $f_x,h_y,l_z$，单点权至多 $C R^{-3}$。以下可用平滑窗，也可取任意固定小立方盒的均匀分布。先在一张镜面对称自由盒中工作。

取[触面局部时间](visit.md#共同触面迹与端口)及[总方向探针 (2)–(3)](probe.md#一张图上保留两种配对)。差方向的触面迹集为 $\mathcal P$，总方向在包括镜面在内的所有点配对，给出的非负两点重叠为 $P_{yz}$。令
$$
 \begin{aligned}
      m_p&=b^{-1}\sum_x f_x L_p(x),\qquad M=\sum_{p\in\mathcal P}m_p,\\
      B&=\sum_{p\in\mathcal P}m_p^2,\qquad
      D=M^2-B=\sum_{p\ne q}m_p m_q,\\
      P&=b^{-2}\sum_{y,z} h_y l_z P_{yz}.
 \end{aligned}
$$
三份量 $M,B,P$ 均非负。下文 $\limsup_R$ 对含辅助变量的期望指先固定 $R$ 取盒耗尽上极限。对当前三个固定小盒有
$$
 \begin{gathered}
    \limsup_R\mathbb E B=0,\qquad
    \limsup_R\mathbb E[M^2P]<\infty,\\
         \lim_{T\to\infty}\limsup_R
                    \mathbb E[P\mathbf1_{P>T}]=0.                    \tag{5}
 \end{gathered}
$$
第一项由 (1)、(3) 及[同触面迹消失](three.md#结论)得到，具体是该页最后一段的二阶结论。第二项按[带两枚标记的 (4)](probe.md#加两枚触面标记只付一条短边)，被积项至多 $C_{X,Y,Z} b^3(G_R(x-w)+b)$，其中 $x,w$ 是 $M$ 的两次取点。短边一次行和已足够。第三项正是[总方向闭迹的定性尾界](../current/loop.md#大值只须关心一条闭迹)，权重由相应盒的常数倍体积权支配。这里任何常数都允许在三盒靠近以前依赖它们的间隔和体积。

对每个固定的 $T>0$，
$$
 \begin{aligned}
        \mathbb E[MP]
         &\le \mathbb E[\sqrt D\,P]
                    +T(\mathbb E B)^{1/2}
                    +\mathbb E[MP\mathbf1_{P>T}]\\
         &\le(\mathbb E P\,\mathbb E[DP])^{1/2}
                    +T(\mathbb E B)^{1/2}
                    +(\mathbb E[M^2P]\,\mathbb E[P\mathbf1_{P>T}])^{1/2}.
 \end{aligned}                                                       \tag{6}
$$
这里 $0\le M-\sqrt D\le\sqrt B$。先送盒耗尽及格距极限，再令 $T\to\infty$，后两项消失。这一步并未声称 $\mathbb E[BP]\to0$。

### 异迹的八腿只容许一条短边

在剩下的项中有三个原格等式，
$$
 \begin{aligned}
   \mathbb E P&=b^{-2}\sum_{y,z} h_y l_z F^{\rm box}_{y y';z z'},\\
   \mathbb E[MP]&=b^{-3}\sum_{x,y,z} f_x h_y l_z
                          F^{\rm box}_{x y y';x' z z'},\\
   \mathbb E[DP]&=b^{-4}\sum_{x,w,y,z} f_x f_w h_y l_z
                          F^{\rm box}_{x w y y';x' w' z z'}.
 \end{aligned}                                                       \tag{7}
$$
最后一行在固定无向重图后先对总方向配对及单纯形权平均，等于给总方向加 $2(y-z)$。差方向不变，两条不同触面迹上的标记切开后四个端都通向镜面。把负端至面的段反向，依[异迹公式 (1)](../../../ising-to-o-n/work/sector/residue/fold-moment.md#任意阶镜面读数)得到 $x,w$ 两对同号读数，允许 $x=w$。这就给出最后一行，前两行为相同换向的零标、单标版本。

固定一个远离 $H$ 的负时间点 $z$，再固定 $y$ 使 $y,y'$ 都远离 $z,z'$，且 $y$ 严格在左半。让 $x$ 在 $z$ 的一个固定小邻域中，$x\ne z$。分别把三窗放在 $x,y,z$ 的充分小邻域，始终互离。取窗中任意取点，在 (7) 最后一行中，来自 $X$ 的两枚腿都是正号，来自 $X'$ 的两枚腿和 $Z'$ 的腿都是负号。于是 $X'$ 与 $Z'$ 再近也不能相配。**唯一能形成短边的负腿在 $Z$，至多配一次。** 全部其余配对都是固定长边，常数只依赖 $y,z$ 及已取定的邻域。由[复 Wick 上界](../../../ising-to-o-n/work/loop/overlap.md#极点以内)，即使两次 $X$ 取点重合，也有
$$
       \limsup_R\mathbb E P\le C_{y,z},\qquad
       \limsup_R\mathbb E[DP]\le
                C_{y,z}\big(1+\sup_{a\in X,c\in Z}G(a-c)\big).       \tag{8}
$$
仅短边用 (1) 下的分离二点收敛，其余长边只需一致上界。特别不必知道八点极限。固定 $x\ne z$ 令三窗分别缩至点，按 (6)–(8) 及分离六点连续性，有
$$
              F_{x y y';x' z z'}
                    \le C_{y,z}\sqrt{1+G(x-z)} .
$$
交换 $x,z$ 使用相同证明，常数仍可对 $x$ 的小邻域统一。这次交换连同探针的第二点一起改变。

## 六腿的反向比较

对两个实角的余弦用 Ginibre。选两角为 $\theta_x-\theta_z$ 和 $\theta_y+\theta_{y'}-\theta_{x'}-\theta_{z'}$。积化和差，先在格点作比较再取分离极限，
$$
 \begin{aligned}
     2G(x-z)F_{y y';x' z'}
           &\le F_{x y y';x' z z'}+F_{z y y';z' x x'}\\
           &\le C_{y,z}\sqrt{1+G(x-z)} .
 \end{aligned}                                                       \tag{9}
$$
故在时间轴上取 $z=-e_0,\ y=-s e_0,\ 0<s<1/4$，再取 $x=-(1+r)e_0$，由 (4) 对每个固定 $s$ 有
$$
        \lim_{r\downarrow0}
            F_{-s e_0,\,s e_0;\,(1+r)e_0,\,e_0}=0 .                 \tag{10}
$$
尚未让 $s$ 依赖 $r$。即使 (9) 的常数在 $s\downarrow0$ 时无界，此式也足够。

## 两个同号团的独立碰撞

只用[同号点裂的卷积证明](../../../ising-to-o-n/work/xy-cft/endpoint/square.md#同时碰撞的任意两种速率)在固定轴距一处的版本。为明确未用伸缩或旋转对称性，给出所需步骤。正腿在零附近，负腿在 $e_0$ 附近。设四点亏损
$$
 D_4(a,b;c,d)=G(a-c)G(b-d)+G(a-d)G(b-c)-F_{a b;c d}.
$$
由[两种交叉配对 (1)](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)，固定两枚非负负腿窗时，$D_4$ 对正腿两槽为半正定核。交换两对仍成立。对当前两组支撑，跨组固定正距，Wick 上界使 $D_4$ 在每槽按 $L^1$ 一致连续，且将整组同号对平移 $h$ 的变化至多 $C|h|$。后者由两端反射范数用跨面配对给出常数，保留固定空带后用正转移和[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)。这些比较可先在格点作，重合带的代价由跨面 Wick 上界随体积消失。

令 $d_*$ 为 $D_4(f,f;h,h)$ 在两份非负光滑概率窗同时向两个中心收缩时的上极限。对任一固定的半径 $\epsilon$ 概率窗 $p,q$，把它们移回各自原点，分别与 $f,h$ 卷积，再移回原位置。由两次凸性和整组平移，
$$
       D_4(f*p^0,f*p^0;h*q^0,h*q^0)
                            \le D_4(f,f;h,h)+C\epsilon .
$$
左边在 $f,h$ 收缩时趋于 $D_4(p,p;q,q)$。故上述下极限至少为 $D_4(p,p;q,q)-C\epsilon$，随 $\epsilon\to0$ 得到与上极限相同的值。对 $(f_1+f_2)/2,(h_1+h_2)/2$ 作两次极化，即得任意四份窗的极限相同。在每组互异点上可用任意窄窗逼近点值，故当两枚正腿分别趋零、两枚负腿分别趋 $e_0$ 时，分离四点有唯一共同极限 $2-d_*$，不要求两组的碰撞比例。

由 (10) 先令 $s_j\downarrow0$，再为每个 $j$ 选 $0<r_j<1/j$ 使对应读数小于 $1/j$。所以 $2-d_*=0$。平移后，将一枚非负概率窗收缩至 $-e_0/2$，两枚正腿从此窗独立抽取，两枚负腿各取其关于 $H$ 的镜像。所获同号四点平均必趋零。但由[单团估计 (2)](visit.md#一步不等式)及[近投影代价 (11)](visit.md#近投影与同点的代价)，在 (1)、(3) 下每份固定窗 $f$ 都有
$$
       \left(\int f(x)G(x-x')\,dx\right)^2
                      \le\iint f(x)f(w)F_{xw;x'w'}\,dx\,dw .
$$
确实先固定投影带宽送格距极限，再送带宽趋零。磁四点的近重合带仍用全跨面 Wick 控制。收缩 $f$ 时左边趋于 $G(e_0)^2=1$，矛盾，证明 (2)。

本页的假设只读磁二点。尤其只要某份按盒单位的磁场极限有分离二点且无原点质量，其任意实现列都满足 (1)，见[磁轴值的换算](../match/pair.md#单键估计传入极限)。有正的原点质量或只有白噪声时，(5) 的两次去集中不再由这里的论证保证。
