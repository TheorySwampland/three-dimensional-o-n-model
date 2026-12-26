# 任意分量真桥在远处大盒的到达概率和全部正矩

研究推导，待复核。三维最近邻零场铁磁球面，在 $\beta_*$ 先取该温度的偶周期热力学极限，固定 $N\ge3$。用[真桥小盒占时](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)的归一化和几何。取 $z=X+\mathrm iY$，
$$
       G(x,y)=\langle z_x\bar z_y\rangle,\quad
       g_R=G(0,R e_1),\quad
       b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle,\qquad
       m_R=R^3 b_R .
$$
固定 $3/2<\rho<3$。合格的二进 $R$ 指 $b_l\le C_0(R/l)^\rho b_R$ 于 $1\le l\le R$，记录常数统一。取合格的 $s,t\le R$，$|x-x'|_\infty\asymp s$，$D$ 为边长与 $t$ 同阶的立方盒，盒中每点到两个外端 $x,x'$ 的距离均与 $R$ 同阶。允许两端重合，此时取 $g_s=b_s=1$，免去 $s$ 的条件。

## 与外距同阶的盒

按总质量归一，取 $x\to x'$ 的真实普通桥。$T_D$ 为桥在 $D$ 的实际时间，$L_D$ 为全部访问次数，$V_D$ 为不同访问点数。若 $t\asymp R$，则
$$
 \boxed{\quad
    \Pr\{\text{桥访问 }D\}\asymp
    \Pr\{c m_R\le T_D\le V_D\le L_D\le C m_R\}
                      \asymp b_R/b_s .
    \quad}                                                         \tag{1}
$$
对 $Z_D=T_D,V_D,L_D$ 中任一项及任意固定实数 $k>0$，
$$
 \boxed{\quad
     \mathbb E Z_D^k\asymp_k (b_R/b_s)m_R^k,\qquad
     \mathbb E(1-e^{-\lambda Z_D})
               \asymp (b_R/b_s)\min\{1,\lambda m_R\}\quad(\lambda>0).
       \quad}                                                       \tag{2}
$$
还可把 $L_D$ 换成至少一个端点在 $D$ 中的无向边的实际步数之和，因每次到达都有一次入步和一次出步。上述桥概率的上下界按热力学下极限和上极限分别理解。常数只读模型和几何、纪录参数，矩比较另读阶数。

这里没有 Wick 假设，也不要求 $s/R$ 有正下界。与[双臂放大下的二访结论](../../../ising-to-o-n/work/non-gaussianity/frame/saturation.md#小盒的结论)相比，使用了观测盒边长与外距同阶的限制。对更小盒的差距见末段。

## 用两端合成的无迹张量反射

先不限制 $t/R$。有
$$
             \Pr\{\text{桥访问 }D\}\lesssim b_R/b_s .               \tag{3}
$$
若 $s\gtrsim R$，由[合格半径固定倍率比较](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#二荷纪录处的普通轴值)，用一即可。否则将 $s/R$ 上限按外距的下界常数选得充分小。$D$ 与 $x$ 在某个坐标方向相隔至少 $cR$，过这个间隙中部取格点镜面 $S$。$x,x'$ 在同一侧，二者到 $S$ 的距离均与 $R$ 同阶。若在周期图上，连同对置整面一起取，任何到达 $D$ 的格路都碰到这两个面之一。

记 $\vartheta$ 为反射。由[实场标记路的无迹张量触面式 (4)](../../../ising-to-o-n/work/continuity/real-wick.md#反射图和二阶球谐)，
$$
    \big[G(x,x')\Pr_{xx'}(\text{触面})\big]^2
          \lesssim_N
           \langle z_x z_{x'}\bar z_{\vartheta x}\bar z_{\vartheta x'}\rangle .
$$
确实无迹对称张量 $D(x,x')$ 在旋转下张成相应表示，反射两侧的内积期望与所列复分量只差常数。直接用四阶矩的三个正交缩并也可见，内部自配一项两边均消失，交叉两项在复矩各乘四，在内积各乘无迹对称空间的维数。复二点和点积归一也只差固定系数。

两团的距离均为 $R$ 阶，两团内部间距相同，按[两团指定磁腿 (1)](../../../ising-to-o-n/work/non-gaussianity/onset/pin.md#结论)上界，右侧至多为 $C b_R^2(g_s/b_s)^2$；合点时只用 $C b_R^2$。又 $G(x,x')\asymp g_s$，合点时为固定正常数。除掉桥质量即得 (3)。在这里不能只用普通二点的反射，亦不能将两枚不同端点直接合成一枚双荷。

## 在到达事件上比较占时

写 $\delta=b_R^2/(b_s b_t)$，$q=b_R/b_s$。由[指定真桥小盒矩 (1)](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)及[首次到达赋权](arrival.md)，对 $Y=Z_D/m_t$，
$$
           \mathbb E Y\asymp\delta,\qquad
           \mathbb E Y^k\lesssim_k\delta\quad(k\ge1),\qquad
                        \Pr(Y>0)\lesssim q .                        \tag{4}
$$
$t\asymp R$ 时 $\delta\asymp q$ 且 $m_t\asymp m_R$。把 $T_D/m_R$ 的一次矩限到不小于 $c$ 处，损失至多 $C c q$。再去掉 $L_D/m_R>K$，以其二次矩控制到 $Cq/K$。先选小 $c$、大 $K$ 即得 (1)。在 (1) 上取下界，上界分别用 (4)、带到达事件的 Hölder 和 $1-e^{-a}\le\min(1,a)$，得到 (2)。

若 $t/R$ 可趋零，仍有
$$
 \boxed{\begin{aligned}
   \mathbb E Y^k&\gtrsim_k \delta (b_R/b_t)^{k-1}
                                  &&(k\ge1),\\
   \mathbb E (1-e^{-\lambda Z_D})
       &\gtrsim\delta\min(1,\lambda m_t),&
   \mathbb E (1-e^{-\lambda Z_D})
       &\lesssim\min\{q,\delta\lambda m_t\}.
 \end{aligned}}                                                     \tag{5}
$$
第一行由 (4) 在到达事件上用 Jensen。第二行下界先去掉 $Y>K$，取 $K$ 为充分大常数，余下一次矩仍至少 $c\delta$。这一步不要求二访下界。若要在 $k>1$ 时对更小盒得到与 (4) 同量级的下界，仍需提高到达概率的上估精度或从一访律读出后续占时。
