# 两组带截断的格点 Green 函数

**二点判据的分辨率检验，待复核。** 这里构造一族三维格点核，具有严格正的转移、坐标及面对角反射正性、位置比较、热序、层谱原子和若干近临界幂界。它们仍可在真实指数长度的两个固定倍数间损失任意大因子。此例不来自最近邻单位圆 Gibbs 律，没有给出自由 XY 的反例。它说明[一层比较](annulus.md)需要额外信息，例如双流开迹的中点损失界。

## 模型

对 $0<s\le1$ 取
$$
 D_s(x)=\int_{[-\pi,\pi]^3}\frac{e^{\mathrm i k\cdot x}}
  {2(\cosh s-1)+2\sum_{i=1}^3(1-\cos k_i)}\frac{d^3k}{(2\pi)^3},
 \qquad P_s(x)=D_s(x)/D_s(0).
$$
令 $R\to\infty$，$m=1/R$、$l=\log(R)/R$，$\eta=1/8,\ \gamma=3/8$。记
$$
 V_{\alpha,b}(x)=\int_0^1 P_{\max(s,b)}(x)\,\alpha s^{\alpha-1}ds,
 \qquad G_R=\tfrac12(V_{\gamma,m}+V_{\eta,l}).
$$
$G_c$ 将两个下截断置零。每个 $D_s$ 由正质量最近邻高斯作用的逆给出。取有限自由盒中对角固定为 $6+2(\cosh s-1)$，邻点项为 $-1$，则给定坐标格点面或面对角格点面的值后两侧条件独立，反射二次型非负。对过键坐标面，跨面因子为 $\exp(\sum_x\phi_x\phi_{\vartheta x})$，展开给相同结论。矩阵的步列展开使耗尽极限为上式，正混合保留反射正性。还可取以 $G_R$ 为协方差的居中高斯场，反射正性由高斯指数矩展开传给所有 Wick 词。

$P_s(x)$ 是简立方随机游走从 $0$ 到 $x$ 的命中概率，每步先以 $6/(6+2(\cosh s-1))$ 存活。由步列和及首次命中分解即得。故 $P_s(x)$ 随 $s$ 不增，$0\le G_R\uparrow G_c$，$G_R(0)=1$。各 $P_s$ 满足坐标与斜面的位置比较，因为格点镜面两点差就是不碰镜面的 Green 核。对过键坐标面，在源与像源取反号，将算子限制到单侧的反对称延拓上，每个跨面键只在边界对角元上多添一。该逆矩阵由非负步列和给出，故同侧与像点的 Green 函数差仍非负。于是 $g_R(|x|_1)\le G_R(x)\le g_R(|x|_\infty)$，其中 $g_R(n)=G_R(ne_t)$。先到 $x$ 再到 $x+y$ 给 $P_s(x+y)\ge P_s(x)P_s(y)$，对共同质量参数上的两个单调因子用正关联，$G_R$ 也超乘。

## 同层和、原子及轴值

对 $n\ge0$，
$$
  \sum_{x_t=n}P_s(x)=\frac{e^{-sn}}{2\sinh s\, D_s(0)},\qquad
  P_s(ne_t)\asymp \frac{e^{-sn}}{1+n}
                           \quad(0<s\le1).                          \tag{1}
$$
前式在零横动量取一维 Fourier 系数，横向一般动量 $q$ 则将分子及 $\sinh$ 中的 $s$ 换为 $w$，$\cosh w=\cosh s+2-\cos q_1-\cos q_2$。这也给出转移谱 $e^{-w}$ 严格为正。$D_s(0)$ 上下为正常数，因三维零质量奇性局部可积。小横动量时令 $u_i=2\sin(q_i/2)$，Jacobi 因子上下有界。取极坐标，$|u|d|u|=\sinh w\,dw$。积分等价于从 $s$ 至 $s+c$ 的 $e^{-nw}$ 积分，其余部分 $O(e^{-n(s+c')})$。这证明 (1)。

写 $H_n=\sum_{x_t=n}G_R(x)$，$a=\lim_{n\to\infty}e^{mn}H_n$，$\chi=\sum G_R$，$X_r=\sum_{Q_r}G_c$。由 (1)
$$
 \begin{aligned}
 &-\lim_{n\to\infty}n^{-1}\log g_R(n)=m,\qquad
   a=\frac{m^\gamma}{4\sinh m\,D_m(0)}\asymp R^{1-\gamma},\\
 & H_0\asymp l^{\eta-1},\qquad \chi\asymp l^{\eta-2},\qquad
   g_c(n)\asymp (1+n)^{-1-\eta},\qquad X_r\asymp r^{2-\eta}.
 \end{aligned}
$$
例如第一组在 $s=m$ 有权重 $m^\gamma/2$。将层和的核再对 $n$ 求和得 $\asymp s^{-2}$，两个截断分开即可。因 $a\ge1$ 于充分大 $R$，层和满足 $H_{n+k}\le H_n H_k$，只需用 $H_{n+k}\le e^{-mk} H_n$。此外
$$
       aH_0/R\to\infty,\qquad
       g_R(n)\gtrsim_C (1+n)^{-1-\gamma}
           \quad(0\le n\le CR),
$$
后式在 $n\le R$ 取第一组质量 $s\lesssim1/(1+n)$，更大倍数只取原子。所以从[镜面与长桥](mirror.md)抽出的 $aH_0\gtrsim R$ 和全部固定比例的 $g_R(n)\gtrsim_C(1+n)^{-2+\eta}$ 均有余量。

然而固定 $t>0$，
$$
  g_R(\lfloor tR\rfloor)
     \asymp_t R^{-1}
           \left(R^{-\gamma}+R^{-\eta-t}(\log R)^\eta\right).         \tag{2}
$$
第二组的原子给 $l^\eta e^{-tRl}$，连续部分以 $\int_l^1 e^{-tRs}\eta s^{\eta-1} ds\lesssim_t R^{-1}l^{\eta-1} e^{-tRl}$ 控制。第一组同理。因而
$$
 \frac{g_R(\lfloor R/8\rfloor)}{g_R(\lfloor3R\rfloor)}
        \asymp R^{1/8}(\log R)^{1/8}\to\infty,\qquad
                         \chi/X_R\to0.
$$
若只将 $l$ 换成 $3\log(R)/R$，两处均由第一组控制，故该比值保持有界，$\chi/(R^3g_R(\lfloor R/8\rfloor))$ 仍趋无穷。这也区分了[固定倍率与整格磁单位](annulus.md#与磁场的关系)。

## 加入几项温度导数估计

即使把原子上下界同温度变化联合使用，以上例子仍有余量。取 $\beta=1-R^{-3/2}$、$\tau=1-\beta$，只在充分大的 $R$ 讨论，$l=\log(R)/R$。有
$$
 0\le \partial_\beta G_R(x)
      \le C R^{-1/8}(G_R*G_R)(x),\qquad
 m^2 a R^{1/8}\lesssim -m'(\beta)\lesssim a R^{-1/8}.               \tag{3}
$$
确实 $-m'=\tfrac23 R^{1/2}$。每组截断 $b$ 的导数为 $b^\alpha b'\partial_s P_s|_{s=b}$，端点积分抵消。Green 核微分给
$$
 -\partial_s P_s(x)
  =2\sinh s\, D_s(0)\big((P_s*P_s)(x)
                             -P_s(x)(P_s*P_s)(0)\big).
$$
由单调性及 $G_R\ge\tfrac12 b^\alpha P_b$，每组对导数的贡献在零与 $C R^{3/2} b^{2-\alpha}(G_R*G_R)(x)$ 之间。这给 (3)，求和也得 $\chi'\lesssim R^{-1/8}\chi^2$。

甚至[层导数](inversion.md#温度导数的两侧)中将二荷和放大至 $C R^{-1/8} H_t H_{n-t}$ 后的下界仍成立。具体地，
$$
 H'_n\gtrsim R^{1/8}\sum_{t=0}^{n-1}
      \frac{(H_tH_{n-t-1}-H_{t+1}H_{n-t})^2}{H_tH_{n-t}}.
$$
由 (1)，$H_0-H_1\lesssim1$，对数凸给 $H_{j+1}/H_j\in[1-C/H_0,1]$。再用 $H_j\le H_0 e^{-mj}$，右端至多 $C R^{1/8} n e^{-mn}$。左端只保留第一组导数，至少为
$cR^{3/2}m^{\gamma-1}(1+nm)e^{-nm}$。这里 $\partial_s\log D_s(0)$ 一致有界，因 $s\int_{|k|\le1}(s^2+|k|^2)^{-2}\,d^3 k\lesssim1$，故在小 $s$ 不影响 $\coth s+n$ 的下界。另一组导数非负。这些只验证二点及导数的标量约束，没有构造符合 XY 换源恒等式的四点张量。

## 分开检验实频与虚频

用上述例子检验[热响应的两项充分条件](response.md#命题)，只涉及 $G$ 和 $\partial_\beta G$。记 $p=2-\eta$、$q=2-\gamma$，且 $m=1/R$。两组分别贡献整格和
$$
                    \asymp m^{-q},\qquad \asymp l^{-p}.
$$
在一段 $R\in[T,2T]$ 上比较实频 $1/T$，用[实频 (7)](response.md#一枚频率把磁化率加倍)，
$$
        m^2\xi_2^2\asymp
           \frac{m^{-q}+(m/l)^2 l^{-p}}{m^{-q}+l^{-p}} .
$$
这由 (1) 的几何层谱直接积分，也可用每组截断原子各占本组磁化率的固定比例。

* 若 $l=\log(R)/R$，则 $\chi\asymp l^{-p}$，$m^2\xi_2^2\asymp(\log R)^{-2}$，故 $P_T\asymp(\log T)^{p-2}\to0$。然而 $\chi(2T)/X_T\to0$，所以按[加倍频率的无条件估计 (2)](response.md#命题)必有 $Q_T\to\infty$。该估计对本例可直接使用，因为谱表达、绝对可和的温度导数和逐点正热序都成立。
* 若 $l=m^{1/2}$，则 $\chi\asymp m^{-q}$，$m^2\xi_2^2\asymp1$，因此 $P_T\asymp T^{p-q}\to\infty$。第一组截断原子在整格和中占固定正比例，故 $s_\beta\le c m$，某个 $c<1$，用[加倍方程](response.md#一枚频率把磁化率加倍)的原子项即可。对 $b=m,l$，$P_b$ 的轴向指数和为
  $$
          \big[2 D_b(0)(\cosh b-\cosh s)\big]^{-1}.
  $$
  在 $|s|\le cm$ 对 $b$ 求导时，其负导数与 $b^{-3}$ 可比，使用上节的 $\partial_b\log D_b(0)$ 一致界。各积分组的温度偏导只在截断点付这项负导数乘 $b^\alpha |b'|$，故 $\dot L_\beta(s_\beta)\asymp\chi'$，即 $Q_T$ 有界。甚至 $-m'/a\asymp \chi'/\chi^2$，因 $a\asymp m^{\gamma-1}$ 及 $\chi'\asymp |m'|m^{-q-1}$。但 $\chi(2T)/X_T\to0$ 仍成立。

因此在这些二点正谱条件下，实频一项与虚频一项分别允许磁化率相对临界单位消失。第二个例子只用来检验频率条件，前节取 $l=\log(R)/R$ 的导数幂次并未转用于 $l=m^{1/2}$。
