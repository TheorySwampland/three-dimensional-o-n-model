# 相邻高度成组取样及真首达两侧的长返回

**研究推导，待复核。** 任意固定有限 $N\ge3$。一旦有比例不小的高度在首达两侧出现长返回，就能在一条路上读出任意固定多次，且相邻两次在空间中的间距受步数预算控制。除第一次以外，接到下一次的费用只按两次之间的距离计算。这一改动在普通上指数接近一时，把游程半径所需的幂门槛从一阶降到二阶。以下不假定 W。

## 普通桥与距离档

取[三维零场最近邻单位球面模型的偶周期磁化率端点](../../continuity/endpoint.md)，采用[该温度的偶周期极限](../../continuity/sphere.md)，不作其它阈值或选态识别。记 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$。沿用[四壳矩](excursion.md#设定)的最大模、$X_R,a$、桥 $\mu_{wf}$ 及留盒事件 $\mathcal C$。两窗 $w,f$ 为非负窗，支在目标带 $|h|\le R/4$ 两侧，负侧为起窗。设
$$
  0<e<1/4,\quad \lambda=2-e,\qquad
  R^3a^2\lesssim R^{1+e},\quad G(w,i)+G(f,i)\lesssim a,\quad
  G(i,j)\lesssim (1+|i-j|)^{-\lambda}.
$$
位置只取固定倍数盒内。各界先按固定 $R$ 取充分大的偶周期体积，再取热力学上极限，最后送 $R$。

记 $u_h$ 为首达高度 $h$ 的入步。对一条步列，$I_t$ 为位置，
$d(t,s)=\max_{t\le v\le s}|I_v-I_t|$。可用步下标读，也可在停留内用实际时间读。令 $\mathcal R_h(L,D)$ 表示存在
$$
                t<u_h<s,\qquad D\le d(t,s)<2D,
                \qquad |I_t-I_s|\le L .
$$
当 $D$ 充分大、$1\le L\le D$ 且
$$
               D\le R^\sigma,\qquad L\le D^{1-3e}R^{-e^2-\delta}
              \quad(0<\sigma<1,\ \delta>0),
$$
有某个 $\eta>0$ 使
$$
       \boxed{\quad \frac1R\sum_{|h|\le R/4}
               \mu_{wf}(\mathcal C\cap\mathcal R_h(L,D))
                 \lesssim R^{-\eta} .\quad}                        \tag{1}
$$
例如在 $x=\limsup\log_R X_R=1$ 时，任取 $0<\theta,\rho,\sigma<1$，在 $R^\rho\le D\le R^\sigma$ 可用 $L=D^{1-\theta}$。对这样的幂间隙 $\theta$，当 $e>0$ 很小时只须 $\rho(\theta-3e)>e^2$。

## 给定一份配对

使用[零方向指数矩](../symmetric/exponential.md#给每种访问次序自己的边权)的有限表形式。设任意固定数目的[普通桥](../traceaxis/active.md#普通链的绝对时间)共用实际时间表，给定各自端点。每条桥的两端都是格点，或有一端是 $w,f$ 中的一窗。后一类共有 $l$ 条。则全部指定桥的未归一质量至多为
$$
             \boxed{\quad C a^l\prod_{(x,y)}
                             (1+|x-y|)^{-\lambda}.\quad}          \tag{2}
$$
乘积只对格点间的指定桥，按重数取。格点可以重合。常数依赖于桥数。相比[在各桥中间删步 (2)](../continuation/hidden/arrival.md#固定数量的同表指定桥)，这里直接取 $\lambda$，不降为 $2\lambda-2$。

具体地，给每个格点腿编号。即使位置相同也分别编号，记总数为 $m$。编号间取距离
$$
 d(i,j)=(1+|x_i-x_j|)^{\lambda/2}\quad(i\ne j),\qquad d(i,i)=0 .
$$
因 $\lambda\le2$，这是度量。把全图按边长从小到大加边，两个连通分量合并时把已有两份顺序首尾相接。最终顺序使任一门槛以下的每个连通分量都是一个区间。按此顺序用相邻距离的累加值作实坐标 $t_i$，有
$$
                  d(i,j)\le |t_i-t_j|\le m^2 d(i,j) .
$$
确实，门槛取 $d(i,j)$ 时夹在两者之间的点全在同一分量，分量直径至多 $m d(i,j)$。下界用三角不等式。

在前三轴取[实参数零向量](../nullcone/forest.md#用同一根零向量切一对位置)
$$
    v_i=(1+t_i^2,\mathrm i(1-t_i^2),2\mathrm i t_i),\qquad
    v_\infty=(1,-\mathrm i,0).
$$
格点腿给 $v_i$，窗腿给 $v_\infty/a$。两格点腿双线性内积为 $2(t_i-t_j)^2$，格点窗腿为 $2/a$，两窗间为零。令 $F$ 为全部这些腿读数之和，则 $\langle F^2\rangle\lesssim_m 1$。由所引复方向的单参数估计，$\langle\exp F\rangle\lesssim_m1$。展开时所有收缩非负，取每枚编号腿各一次并只保留所需配对。每条指定桥的颜色因子等于双线性内积除以二，遂得 (2)。该步只用有限图的无零性，不用磁极限的 Wick 式或二荷纪录。

(2) 还可支付已读部分留下的余表 $q$ 上固定多处的逆幂。若后读指定桥在 $v$ 处合计至少有 $j_v$ 次接合，则可乘 $q_v^{-t_v}$，$0\le t_v<j_v+N/2$，常数可依赖固定幂和点数。给定配对及边数，[时间单纯形](../../large-charge/heisenbergmark.md#球面配对与份额)在该点给出余份额的 Beta 首参数至少 $j_v+N/2$，不同点的份额独立，逆矩至多为接合数加一的固定次幂。去掉步列限制后，按[指定外端重数 (2)](../reconnect/edgecount.md#结论)在同一配对上吸收即可。

## 选出相邻高度

以下以 $n$ 表任意预定的正整数。取 $D\le M\le R^b$，$b<1$ 固定。桥上有任意一种高度事件 $E_h$，可以依赖整路，记首达位置为 $Y_h$。给定一个充分小的 $\epsilon>0$。除去质量 $O(R^{-\epsilon})$ 的留盒路径，步数至多 $R^{1+e+\epsilon}$。确实在每个计数的步删边，按[指定步删边](../continuation/velocity.md#指定步的删边)保留两端停留。对每一有向边有两条窗臂，(2) 给 $C a^2$，数边后用 Markov 即可。

若其中一条路上事件发生的高度数至少 $R^{1-\epsilon}$，则有至少 $c_n R^{1-\epsilon}\,(M R^\epsilon)^{n-1}$ 个高度组 $h_1<\cdots<h_n$，使每个 $E_{h_\alpha}$ 都发生，且
$$
 \begin{gathered}
     32M\le h_{\alpha+1}-h_\alpha\le 2 M R^{2\epsilon},\\
     |Y_{h_{\alpha+1}}-Y_{h_\alpha}|\le Q,
               \qquad Q=M R^{e+5\epsilon}.
 \end{gathered}                                                     \tag{3}
$$
为此将目标带分成长度 $\lceil M R^{2\epsilon}\rceil$ 的段，取 $b+2\epsilon<1$。每段首达最小及最大目标高度之间的步数若超过 $Q$ 则去掉整段。各段对应的路段互离，故至多去掉 $O(R^{1-2\epsilon})$ 个高度。保留段中再删掉事件出现少于 $c M R^\epsilon$ 个高度的段，$c$ 为充分小的绝对常数。仍有至少 $R^{1-\epsilon}/2$ 个事件高度。以其中每个为首个选取，在同段的事件高度中依次排除距已选取高度不到 $32M$ 者，每次仍有至少 $c M R^\epsilon/2$ 个选择。最后排序至多重复 $n!$ 次。这证明 (3)。

因此，若对满足 (3) 的组，未归一事件质量加总再除以 $RM^{n-1}$ 有某固定负幂上界，且在求和时允许 $R^{C_n\epsilon}$ 的额外损失，则先选足够小的 $\epsilon$，即可得 (1) 型结论。这里可用的高度组总数至多 $C_n RM^{n-1} R^{2(n-1)\epsilon}$。

## 每段返回取三处步标记

取 $M=D$，$E_h=\mathcal R_h(L,D)$，只需 $L\le D/32$。对每个事件选一对见证。沿中段依次有至少 $c L^2D$ 种三步选择，起点 $i,j,k$ 依次满足
$$
  |i-Y_h|, |j-Y_h|, |k-Y_h|\le 4D,\quad
  |i-k|\le 4L,\quad |i-j|, |j-k|\asymp D .
$$
取最前、最后各 $\lfloor L\rfloor$ 步，另在中途离原起点介于 $D/3$ 与 $2D/3$ 处取一步即可。对同组的 $n$ 段，三步组按高度次序出现且互不重叠。确实各中段包含本段首达，且分别留在以该高度为中心、半厚 $4D$ 的互离水平带内。

删下这 $3n$ 个有向步，保留各处停留。按 (2) 计各桥，每个三步组内两段各付 $C D^{-\lambda}$。对固定 $i$，$j,k$ 各有 $O(D^3),O(L^3)$ 种，除以本组 $c L^2 D$ 种选择后只留 $C L D^{2-2\lambda}$。固定整个高度组，首个 $i$ 有 $O(R^2D)$ 种。对每一后继 $i$，有 $O(D)$ 个高度，横向与前一 $k$ 相差至多 $C Q$。乘上连接两组的桥费后，合计至多
$$
     C D\sum_{|z|\le C Q,\ z\in\mathbb Z^2}
             (1+|z|)^{-\lambda}\lesssim_e D Q^e .
$$
起终窗各付 $C a$。故对 (3) 的组求和再除以 $RM^{n-1}$，上界为
$$
       C_n R^{O_n(\epsilon)} R^e
                     \big(L D^{-1+2e}\big)^n
                     \big(D R^e\big)^{(n-1)e}.
$$
所设的 $L$ 使此式至多为 $C_n R^{O_n(\epsilon)+e-n\delta}$。先选 $n\delta>e$，再取充分小的 $\epsilon$，即得 (1)。

这一计数只排除返回两端比中间游程近得多的情形。两端相距与游程同阶时，仍须对跨切口的相互作用另作估计。
