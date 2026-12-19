# 倾斜磁化与传递净流的分离

采用三维最近邻铁磁 XY 的自由方截面和原格点时间。记 $P(h)$ 为齐次正场相对零场的单位体积压强增量，$M(h)=P'(h)$。用
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 \rho(h)=\frac{h^2}{2}\sum_x x_1^2 K_h(x),\qquad
 Q(h)^2=\frac{\rho(h)^3}{h M(h)}
$$
表示实场全格自由穷竭读数。$Q$ 用二阶矩长度。每条正时间边加纯虚偏移 $-\mathrm i\mu$，写 $F(\mu,h)$ 为化学势与正场同时加入时相对无场无偏移的增压，$g(\mu)=F(\mu,0)$。均先在有限自由横截面取时间周期长度趋于无穷，再放大横截面。按[正场传递](../lee/stiffness.md)，$h>0$ 时也可从时间自由的长方体先取时间极限。

## 任意正场的估计

对 $\mu,h>0$ 及 $s\ge1$，有
$$
 \boxed{\quad
 0\le h\,[\partial_h^+ F(\mu,h)-M(h)]
 \le \frac{2(\cosh s-1)}{s^2}\,\mu^2\rho(h)
       +\frac{2}{s}\,\mu\,\partial_\mu^+ F(\mu,h).\quad}              \tag{1}
$$
右导数可用[联合凸性 (1)](../continuity/pressure.md)估计为
$$
 \mu\partial_\mu^+ F(\mu,h)\le F(2\mu,h)\le
 \tfrac12 [g(4\mu)+P(2h)] .                                            \tag{2}
$$
因此若 $hM(h)\le G$，$g(4\mu)\le C_0 G$，则
$$
 h[\partial_h^+ F(\mu,h)-M(h)]\le
 \frac{C G}{1+\log_+(G/(\mu^2\rho(h)))} .                              \tag{3}
$$
这里的 $C$ 只依赖 $C_0$。对分母对数不大时直接用 $h\partial_h^+ F\le F(\mu,2h)$，后者由联合凸性与 $P(4h)\le 16 hM(h)$ 控制。其余情形可选 $s=\log(G/(\mu^2\rho(h)))$。

## 两种读数来自同一条开路

先在有限自由长方体 $\Lambda$ 上取 $h>0$。令 $F_\Lambda$ 为上述增压除以体积后的读数，$P_\Lambda(h)=F_\Lambda(0,h)$。时间自由使得偏移可以完全移至各点场，场的纯虚角为 $\mu x_1$，约定整体反号无影响。按[源间开放路径展开 (2)](../lee/screen.md)，每条开放路径连接两条带标号的源腿，若端点在 $i,j$，则权中恰含
$$
 h^2\cosh u_{ij},\qquad u_{ij}=\mu(i_1-j_1).
$$
其他闭圈、配对及普通边的权与 $\mu,h$ 无关。用零偏移以外也非负的展开权归一化。定义 $A_{ij}(\mu,h)$ 使路径的有序端点计数均值为 $h^2\cosh u_{ij}\, A_{ij}$，每条路径计两个方向。包括 $i=j$ 时也计两个方向。由同一页标记开路的配分比比较，
$$
 0\le A_{ij}(\mu,h)\le A_{ij}(0,h)=K_h^\Lambda(i,j).
$$
具体地，标记路径后余图的边与场都按各点参数削弱，削弱前后配分比在偏移下不超过无偏移下的对应比。求和使用相同的路径、标记参数积分与边权。这里不需要给倾斜模型的自旋乘积假定符号。

逐项求导得
$$
 \begin{aligned}
 h\partial_h F_\Lambda(\mu,h)
    &=\frac{h^2}{|\Lambda|}\sum_{i,j}\cosh u_{ij}\,A_{ij}(\mu,h),\\
 \mu\partial_\mu F_\Lambda(\mu,h)
    &=\frac{h^2}{2|\Lambda|}\sum_{i,j} u_{ij}\sinh u_{ij}\,A_{ij}(\mu,h).
 \end{aligned}                                                          \tag{4}
$$
各项有限，有限体积的源与边次数有任意固定指数矩。第一式减去 $hP_\Lambda'(h)$ 后非负，由[纯虚偏移增场单调性](../lee/potential.md)得到。其上界可将 $\cosh$ 换成 $\cosh-1$。在 $|u|\le s$ 时用
$$
 \cosh u-1\le (\cosh s-1)u^2/s^2 .
$$
在 $|u|>s$ 时用 $(\cosh u-1)/(u\sinh u)=\tanh(u/2)/u\le1/s$。代入 (4) 即得 (1) 的有限体积版本，其中
$$
 \rho_\Lambda(h)=\frac{h^2}{2|\Lambda|}\sum_{i,j}(i_1-j_1)^2 K_h^\Lambda(i,j)
 \le \rho(h).
$$
最后一式可把长方体平铺于更大自由盒，接边时保持相同的时间偏移，逐次用纯虚单调性比较偏移零点的二阶项。大自由盒的二阶项收敛由[固定正场的一致衰减](../lee/screen.md)与内点极限得到。

为说明在导数不连续处也可取 (1)，先在场区间 $[h,h+\varepsilon]$ 对有限体积不等式除场后积分。用向前差商 $[F_\Lambda(\mu+\delta,t)-F_\Lambda(\mu,t)]/\delta$ 控制其中 $\partial_\mu F_\Lambda(\mu,t)$，因 (4) 背后的正权写成指数和而对 $\mu$ 凸。先取时间极限，再放大横截面。所需有限体积界例如 $0\le F_\Lambda(\mu,t)\le t+\beta(\cosh\mu-1)$，上界逐键取模后用 $\cos\theta\le1$。得到的积分式除以 $\varepsilon$，先令 $\varepsilon\downarrow0$，再令 $\delta\downarrow0$。$F$ 联合凸且有限，$\rho$ 在正场连续，由实场局部矩连续性与统一指数衰减即可。故得 (1)。

## 无界增压纪录上的结论

现在取 $\beta=\beta_\chi$。假设有 $\mu\downarrow0$ 使
$$
 G=g(\mu),\qquad T=G/\mu^3\longrightarrow\infty,\qquad
 g(4\mu)\le C_0 G .
$$
若题设刚度无界，则由[增压等价式](../lee/potential.md)必有这种序列，可在二进点上取 $g(\mu)/\mu^3$ 的纪录，使用 $g$ 在正轴递增。取 $H>0$ 满足 $H M(H)=G$，由 $G\le\beta_\chi(\cosh\mu-1)$ 知 $H\to0$。写
$$
 L=1+\log_+\frac{G}{\mu^2\rho(H)}
   =1+\frac23\log_+\frac{T}{Q(H)} .
$$
仅当 $Q(H)=o(T)$ 时才需下述改进，特别适用于 $Q$ 有界。对整个 $0<h\le H$ 有
$$
 \boxed{\begin{aligned}
 0&\le h[\partial_h^+F(\mu,h)-M(h)]\le C G/L,\\
 0&\le F(\mu,h)-g(\mu)-P(h)
           \le C G\,\frac{1+\log L}{L}.
 \end{aligned}}                                                         \tag{5}
$$
第一式用 (3) 和 $\rho(h)\le\rho(H)$。第二式的下界是纯虚增场单调性。上界先在 $a=H/L$ 处用凸性
$$
 F(\mu,a)-F(\mu,0)\le a\partial_h^+ F(\mu,a)
       \le a M(H)+ C G/L.
$$
$h\le a$ 时已够。再从 $a$ 到 $H$ 积分第一式即可。$F$ 在 $h=0$ 连续可由 $0\le F(\mu,h)-g(\mu)\le h$ 看出。

还有一个对传递净流的限制。将 (4) 第二式限制在 $|u_{ij}|\le s$，右侧至多为
$$
 \frac{\sinh s}{s}\mu^2\rho(h).
$$
若 $L\to\infty$ 且 $s=L-1$，则这个量为 $O(G/L)$。而完整右侧在迭代下极限中至少为 $G$，因为有限体积凸性给 $\mu\partial_\mu F_\Lambda\ge F_\Lambda(\mu,h)-P_\Lambda(h)$，极限下后者不小于 $g(\mu)$。于是至少 $1-O(1/L)$ 的倾斜净流由轴向端点相距超过 $(L-1)/\mu$ 的开路承担。相反，这些长开路对 (4) 第一式的贡献为 $O(G/L)$，由 $\cosh u\le 2u\sinh u/s$、(2) 与右差商上界即可。这些陈述先对每个固定 $\mu,h$ 取自由时间长度再取横截面极限中的上、下极限，最后沿纪录列，常数对所选 $0<h\le H$ 一致。以 $h=H$ 为例，开路总条数的密度与 $G$ 同阶。

这证明若二阶矩体积有界而刚度无界，则在场压强与化学势压强同阶时，超出两者相加的部分仍是低阶，且负担主要净流的开路仅占全部开路的消失比例。还缺排除这类稀少而长的开路的估计。式 (1) 本身不能从二阶矩控制指数尾。
