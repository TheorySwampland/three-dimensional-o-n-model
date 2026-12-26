# 空板内任意实磁源的代价至多为对数

**研究推导，待复核。** 取[原 GG 格权](../lattice/maxwell.md#有限环面和方向)。先取齐次配平点，格距 $\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$，$c=g_N^2/(4\pi^2)$。在每层先取共同容许偶周期的局部极限。用对偶边记真面 $\mathfrak f=*F/g_N$，$P$ 为闭面投影，$U_q=-DGq/\sqrt c$，$\partial X=q$ 为净流出号。沿用[带实源的相对配分](../guard/charge.md#正实源的相对界)，
$$
 \begin{aligned}
       H_q&=e^{\langle q,Gq\rangle/(2c)}z(q),\\
       W_q(v)&=H_q e^{-\|Pv\|_2^2/2}
                            \mathbb E_q e^{(v,\mathfrak f-U_q)} .
 \end{aligned}
$$
$G$ 在环面为去常量的逆，热力学极限后为全格逆。以下全是原权的正实倾斜，不给扣除 Coulomb 后的点场加反射正性。记 $\Delta=\Delta_1=0.0968\ldots$ 为[单位荷指数](../lattice/index.md#级数)。

## 结论

取 $k$ 枚平衡单位荷，$a=k\Delta$，固定 $0<h\le1$。以一坐标作时间。以下任一条件足够。

* $2a<1$，各点物理互距至少 $h$。实源 $v$ 有限支撑、闭，全部在同一张不含荷的时间板内，与两边最近的荷各有至少 $h$ 的法向余量。允许一边无荷。此项包括两点和四点，允许同侧各点时间相等。
* $k$ 任意固定，各点的时间投影两两相距至少 $h$。实源 $v$ 有限支撑、闭，离每个点时刻的法向余量至少 $h$，可同时放在多张空板内。

第一种情形为简便将点表限制在固定有界物理盒，第二种也可作相同限制。有
$$
           \boxed{\qquad
               W_q(v)\le C_k\,\epsilon^{a}h^{-2a}.
             \qquad}                                               \tag{1}
$$
第一种情形对充分细的原格可同时取所有 $h$，第二种情形先给定 $h$，再取 $N$ 充分大，门槛可依赖 $h$。常数允许依赖模型与点表的公共有界盒，**不依赖源的幅度、支撑大小和格距**。特别可对允许支撑的全部实闭源同时取上确界。第一种情形只用[反射表比较](../guard/plate.md#反射配分的输入)及位形一致的上界，故也适用于有相同输入的有界齐次实质量段。

在紧盒内由[单极双边界](../convex/upper.md#结论)及[短回路比较](../bound/chess.md#从八胞回到全格)，给定互距至少 $h$ 时 $H_q\ge c_k\epsilon^a h^{C_k}$。确实至物理长度 $h/10$ 的短路只需逐点主项加有界交叉误差，余下至固定盒径至多付 $C_k(1+\log(1/h))$。故取上述实源空间 $\mathcal W$，
$$
    \sup_{v\in\mathcal W}\log\frac{W_q(v)}{H_q}
                       \le C_k(1+\log(1/h)).                        \tag{2}
$$
当点间距离另有固定正下界，右侧可取 $2a\log(1/h)+C$。把 (2) 代入[相对亏量的上切抛物线](../guard/charge.md#正实源的相对界)即得，$A(v)=\|Pv\|_2^2-\mathbb E_0(v,\mathfrak f)^2$ 时
$$
   -C_k\sqrt{(1+\log(1/h))A(v)}-\tfrac12 A(v)
       \ \le\ \log\frac{W_q(v)}{H_q}
       \ \le\ C_k\sqrt{(1+\log(1/h))A(v)} .                         \tag{3}
$$
这将[一张空板的估计](../guard/plate.md#一张板与一个局部旋度)中 $O(1/h)$ 的上确界代价换成对数。这里没有声称去掉 $e^{\|Pv\|_2^2/2}$ 以前的母函数对源一致有界。

## 任意源下的位置平均

以下一步不要求闭性和支撑分离。按[涡线权 (4)](../lattice/maxwell.md#定理二分出-coulomb-自能)，在环面取无荷涡线的正概率，有
$$
      W_q(v)=\mathbb E_{\rm vor}\,[\,Z(q)L(v)\,],\qquad
      |Z(q)|=|L(v)|=1,\qquad
      Z(q)\overline{Z(r)}=Z(q-r).
                                                                    \tag{4}
$$
具体地，涡线标号 $[m]$ 为整数边表模整数梯度，取
$$
     Z(q)=e^{2\pi i(DGq,m)},\qquad
     L(v)=e^{-2\pi i\sqrt c (Pv,m)} .
$$
在该页的源取 $-iv/\sqrt c$，展开平方即可。于是对任意有限位置和实或复权 $b_{\mathbf x}$，
$$
   \left|\sum_{\mathbf x} b_{\mathbf x}W_{q_{\mathbf x}}(v)\right|^2
    \le\sum_{\mathbf x,\mathbf y}
      b_{\mathbf x}\overline{b_{\mathbf y}}H_{q_{\mathbf x}-q_{\mathbf y}}.
                                                                    \tag{5}
$$
先在环面用 Cauchy–Schwarz，再送体积。(5) 对所有固定格距的有限源成立。右边与 $v$ 完全无关。

对每个点作法向位移 $x_i$，限制 $|x_i|\le h/10$，记 $q_{\mathbf x}$ 为新表。按[位置平均中的短回路保留](../convex/chargepair.md#单位荷的空间平均)，有
$$
      H_{q_{\mathbf x}-q_{\mathbf y}}
          \le C_k\,\epsilon^{2a}
                    \prod_{i=1}^k(\epsilon+|x_i-y_i|)^{-2\Delta}.
                                                                    \tag{6}
$$
具体在[不依赖直径的上界 (1)](../bound/chess.md#结论)中，对第 $i$ 对只保留时长至 $(|x_i-y_i|/(10\epsilon))^2$、根点到相应端点不超过 $|x_i-y_i|/10$ 的路。所有根点球互离。自项遗漏及其它荷的误差按同一根点尾估计至多 $C_k$，对重合的一对不保留即可。每枚单极保留下来的主项为 $\Delta\log(1+|x_i-y_i|/\epsilon)$ 加有界量。该证明不在不同点间另付 $h$ 的幂次。

若各 $x_i$ 都是同一个 $x$，右侧最后的幂改成 $(\epsilon+|x-y|)^{-2a}$。因此对独立移动、或 $2a<1$ 时的共同移动，在各移动变量以宽 $\delta\ge\epsilon$ 的区间作均匀平均，(5) 给
$$
             \operatorname{avg} W_{q_{\mathbf x}}(v)
                      \le C_k \epsilon^a\delta^{-a} .              \tag{7}
$$
区间必须留在原允许范围内。也可用下节的快速下降离散权。

## 从平均恢复中心格点

列出所需的一元插值。设非负格点值 $f(x)$，$x\in\epsilon\mathbb Z$，在 $|x|\le c_0h$ 来自全纯函数，且在复盘 $|z|\le c_0h$ 满足 $|f(z)|\le B e^{C_0/h}$。常数 $c_0,C_0>0$ 固定。当 $\epsilon\le c_1 h^2$，$c_1$ 足够小时，有非负权
$$
      w(x)\le C\frac{\epsilon}{h^2}
                       (1+|x|/h^2)^{-3},
            \qquad w(x)=0\quad(|x|>c_0h/4),
$$
使
$$
                         f(0)\le B+\sum_x w(x) f(x).               \tag{8}
$$
误差也可取任意预定倍数的 $B$。多变量时对每个变量分别使用即可，只要该变量的复盘界对其它实格点一致。总权有一致上界，故固定变量数的误差仍至多 $C B$。

证明令 $r=c_0h$，$m=\lceil A/h\rceil$，$A$ 充分大，取 $\delta$ 为 $r/(16m)$ 向下取整至 $\epsilon$ 的倍数，$\delta\asymp h^2$。给 $\alpha\in[1/4,3/4]$ 且 $\alpha\delta\in\epsilon\mathbb Z$，在 $x_j=(j+\alpha)\delta,\ -m\le j\le m$，用 Lagrange 插值于零，作用于
$$
                     f(z)\Big(\frac{\sin(z/(B_0\delta))}
                                          {z/(B_0\delta)}\Big)^4 .
$$
取 $c_1$ 小，保证 $\delta\ge 10\epsilon$。由 $|z|=r$ 的 Cauchy 余项，误差至多
$$
          B e^{C_0/h+4r/(B_0\delta)}
                       \prod_{j=-m}^m\frac{|x_j|}{r-|x_j|}.
$$
每个分数至多 $1/7$。先取 $B_0$ 足够大再取 $A$ 大，便不超过 $B$。在零处的每个插值系数模为
$$
     \frac{\alpha\prod_{\nu=1}^m(\nu^2-\alpha^2)}
                       {|j+\alpha|(m-j)!(m+j)!}
                                 \le \frac{1}{|j+\alpha|}.
$$
实节点的正弦因子再付 $C(1+|j|)^{-4}$。对允许的 $\alpha$ 平均，它们共有至少 $c\delta/\epsilon$ 个，给出 (8)。如果 $f$ 本身有符号，右边用 $|f(x)|$ 也成立。

## 空板给出的复盘

第一种几何只将全部点一起沿时间移 $x$。令
$f(x)=W_{q_x}(v)$。因为 $Pv=v$，源与 $U_q$ 正交。全体点之间的电能不变。把 $e^{(v,\mathfrak f)-\|v\|^2/2}$ 放在两端点组之间的板，按[实指数板界 (7)](../lattice/slice.md#固定的线性磁通板)，该板为收缩。板外各留 $h/4$ 以上的传播。移动全部点时，两段长度一加一减，按[一步正转移](../lattice/slice.md#正时间反射空间)用实数幂及虚数幂插值。无穷能部分在任何严格正余量处取零。对 $|z|\le c_0h$，所余长度实部仍正。故两端点组的原反射范数相乘，再乘 $e^{\langle q,Gq\rangle/(2c)}$，给出复盘上界。

各反射表含两份本侧点，镜像前后至少隔 $c h$。按[单极上界](../bound/chess.md#结论)，只保留各点至 $c h$ 的短路，得到反射表的 $H$ 至多 $C_k(\epsilon/h)^{2a_{\rm side}}$。本侧各点自能与组内交叉能在取平方根后和总表的相应项相消。两侧之间及反射的交叉能各至多 $C_k/h$，由格 Green 界即可。因此
$$
                  |f(z)|\le C_k\epsilon^a e^{C_k/h} .              \tag{9}
$$
一侧无荷用真空，板长度及源支撑可任意。原格板壁可取在站点上，因本步只需 $\epsilon\le c_1 h^2$。

第二种几何，对每个点单独移动。所有实源按空板切开，逐板按实指数板估计，减去的是各部分**完整**平方和。总表闭合故平方和恰为 $\|Pv\|^2$，不需每块闭合。各枚点选两侧宽度可比 $h$ 的定标板，按[短板上界](../bound/alternating.md#取根和极限)，原格在先固定 $h$ 再取 $N$ 充分大时，每枚至多付 $e^{C/h}$。具体只用该页取固定偶数段的复制上界，故可在每个 $N$ 的反射空间上使用。每两块之间还留 $c h$ 空隙。移动某枚点时，相邻两段传播一加一减，如前得到复盘。扣掉逐点定标后，总表还留下 $\epsilon^a$ 和交叉电能指数。交叉项的全格 Green 在时间格步 $m>0$ 有表示
$$
       G(m,y)=\int_{[-\pi,\pi]^2}
             \frac{e^{ip\cdot y-m\omega(p)}}{2\sinh\omega(p)}
                                    \frac{d^2p}{(2\pi)^2},
       \qquad \cosh\omega(p)=1+\sum_{i=1}^2(1-\cos p_i),
$$
由一维差分方程及原点跃变即得。若 $\Re m\ge c h/\epsilon$，其模至多 $C\epsilon/h$。所以 (9) 对每个变量都成立。

对 (9) 应用 (8)，$B=C_k\epsilon^a$，只需在 (5)–(6) 中以 $w$ 或其张量积作平均。对任意 $0<\alpha<1$ 有
$$
          \sup_y\sum_x w(x)(\epsilon+|x-y|)^{-\alpha}
                                           \le C_\alpha h^{-2\alpha},
$$
因为距离 $h^2$ 内用上确界和总格点数，外部用总权。单变量取 $\alpha=2a$，独立变量各取 $\alpha=2\Delta$，开平方即得 (1)。若 $\epsilon>c_1h^2$，直接用 $W_q(v)\le1$ 即够。这样第一种几何没有留下固定 $h$ 的门槛。

在固定 $h$ 后取连续极限时，可先用光滑紧支旋度的格点闭测试，再用空板上的二阶范数连续性逼近。结论只读正的实源与分离点，不涉及复角后的实源范数。
