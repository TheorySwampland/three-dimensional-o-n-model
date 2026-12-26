# 把弱侧的冻结短连接留在固定倍盒

研究推导，待复核。三维最近邻零场，任意固定有限 $N\ge2$，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。记平移不变参考态为 $\pi$。取维数 $a=1,2$ 且 $a<N$ 的固定活动块，按 $\pi$ 抽投影半径表 $r$。在盒 $B$ 的冻结自由图上用边强 $\gamma r_i r_j$，单位方向为 $\omega_i$。用
$$
 \begin{gathered}
 G(x)=\pi(s_0^1s_x^1),\qquad X_l=\sum_{x\in Q_l}G(x),\\
 C_{B,\gamma}^r(x,y)=\langle\omega_x\cdot\omega_y\rangle_{B,\gamma}^r,
 \quad K_{B,\gamma}^r(x,y)=r_xr_y C_{B,\gamma}^r(x,y)/a,\quad
 d_{B,\gamma}^r=-\log C_{B,\gamma}^r ,
 \end{gathered}
$$
第一坐标取在活动块内。以下 $s=\beta-\gamma\ge0$。原温度保持 $\beta$，只改变冻结图。没有把参考态的结论用于任意边界。

## 结论

有只依赖 $N,\beta$ 的常数，使 $1\le l\le R/4$ 时
$$
 \boxed{\quad
 0\le \sum_{x\in Q_l}\big(G(x)-\pi K_{Q_R,\gamma}^r(0,x)\big)
             \le C X_l(l/R+s R^{3/2}).
        \quad}                                                       \tag{1}
$$
这里左边的有限盒以固定点为中心。因而若只取全格冻结图，$s l^{3/2}\le1$ 时相对误差至多 $C(s l^{3/2})^{2/5}$。这也从局部二点得到[弱侧三分之二尺度](window.md)的磁化率下界。

对充分大二次幂 $R$，若 $0\le s\le R^{-3/2}$，则有 $q>1,\xi>0$ 使
$$
 \boxed{\quad
        \sup_{|x|_\infty\le R}
           \|d_{Q_{10R},\gamma}^r(0,x)\|_{L^q(\pi)}
                                        \le C R^{1-\xi}.
        \quad}                                                       \tag{2}
$$
从而全格冻结图的轴向指数质量在 $\gamma\uparrow\beta$ 时至多 $C s^{2\xi/3}$。相对于[临界冻结距离](../doubling/critical.md#结论)及[全分量扩展](../resample/determinant.md#结论)，(2) 将 $Q_{R^{256}}$ 改为 $Q_{10R}$，温差门槛从 $R^{-800}$ 改为 $R^{-3/2}$。这里 $\xi$ 仍是小的正数。

## 按原记录只改盒内，最后才删边

先在充分大的偶周期图上工作。以 $\lambda$ 表示真实半径律，$K$ 表示原条件方向律，$Z_\gamma$ 表示**只将 $B$ 内边改到 $\gamma$** 后整张条件图的配分。给定两张支于 $B$ 内的非负窗 $f,g$，用 $S_f=\sum_i f_i r_i\omega_i^1$ 及相同的 $S_g$。将两枚实腿 $S_f,S_g$ 的条件矩作球面配对展开，以 $I_\gamma$ 表示指定开迹全部顶点留在 $B$ 的总权除以 $Z_\gamma$。则逐记录有
$$
                  I_\gamma\le K^r_{B,\gamma}(f,g).                  \tag{3}
$$

说明这项只在活动块上使用的删边。指定从第一枚腿走到第二枚的步列，可重复顶点或物理边。沿迹的每个接合都是第一色。每条边的有序副本选择数消去原阶乘与剩余阶乘之比。设点 $i$ 处迹上有 $u_i$ 个接合，迹外有 $m_i$ 个接合。与只保留迹外的球面矩比较，该处多乘
$$
 \frac{1}{2^{u_i}(a/2+m_i)_{u_i}}
       =\frac{\mathbb E t_i^{m_i}}{2^{u_i}(a/2)_{u_i}},\qquad
            t_i\sim\operatorname{Beta}(a/2,u_i),
$$
下标为上升阶乘，$u_i=0$ 时 $t_i=1$。于是除了迹本身的权，剩余因子是把每条边强乘 $\sqrt{t_i t_j}$ 后的真空配分除以原配分，再按独立 $t_i$ 平均。这个比值对原图任一边强不增，因为对数导数是削弱图上的点积均值乘一个至多一的数，减去原图点积均值。这里符号用 Griffiths，圆周用 Ginibre。删去 $B$ 内边之外的所有边不动迹本身，故得 (3)。

在原温度，$\lambda I_\beta$ 正是**真实球面图**中第一色普通开迹留盒的质量。确实给定半径时两块配分分母在撤去条件后消掉。若在一点活动块及正交补各有 $m,n$ 个接合，半径积分给
$(a/2)_m((N-a)/2)_n/(N/2)_{m+n}$，恰好接回原球面矩。标记迹的配对不变。于是可以用[真实普通开迹的触面反射 (6)](../../../ising-to-o-n/work/continuity/real-wick.md#反射图和二阶球谐)估计 $K(S_f S_g)-I_\beta$ 的平均。第一色与标量质量均相差固定因子 $N$。对立方盒逐面取并，在周期图每面附加对径的另一镜面即可。

## 留盒分子的比较

假设 $S_f,S_g$ 在真实原图上有一致的二阶矩上界，因[单实轴矩界](../resample/mass.md#无磁化发散点)也有一致四阶矩。记 $V=|B|$。取 $0<\epsilon\le1/2$，$s/\epsilon$ 充分小，令
$$
      p=1-\epsilon,\qquad
      b=\beta(\beta/\gamma)^{p/\epsilon},\qquad
      D_\epsilon=\left(\frac{Z_\gamma}{Z_\beta}\right)^{p/\epsilon}
                               \frac{Z_b}{Z_\beta}.
$$
每一项 Taylor 权在改变的边强上是非负系数乘幂，$\gamma^p b^\epsilon=\beta$。故
$$
  I_\beta\le I_\gamma^p(D_\epsilon I_b)^\epsilon,\qquad
      \lambda[D_\epsilon I_b]\le C\exp\{C V(s/\epsilon)^2\}.         \tag{4}
$$
第二式记 $U$ 为活动块在 $B$ 内的普通点积和。因 $I_b$ 至多为全图两窗值，
$$
     D_\epsilon I_b\le
     (K e^{-sU})^{p/\epsilon} K\!\left(|S_f S_g|e^{(b-\beta)U}\right).
$$
把指数中的 $U$ 都减去 $KU$，费用至多 $C V(s/\epsilon)^2$，因为
$|b-\beta-p s/\epsilon|\le C(s/\epsilon)^2$。第一因子用条件 Jensen 把 $p/\epsilon\ge1$ 移进指数。对两份条件角分别读这两个因子，再用 Cauchy、四阶矩和[符号](noise.md)或[圆周](exponential.md)的条件中心化指数矩，得到 (4)。不需要对留盒开迹的长度作上界。

若 $s\sqrt V$ 足够小，取 $\epsilon=C_0s\sqrt V$，其中 $C_0$ 充分大。在 (4) 后对长度表再用 Hölder，得
$$
               \lambda I_\beta\le
                       (\lambda I_\gamma)^{1-\epsilon} C^\epsilon .
$$
在 $x\ge0$ 上 $C^\epsilon x^{1-\epsilon}-x\le C'\epsilon$，所以
$$
       \lambda K^r_{B,\gamma}(f,g)
                          \ge \lambda I_\beta-C s\sqrt V .           \tag{5}
$$
$s=0$ 直接用 (3)。$s\sqrt V$ 离零时扩大常数即可。特别，(5) 的改温误差只付盒体积的平方根。

## 求盒和

先取 $B=Q_R$，取相同两窗为 $Q_{2l}$ 指示除以 $\sqrt{l^3 X_l}$。由[滑动红外及交矩控制](../doubling/critical.md#每个尺度区间保留一定比例的尺度)，两窗均有一致二阶矩上界。六个镜像损失的和在周期趋于全格后至多
$$
            C\frac{l^3}{X_l}\frac{X_R}{R^3}\le C l/R .
$$
这里用 $G(x)\le C X_R/R^3$ 于 $|x|_\infty\ge R$ 及 $X_R/X_l\le C(R/l)^2$。前者也可用[轴与盒的平均比较](../response/ratio.md)。在 (5) 送周期至无穷即得
$$
 \sum_{u,v\in Q_{2l}}
      \big(G(u-v)-\pi K_{Q_R,\gamma}^r(u,v)\big)
            \le C l^3 X_l(l/R+s R^{3/2}).                           \tag{6}
$$
每个差非负，由[原温度全格自由核识别](../resample/mass.md#无磁化发散点)及冻结图增耦合。固定 $x\in Q_l$，对 $u\in Q_l$，$Q_R\subset u+Q_{R+l}$。故 (6) 中 $v=u+x$ 的差按平移及自由增图至少为 $G(x)-\pi K_{Q_{R+l},\gamma}^r(0,x)$。对 $u,x$ 求和，得 (1) 中半径为 $R+l$ 的版本。换回 $R$ 并在 $l$ 与 $R$ 可比时用平凡界即得 (1)。全格推论取 $R$ 与 $(l/s)^{2/5}$ 可比，在 $s l^{3/2}$ 离零时仍用平凡界。

## 多尺度同时失败

在[可用尺度](../doubling/critical.md#每个尺度区间保留一定比例的尺度)中任取 $n$ 个互异的二进 $l\in[R^{1/4},R]$。每个 $l$ 有一对确定中心，位置在 $Q_{6R}$，只沿一根轴相隔至多 $l$。取该文 (4) 的两窗，在相应半径 $2^{-10}l$ 小盒上用指标除以 $\sqrt{l^3 X_l}$。固定 $B=Q_{10R}$。称一档成功若两小盒之间有一对点使 $d^r_{B,\gamma}\le4\log R$。则
$$
                    \pi(\text{全部失败})\le C e^{-c n} .             \tag{7}
$$

只取较小的一半尺度，取整向上。仍先在足够大的偶周期。它们在原温度的全图条件两窗值之和低于 $c_1 n$ 的概率至多 $C e^{-c n}$。这里 $c_1>0$ 足够小，使用[全分量条件二次式](../resample/determinant.md#结论)，子信息就是周期的半径表。各窗交矩均值有正下界，跨档交矩至多 $C\sqrt{l/L}$，逐项开方后行和仍有界。有限个矩在给定 $R$ 后由周期极限保证。

每一档原温度全图值减 $I_\beta$ 的平均仍按镜像估为 $C l/R$。较小一半的这些误差之和在周期极限上至多 $C 2^{-n/2}$，因为略去了最大的 $\lfloor n/2\rfloor$ 档。用 Markov，除 $C e^{-c n}$ 的概率以外，所留 $I_\beta$ 之和至少为 $c_1 n/2$。用 (4) 的 $\epsilon=1/2$，有
$$
       \left(\sum I_\beta\right)^2
               \le \left(\sum K^r_{B,\gamma}(f,g)\right)
                        \left(\sum D_{1/2} I_b\right),\qquad
            \lambda\sum D_{1/2}I_b\le C n ,
$$
因 $s^2|B|$ 有界。故第一括号小于 $c_2 n e^{-c_3 n}$ 的概率至多 $C e^{-c_3 n}$，其中 $c_3>0$ 可减小至小于 $\log 2$。第一括号只读 $B$ 内的半径且连续，因此同一严格下尾界传到 $\pi$。全部失败时每一项至多 $C R^{-4}l^3/X_l\le C R^{-2}$，又 $n\le1+\log_2 R$，故推出 (7)。

以 (7) 代替[临界有限截断](../doubling/critical.md#有限截断与逐级合并)中的联合下尾，其余步骤不变。具体地，全部支路的位置在 $Q_{6R}$，在同一份 $Q_{10R}$ 的距离中可用三角不等式。成功节点在二进网格接到所选短路，失败节点平分。每条确定支路上 $m$ 次失败给出 Cauchy 因子 $C e^{-c m/2}$。按[二进格网合并](../doubling/ceiling.md#一段路的两个上界)，取小 $\eta>0$ 再取足够大 $q$，每个可用节点的带权总系数至多 $2^\eta e^{-c/2}+B_q(\eta)<1$，其中拆成三个轴段时把该页系数的四换为十二。不可用节点只平分。各支路至少越过 $c_0\log R$ 个可用尺度，停下时以单点半径的对数矩支付短格路，得到 (2)。[轴向极限](../doubling/ceiling.md#轴向极限)再用不超过 $s^{-2/3}$ 的最大二次幂即得所述上界。

(1) 控制一个中心的盒和，(2) 控制固定盒内的对数距离。都不把在 $\beta$ 抽到的记录换成在 $\gamma$ 抽到的记录。
