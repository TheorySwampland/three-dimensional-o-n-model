# 从逐点删去得到扩散尺度的热浴检验

[生长截面](growing-cut.md)按逐点增加控制球面梯度。这里改从外面逐点删去，并把整段记录合为**一个确定的局部函数**。这次控制的是每点速率一的热浴能量，不要求自旋空间可微。适用于最近邻球面模型、Ising 以及一般最近邻 Gibbs 规格。

## 记录判别

取 $Q_l=[-l,l]^3$，两律 $P,Q$ 在 $Q_{2l}$ 服从相同规格，范围可以大于 $Q_{2l}$。给两律等权，写 $\lambda=(P+Q)/2$，以 $\xi=\pm1$ 区分来源，取
$$
    r_S=\mathbb E[\xi\mid s_S],\qquad
    V(S)=\mathbb E r_S^2,\qquad V_l=V(Q_l).
$$
若采用两个不同大小的有限域，只需在含 $Q_{2l+1}$ 的共同区域内取这些边缘。记
$$
     \mathcal E_\lambda(F)=
       \sum_x\mathbb E_\lambda\operatorname{Var}_\lambda(F\mid s_{x^c}).
$$
只需在 $F$ 支撑内求和。对于定义在一个环带上的测试，也可只在该环带的边缘律下取条件方差，下面另说明这种版本。

**定理。** 对每个充分大的 $l$ 存在一个 $[-1,1]$ 值的实函数 $F_l$，只读 $Q_{2l}\setminus Q_{l-1}$，使得
$$
 \boxed{\begin{aligned}
        \lambda F_l&=0,\qquad
           \mathbb E_\lambda[F_l\mid s_{Q_l}]=r_{Q_l},\\
        V_l&\le\lambda F_l^2\le V_{2l},\qquad
        l^2\mathcal E_\lambda(F_l)\le C(V_{2l}-V_l).
 \end{aligned}}                                                       \tag{1}
$$
常数是绝对常数。若两律都在同一内部对称群下不变，可取 $F_l$ 具有该不变性。对球面模型可取光滑函数。

从 $Q_{2l}$ 开始，把每个有已删邻点的未删点按速率一删去，盒外一开始已删。令 $\tau$ 为首次删去 $Q_{l+1}$ 中一点的时刻，$\sigma=\tau\wedge T$，$T=l/100$。记 $S_t$ 为尚未删的部分，整个删点过程与自旋独立。则 $Q_l\subset S_\sigma$，而在 $t<\sigma$ 的每个内边界点 $v$ 均有速率一。对充分大的 $l$ 有 $\Pr(\tau\le T)<1/2$。确实，需要从最外壳起一条至少有 $l-1$ 个互异点的路，按顺序有时钟触发。对其前 $l-1$ 个点取并集上界，概率至多为
$|Q_{2l}|\,6^{l-1}T^{l-1}/(l-1)!$。

以 $\mathbb E_c$ 记对时钟取平均，$M=\mathbb E_c\sigma\ge T/2$。置
$$
                    F_l=\frac1M\mathbb E_c\int_0^\sigma r_{S_t}\,dt .
$$
$r_S$ 仅依赖 $S$ 的内边界，因为给定内边界后其余内点在两律中的条件核相同。支撑以及 (1) 的前三个结论由此、塔性质和 Jensen 得到。

令 $D_v$ 是从函数中减去在 $\lambda$ 下给定 $v$ 外全部自旋后的条件均值。若 $v$ 不在内边界 $\partial^- S$，则 $D_v r_S=0$。若 $v\in\partial^-S$，则
$$
       \|D_v r_S\|_2^2
          \le\|r_S-r_{S-v}\|_2^2=V(S)-V(S-v).
$$
每个点在内边界上停留的平均时间至多为一，因为从首次成为边界点起只须等它下一次时钟触发，且在删除前仍是边界点。故对每个 $v$，在时钟和时间上作 Cauchy 有
$$
 \begin{aligned}
 M^2\|D_v F_l\|_2^2
   &\le\left(\mathbb E_c\int_0^\sigma\mathbf1_{v\in\partial^- S_t}\,dt\right)
              \mathbb E_c\int_0^\sigma\|D_v r_{S_t}\|_2^2\,dt\\
   &\le\mathbb E_c\int_0^\sigma\mathbf1_{v\in\partial^- S_t}
                           [V(S_t)-V(S_t-v)]\,dt .
 \end{aligned}
$$
求和得到 $V_{2l}-\mathbb E_c V(S_\sigma)\le V_{2l}-V_l$，因为被积和即 $-V$ 的跳跃生成元。由 $M\ge l/200$ 得 (1)。若只在环带上取条件方差，则各个 $r_{S_t-v}$ 仍只读该环带，因为在停止前 $Q_{l+1}$ 尚完整。因此同一投影估计仍成立。

## 两种直接应用

对全体 Gibbs 态唯一性，令 $P,Q$ 为任意两份整格 Gibbs 态。若在某个有限内窗上总变差至少为 $\delta>0$，则从某个半径起 $V_l\ge\delta^2$。令 $\gamma_\lambda(l)$ 为所有只读 $Q_{2l}\setminus Q_{l-1}$ 的有界非恒定函数的 $\mathcal E_\lambda(F)/\operatorname{Var}_\lambda F$ 的下确界。也可以只取环带上的热浴，或把测试限于 (1) 允许的共同对称类。则按二进尺度求和，
$$
              \boxed{\qquad
               \sum_l l^2\gamma_\lambda(l)\le C/\delta^2 .
               \qquad}                                               \tag{2}
$$
特别地，若对每对态的等权混合在充分大二进半径有 $\gamma_\lambda(l)\ge c_\lambda/(l^2\log l)$，则 Gibbs 态唯一。这里不要求每个局部扰动的谱隙，也不要求内外任意固定自旋下的谱隙。

对普通自由盒固定原点，取 $P$ 为 $[-L,L]^3$ 的自由律，$Q$ 沿一个预定正坐标方向延长一层。假设同温平移不变 Gibbs 态唯一，则足够证明
$$
              \sum_{l=2^j\le L/4} l^2\gamma_\lambda(l)\to\infty        \tag{3}
$$
这里把求和下端固定在一充分大的常数，允许仅用整体正交不变测试。否则若某一固定内窗总变差不消失，在该列的子列上应用 (2)，从该窗半径起的和一致有界。更小的有限项也一致有界，只需用两个相邻点的点积作试验，由有限能量其方差有固定正下界。故 (3) 给两个自由盒在所有固定窗同律的极限。由[两种反射](growing-cut.md#两个充分条件)即得结论。

## 参考律一侧的平方根

不用混合律也有一个版本。令 $P_{Q_{2l}}\ll Q_{Q_{2l}}$，写
$$
   L_S=dP_S/dQ_S,\qquad H(S)=D(P_S\Vert Q_S),\qquad
   d_l=H(Q_{2l})-H(Q_l),
$$
假设两个相对熵有限。按同一过程置
$$
                 G_l=\frac1M\mathbb E_c\int_0^\sigma\sqrt{L_{S_t}}\,dt.
$$
则
$$
  \boxed{\begin{gathered}
      l^2\mathcal E_Q(G_l)\le C d_l,\qquad
      e^{-d_l}\le Q(G_l^2)\le1,\\
      Q(G_l)\le Q(\sqrt{L_{Q_l}}),\qquad
          Q(G_l\sqrt{L_{Q_l}})\ge e^{-d_l/2}.
  \end{gathered}}                                                     \tag{4}
$$
为证能量界，给定 $s_{S-v}$ 后记两份 $s_v$ 条件律为 $p,q$，用 $\operatorname{Aff}(p,q)=\int\sqrt{dp\,dq}$。则
$$
  \begin{aligned}
   \mathbb E_Q\operatorname{Var}(\sqrt{L_S}\mid s_{S-v})
     &=\mathbb E_{P_{S-v}}[1-\operatorname{Aff}(p,q)^2]\\
     &\le\mathbb E_{P_{S-v}}D(p\Vert q)=H(S)-H(S-v).
  \end{aligned}
$$
用 $-2\log\operatorname{Aff}(p,q)\le D(p\Vert q)$ 和 $1-u\le-\log u$。若只在环带上读热浴，把 $\sqrt{L_S}$ 投影到 $S-v$ 时的条件均值也只依赖环带。确实它是 $\sqrt{L_{S-v}}\operatorname{Aff}(p,q)$，而 $p,q$ 只读 $v$ 的已读邻点以及从未读区域有边可达的已读点，均在环带内。其余求和同上。对 $\sqrt{L_{S_t}}$ 与 $\sqrt{L_{Q_l}}$ 的内积使用条件亲和度和 Jensen 得下界 $e^{-d_l/2}$，其余各项直接由平方根的凹性及 Cauchy 得到。

若 $\|P_{Q_l}-Q_{Q_l}\|_{\rm TV}\ge\delta>0$，则 $Q(\sqrt{L_{Q_l}})^2\le1-\delta^2$。因此在 $d_l\le\delta^2$ 时，
$\operatorname{Cov}_Q(G_l,\sqrt{L_{Q_l}})\ge\delta^2/2$。特别是
$$
            \min\{1,l^2\gamma_Q(l)\}\le C_\delta d_l .                 \tag{5}
$$
右侧付出的是相对熵增量，其和不再自动有界。

## 临界参考态的慢模

取三维最近邻单位球面模型 $N\ge2$，$Q$ 为[体磁化起点的周期纯态](boundary.md)。以下 $\gamma_Q(l)$ 允许全部有界实测试。沿 $l=2^j$，有
$$
         \sum_{j=j_0}^{n-1}\log(1+c\, 2^{2j}\gamma_Q(2^j))
                              \le C+ C n .                            \tag{6}
$$
事实上取 $|x|_\infty=2^n+1$ 使点积二点至少为 $c_\beta 2^{-2n}$，见[逐壳割的应用](growing-cut.md#临界二点排除过强的壳估计)。把 (1) 的 $r_S$ 换成 $Q(s_x^1\mid s_S)$，$V(S)$ 为其均方。$x$ 不在所用的任何盒内，故给定 $S$ 时只读内边界，全部删点估计照旧成立。由此 $V_{2l}\ge(1+c l^2\gamma_Q(l))V_l$。初值至少为 $c_\beta^2 2^{-4n}/N$，终值至多为一，得到 (6)。特别地在一组正下密度的二进尺度上有 $\gamma_Q(l)\le C' l^{-2}$。这里得到慢模的支撑在环带内，结论不要求把无穷系统的谱隙定义成有限盒条件谱隙的极限。
