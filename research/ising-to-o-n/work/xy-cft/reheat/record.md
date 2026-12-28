# 有限温度的普通纪录传到二荷纪录

**研究推导，待复核。** 这里及下页的温度均指零场自由最近邻 XY 的耦合，允许各行在 $[\beta_\chi/2,\beta_\chi]$ 内改变。沿用[有限温度前缀](../../../../particle-vortex-duality/work/mass/drift.md#有限距离需要的估计)的 $G,K,X_r,g_r,b_r,B_\rho$，把该处 $a_r=X_r/r^3$ 改写为 $u_r$，避免与后面的柱命中对数混用。只调用该处 (3)–(5) 和相邻的合格半径估计。

## 纪录传递

对固定 $1<p<2,\ 4-p<\rho<3$，二进 $R$ 满足 $X_s/X_R\le C_0(s/R)^p$ 于全部 $s\le R$ 时，
$$
      g_R\asymp u_R,\qquad B_\rho(R)\lesssim b_R .                 \tag{1}
$$
因此[双向纪录](../winding/record.md)中不含无限臂的两向都能在有限温度前缀使用。反向直接用所引 (3) 替换其 (2) 的证明中的荷比比较即可。

由 $X$ 的假设，删去充分小的固定比例内盒，得某一固定倍处的轴值下界，再由位置单调和轴向对数凸推至所有固定倍，故 $G\asymp u_R$ 于固定倍壳。在二进尺度取 $B_\rho(R)$ 的最大点 $r$，二进与整数最大值可比，$r$ 合格，故 $G\asymp u_r$、$K\asymp b_r^2$ 于其固定倍壳。只须排除 $r/R\to0$。

## 以同一有限远端测试内外两壳

取 $y=(-100R,-100R,-100R)$，写 $D_{uv}=\langle z_0 z_u\bar z_y\bar z_v\rangle/G(y)$。取窄锥
$$
   S_s=\{z:s\le z_1<5s/4,\quad \delta s\le z_2,z_3\le2\delta s\}
$$
及 $v\in S_R$。由[轴差分及一次行列式损失](../../large-charge/conedrop.md#一次行列式损失)，对 $z\in S_r$，
$$
 D_{zv}\ge G(v-z)-G(v)G(y-z)/G(y)\gtrsim (r/R)u_R.                \tag{2}
$$
这里轴差分只用 $G$ 在 $R$ 处固定倍可比、单点预测、转移谱锥。$\delta$ 仅须由这些常数固定。

有 $E\subset S_r$，$|E|\gtrsim r^3$，使 $D_{0z}\gtrsim b_r$ 于 $E$。事实上在 $S_r$ 取相隔固定正比例的两小盒，每对跨盒 $z,w$，由上述有限前缀的 (5) 后所引[合格壳的有限普通桥](../../embedding/association/harmonic-bridge.md)有 $\langle z_0^2\bar z_z\bar z_w\rangle\gtrsim u_r b_r$。由[同号三角式](../../large-charge/collisionlimit.md#两条格点比较)，
$$
  \langle z_0^2\bar z_z\bar z_w\rangle
       \le D_{0z}G(w)+D_{0w}G(z).
$$
故至少有一小盒全满足要求。有限多个小 $r$ 可只取 $z=r e_1$，以 $w=z$ 及 $K(z)$ 一致正下界代替，(2) 仍成立。

在[背景窗二访 (3)](../../switch/window.md)取权 $\mathbf1_E(z)/D_{0z}$。复 Wick 给 $D_{zw}\le G(w-z)+G(w)$，故
$$
 \begin{aligned}
  \left(\sum_{z\in E}D_{zv}\right)^2
     &\le4D_{0v}\sum_{w\in E}\frac{D_{wv}}{D_{0w}}
                                   \sum_{z\in E}D_{zw}\\
     &\lesssim D_{0v}\frac{X_r}{b_r}\sum_{w\in E}D_{wv}.
 \end{aligned}
$$
约去一次和并用 (2)。另一方面，以有限前缀的 (4) 控制 $D_{0v}$ 的分子，$G(y)\asymp u_R$，且 $B_\rho$ 在固定倍可比。得到
$$
     (r/R)u_R b_r/u_r\lesssim D_{0v}
         \lesssim B_\rho(R)\asymp(r/R)^\rho b_r.
$$
因 $u_r/u_R\le C_0(R/r)^{3-p}$，有 $(R/r)^{\rho+p-4}\lesssim1$。最后在合格 $r$ 用固定倍二荷比较即得 (1)。整个证明的最远试验点只取到 $100R$。

## 裂腿的三盒选点

还有一个独立的简化。[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)保留 $k$ 合格、$|u-v|\le k$、$x$ 的外距与 $G_{xz}\asymp G_{xu}$ 的假设，**可删去对无限臂比值的假设**。记该处 $E=u+4ke_1+Q_k$，在 $E$ 取三座两两相距 $\gtrsim k$、各含 $\gtrsim k^3$ 点的小盒。对 $y=u,v$ 分别取 $W_z=C(x+z-2y)$。对任意跨盒 $z,w$，同号三角及合格半径的有限普通桥给
$$
   W_z G(w-y)+W_w G(z-y)\ge G(x-y)C(z+w-2y)
                                 \gtrsim G(x-y) u_k b_k .
$$
故对每个 $y$ 至多一座小盒出现 $W_z<cG(x-y)b_k$ 的点。取剩下的共同一座，在其上完成所引 (5) 的两次平均和 (3) 的共同中间点比较，损失固定倍数。小 $k$ 可用三枚互异点。这也说明任意远的第二端 $x'$ 不须作正则假设。

特别，[小格裂腿 (8)](../column/record.md#小格内的真损失)中只取锚端 $x=w$ 在较大的合格尺度 $t$，另一外端 $v$ 不限距离。(7) 估同点项只用有限温度的[远壳平均](../../non-gaussianity/twoplane/average.md)和反射，始终保留实际远距轴值。因而[两近纪录的损失](../column/pair.md#两尺度的使用)仍成立，其中小比值 $d_t/d_r$ 用于最后的吸收。
