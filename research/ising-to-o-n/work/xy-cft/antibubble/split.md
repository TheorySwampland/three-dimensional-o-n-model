# 一张层上同号二点与实际同点值的双向比较

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。沿用[外场净荷](../pressure/net.md)的整层情形，取仅依赖高度的同向场，在一张格层上读标签，齐次场时也可在全格读。分别记维数为 $k=2,3$。用 $g_r=a_r^2$ 表零场全格复二点的轴值，$b_r$ 表零场二荷二点轴值的平方根，$d_r=b_r/g_r$。场端合成共同自由点 $\star$，以 $C$ 表增广图上的磁矩。设
$$
 m=C(x-\star),\quad U=C(2x-2\star),\quad
 H(x,y)=C(x+y-2\star),\quad B(x,y)=C(2x-y-\star).
$$
全层磁化 $0<m\le\epsilon_0 a_s$，$\epsilon_0$ 是充分小常数。则对 $1\le r=|x-y|_\infty\le s$，
$$
 \boxed{\qquad B(x,y)\asymp m b_r,\qquad
                H(x,y)\asymp U/d_r .\qquad}                         \tag{1}
$$
常数与场、$r,s$ 及 $U/(m^2d_s)$ 无关。尤其两式都不需假设正场达到自然强度。下界中的 $U$ 是实际磁矩，此处未得 $U\gtrsim m^2d_s$。

## 先保留实际同点值

$B$ 的上界来自[同一尺度输入 (2)](../pressure/net.md#同一尺度的输入)。取 $y'=2x-y$，由同号三角及镜面对称，
$$
    c b_r g_r m\le C(2x-y-y')m
             \le 2 B(x,y) C(x-y)\lesssim B(x,y)g_r.
$$
首步撤场后用[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)。$H$ 的上界来自[裂腿的局部比较 (4)](../amplitude/split.md#一个局部比较)，整层时同样可用，见[同一尺度输入 (2)](../pressure/net.md#同一尺度的输入)。有界距离的各向比较均可用[局部换位](../../embedding/energy.md#有界电荷的局部换位)。

令 $\rho=U/m^2\lesssim d_s$，这里用[弱磁化层的同点界](../amplitude/planar.md)。[外场净荷 (1)](../pressure/net.md)在这里有加强。若局部表 $P$ 含 $j$ 个普通中心和 $n$ 个二荷中心，互距在 $[c r,r]$，净荷 $a\ge1$，则
$$
         C(P-a\star)\lesssim_{j,n,c}
            (m/a_r)^a(\rho/d_r)^{a-1}a_r^j b_r^n.                 \tag{2}
$$
事实上该证明中消去负二荷时只用局部中性矩，不必修改。到[共同负源](../pressure/net.md#在同号比较中同时使用全部负腿)处取 $\eta=\rho/d_r$，它有统一上界。只含两枚 $\star$ 的二点系数在同点恰为 $\rho/2$，异点至多 $C\eta$，后者刚由局部比较得到。含局部负腿的项在权 $\eta$ 之前，同点至多 $C d_r$、异点至多常数，故改权后分别至多 $C\rho,C\eta$。单点系数至少一。按该文的树逐枚加入，原处的 $d_s$ 可全部换成 $\rho$，得到 (2)。

## 一枚代表点检出整块损失

用[两端取全纵场的实色横向路](../arm/pairing.md) $\mu=\mu_{hh,h}$，记 $T_z$ 为实际时间，$q=1-T$，$G^q$ 为带余振幅的复二点，$G$ 为原复二点。取层内或体内的 $l$ 尺度方块 $Q$，$l\le s$，$D=\sum_{z\in Q}T_z$。由 (2) 及[奇数枚切口](../pressure/visit.md#用奇数枚切口)，
$$
       \int D\,d\mu=2U|Q|,\qquad
       \int D^2\,d\mu\lesssim |Q|^2 U b_l .                         \tag{3}
$$
具体地，三个互距同阶于 $l$ 的时间乘积积分由三枚交替二荷的 (2) 至多 $C U b_l^2$，按所引细分递推合并相近时间得到 $\int D^3\,d\mu\lesssim |Q|^3 U b_l^2$，再与一次矩插值。底层直接用 $D\le|Q|$。涉及整层的实路积分先在有限场自由穷竭上取上极限，下界取下极限；再允许整层硬场极限。每次递推只涉及固定方块。以下相同。

若 $z$ 距 $x$ 为 $t=1\vee|x-z|_\infty\le c_0 r$，则
$$
 \begin{aligned}
    0\le\int [G(x,y)-G^q(x,y)]\,d\mu&\le 2H(x,y),\\
          \int T_z G^q(x,y)\,d\mu&\lesssim U g_r\,d_r/d_t .
 \end{aligned}                                                       \tag{4}
$$
首式是[旋转恒等式](../pressure/fractional.md#一对位置的损失)。次式按[保留被选格点](../pressure/marked.md#保留被选格点)至多 $2C(2z+x-y-2\star)$。用[不同裂距的共同负源](../pressure/visit.md#在小窗保留原半径的荷比)
$$
     Z_\omega=z_\star/m+(\rho/d_r)z_y/g_r,\qquad
     c(S)=\langle z^S\bar Z_\omega^{\,|S|}\rangle/|S|!.
$$
则 $c(z)\ge1$、$c(z,z)\lesssim\rho$。另有 $c(z,x)\lesssim\rho/d_t$，因为仅含两枚 $\star$ 时用 $H$ 的局部上界，含 $y$ 时按所引裂距比较，未乘权的界为 $C d_r/d_t$。于是 $c(z,z,x)\le c(z,z)c(z,x)/c(z)\lesssim \rho^2/d_t$，只留 $2\star+y$ 即得次式。

取 $Q$ 以 $x$ 为中心，半径 $l=\lfloor\delta r\rfloor$，先取固定充分小的 $\delta$，再取 $r$ 充分大。由撤场 $G(x,y)\ge c_*g_r$。在 $G^q(x,y)\ge c_*g_r/2$ 上用 (4) 次式，对 $z$ 求和至多
$$
    \int D\mathbf1_{\{G^q(x,y)\ge c_*g_r/2\}}\,d\mu
          \lesssim |Q| U \delta^\alpha,\qquad 0<\alpha<D_2-2\Delta .
$$
可使上界至多 $|Q|U$。其余路径的质量由 (4) 首式至多 $C H(x,y)/g_r$。故 (3) 和 Cauchy 给
$$
          |Q|^2 U^2\lesssim |Q|^2 U b_l\,H(x,y)/g_r.
$$
因 $b_l\asymp_\delta b_r$，得 (1) 的余下方向。

## 场端一条开迹的时间

在[一条与三条开迹的比较](../conductance/contrast.md)中取 $g=\star$、背景 $P=x-\star$，两份物理荷为 $2P,-P$，用 $E_1$ 读净量一的唯一和方向开迹。则对同层或齐次场中的上述位置，
$$
         E_1 T_{1,y}=\frac{B(x,y)H(x,y)}{2Um}\asymp g_r.          \tag{5}
$$
这是[带背景一访](../separated/erasure.md#有向二点核的微分)和 (1)。取环带 $A_r=\{i:r/2<|x-i|_\infty\le r\}$，限于所选层或全格。$D_r=\sum_{i\in A_r}T_{1,i}$ 满足
$$
         E_1 D_r\asymp r^k g_r,\qquad E_1 D_r^2\lesssim (r^k g_r)^2.
                                                                    \tag{6}
$$
确实[背景两访](../../switch/background.md#定理)用 $K_{uv}=C(P+u-v)/m$，对 $i,j\in A_r$ 有
$$
 \begin{aligned}
 E_1(T_{1,i}T_{1,j})
 &\le 2(K_{xi}K_{ij}K_{j\star}+K_{xj}K_{ji}K_{i\star})/K_{x\star}\\
 &\lesssim g_r[G_\infty(i,j)+g_r].
 \end{aligned}
$$
第一步丢掉时间只保留访问事件。第二步用 (1) 及普通 Wick 得 $K_{ij}\lesssim G_\infty(i,j)+g_r$。因 $2\Delta<k$，求和得 (6)。从而 $D_r\ge c r^k g_r$ 有一致正概率。此处只处理净量一的开迹，尚未从中取得净量三与一的严格时间差或净量四的下尾。
