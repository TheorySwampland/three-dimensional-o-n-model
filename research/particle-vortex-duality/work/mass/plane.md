# 升温后整层远端的二荷损失

**研究推导，待复核。** 用[磁质量定标](inversion.md)的三维自由 XY 记号，令 $\tau=\beta_\chi-\beta>0$ 足够小。$G_\beta$ 为点积，$C_\beta$ 为整数荷矩，$o$ 表原点的一单位荷。$H_n$ 是第 $n$ 层的点积和，$a=\lim e^{mn}H_n$。这里用[临界二荷幂降与普通增长纪录](../../../ising-to-o-n/work/xy-cft/drift/record.md)的格点推导。下列指数只表示某个严格的幂次增益。

## 结论

若 $E,F$ 分别是整格或任意垂直于 $e_t$ 的整层，置 $D(E)=\sum_{x\in E}G_\beta(x)$。有一个与温度和两层位置无关的 $\delta>0$ 使
$$
 \boxed{\qquad
   \sum_{u\in E,v\in F} C_\beta(2o-u-v)
       \le C\tau^\delta D(E)D(F).
 \qquad}                                                            \tag{1}
$$
特别是两个端层可以先后远于任意多个指数长度。用临界 $G_{\beta_\chi}$ 替代右端的 $G_\beta$ 在此范围会损失指数因子。以下直接保留真实热侧读数。

由此有
$$
 \boxed{\quad
    a\ge c\tau^{-\delta},\qquad
    c\tau^{-\delta}m^2 a\le -m'(\beta)\le C\tau^\delta a,\qquad
    0\le\chi'(\beta)\le C\tau^\delta\chi(\beta)^2.
 \quad}                                                             \tag{2}
$$
导数界按几乎处处理解。特别，
$$
   \chi(\beta)\gtrsim \tau^{-1-\delta},\qquad
   \chi(\beta)\gtrsim \frac{\tau^{-\delta}}{m},\qquad
   m(\beta)\lesssim \tau^{(1+\delta)/(2-\eta)},                     \tag{3}
$$
其中 $\eta>0$ 是[临界普通二点的严格幂](../../../ising-to-o-n/work/large-charge/magneticpower.md)使 $X_R\lesssim R^{2-\eta}$。这把[磁化率加权二荷的定性消失](../../../ising-to-o-n/work/xy-threshold/susceptibility.md#零融合系数时倒数导数消失)加强为带幂次的上界。在磁质量上还可与[由二荷和直接控制](../../../ising-to-o-n/work/large-charge/massresponse.md)的上界取优。

## 选择一张内层小窗

以下 $X_s=\sum_{Q_s}G_{\beta_\chi}$、$A_s=X_s/s^3$ 均在临界点，$Q_s=\{|x|_\infty\le s\}$。固定 $3/2<\rho<2$，取
$$
 B(s)=\max_{1\le l\le s}(l/s)^\rho
          \sqrt{C_{\beta_\chi}(2o-2le_t)}.
$$
由上引[前缀估计 (3)](../../../ising-to-o-n/work/xy-cft/drift/record.md#全部前缀)，有 $\gamma>0$ 使对每个大 $N$ 可在 $N^\gamma\le s\le N$ 取整数，使 $X_l/X_s\le(l/s)^{3/2}$ 对 $1\le l\le s$ 成立。由[临界二荷幂降 (1)](../../../ising-to-o-n/work/xy-cft/drift/power.md#结论)，缩小其指数至 $0<\varepsilon<\rho-3/2$，有
$$
 (l/s)^\rho\sqrt{C_{\beta_\chi}(2o-2le_t)}
 \lesssim (l/s)^\rho l^{-\varepsilon} A_l
 \le s^{-\varepsilon} A_s,\qquad B(s)\lesssim s^{-\varepsilon} A_s .
$$
临界时每个固定正倍率的轴值均与 $A_s$ 可比，由[删小内盒及对数凸性](../../../ising-to-o-n/work/infrared/scale.md#纪录尺度与反射块)即可。

取 $N=\lfloor\tau^{-1/3}\rfloor$。由[升温窗口 (2)](../thermal/window.md#结论)及 $X_s\lesssim s^2$，在 $s/4\le|y|_\infty\le4s$ 有
$$
           G_\beta(y)\asymp A_s,\qquad ms\le C .                    \tag{4}
$$
后一式用 $g_\beta(2s)\le e^{-ms}g_\beta(s)$。只需 (4) 与 $B(s)$ 的界，以下其余论证都在这张热侧图上进行。令
$$
      D_s=\{y:y_t=0,\quad s/2\le |y|_\infty\le s\}.
$$
它有 $\asymp s^2$ 个点，$\sum_{y\in D_s}G_\beta(y)\gtrsim s^2A_s$。选择平面内窗口是为了平移以后端层保持原位。

对任意 $|v|_\infty\le 2s+1$ 及任一允许的 $E$，
$$
                  D(E-v)\le C s^2 D(E).                              \tag{5}
$$
整格时取等。层时，$H_j-H_{j+1}$ 非负，且 $H_0-H_1\le C$，因为[轴谱及红外界](../../../ising-to-o-n/work/infrared/scale.md#频率比较)给
$$
 H_0-H_1=\int_{-\pi}^\pi (1-\cos p)\widehat G_\beta(p e_t)\,\frac{dp}{2\pi}\le C .
$$
也可只用 $H_0-H_k\le C k^2$，同一积分中把 $p$ 换为 $kp$ 的余弦即得。层谱给 $H_{n-k}-H_n\le H_0-H_k$ 对 $n\ge k$，且 $H_{n-k}/H_n\le H_0/H_k$ 由对数凸性。因 (4) 和 $H_k\ge e^{-mk}$，$k\le2s+1$ 时此比至多 $C s^2$。若 $0\le n<k$，直接用 $H_0/H_k$ 即可。负层用偶性。

## 有限盒中的平面时间矩

在有限自由盒内，以 $W_{uv}$ 记[普通开链的单纯形时间测度](../../../phase-diagram/work/xy/segment.md#纵向路径多出的指数)，总质量为有限盒点积。每站总时间 $T_y\in[0,1]$，含末点，设 $S=\sum_{y\in D_s}T_y$。由[带两普通腿的驻留公式](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#保留两根普通腿)，
$$
 W_{uv}(T_y)=\tfrac12 C_{\beta,\mathrm{box}}(2y-u-v).
$$
若 $y_1,\ldots,y_p$ 互异，则
$$
 W_{uv}\Big(\prod_i T_{y_i}\Big)
 \le 2\left\langle \cos\theta_u\cos\theta_v
                     \prod_i\cos(2\theta_{y_i})\right\rangle_{\beta,\mathrm{box}} .
$$
这是因为每枚二荷实腿在余图上读为 $T_y+(1-T_y)\cos(2\theta'_y)$，乘积展开的余图平均均非负。

对任意 $w$ 在 $\partial Q_{2s}$，以及每个满足 $p(2-\rho)>2$ 的充分大固定整数 $p$，有
$$
                      W_{ow}(S^p)\le C_p(s^2 B(s))^p .               \tag{6}
$$
先取距彼此至少 $l$ 的 $p$ 个标记，$1\le l\le s/4$。上述带腿矩按 Fourier 展开，Ginibre 放到全格临界。用[分离多点包络 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md#分离多点)，两普通端各付常数，二荷各付 $C_p B(l)$。因而左边的对应乘积矩至多 $C_p B(l)^p$。这里引用的是[临界小锥论证](../../../ising-to-o-n/work/xy-cft/drift/cone.md#原图只付一次远腿损失)中的同一多标记估计，平面计数的临界数字变为二。

具体地，取固定大整数 $L$，对边长 $r=L^k$ 的平面半开格 $D$ 令 $S_D=\sum_{y\in D_s\cap D}T_y$。按 $T_y/S_D$ 独立取 $p$ 个点，零质量格忽略。若至少一半概率两两距离不小于 $r/L$，则 $S_D^p$ 至多是相应分离项和的两倍。否则某个直接子格质量至少为 $S_D/(18p^2)$，因同一小格的近邻限于九格。取 $L$ 充分大使所用 $r/L\le s/4$，顶格取不超过 $s$ 的最大 $L$ 次幂，只需有界多个顶格。令 $V(r)=\sum_D W_{ow}(S_D^p)$。按 $B(l)\le (s/l)^\rho B(s)$ 有
$$
 V(r)\le (18p^2)^p V(r/L)
       +C_{p,L}(s^2 B(s))^p(r/s)^{p(2-\rho)-2}\qquad (r\ge L).
$$
底层 $V(1)\le C s^2$，而 $B(s)\ge c s^{-\rho}$。选 $L$ 使 $(18p^2)^p L^{2-p(2-\rho)}<1$，递推即得 (6)。在整个证明中可先用足够大的自由盒，不必先给无限长链指定概率律。

## 在最后一次离盒处切开

设盒包含 $Q_{2s+1}$。在 $\sum_{b\in E} W_{ob}(S^p)$ 中，先处理内端 $b\in Q_{2s}$。若 $b$ 靠近平面标记，分离元组里至多一枚标记距 $b$ 小于 $l/3$，用 $T_y\le1$ 去掉它。其余标记仍有 $B(l/3)\le C B(l)$ 的包络，缺一枚的代价至多 $C s^\rho$，因为 $B(l)\ge c s^{-\rho}$（小距离按一截断）。同上递推得到
$$
       \sum_{b\in E\cap Q_{2s}}W_{ob}(S^p)
              \le C_p s^{3+\rho}(s^2 B(s))^p .                     \tag{7}
$$

对外端 $b$，按链从 $Q_{2s}$ **最后一次**离开的边 $w\to v$ 切开。全部 $S$ 位于此前，给定前段，求和后段并撤去不回盒限制，代价至多 $(\beta/2)G_\beta(v-b)$。具体是[时间切开的公式 (5)](../../../phase-diagram/work/xy/segment.md#任意余图上的时间矩)的出边版本。前段恰为 $W_{ow}$，含 $w$ 的本次时间，余下各点时间在余半径平方内重新归一，得到边强削弱的后段和不超过一的端点因子。也可直接用[后一次访问的离开边 (7)](../../../ising-to-o-n/work/xy-threshold/fusion.md#后一次访问的离开边)的步列分解。删去后段限制时所乘的量仍是**前段**的 $S^p$。由 (5)–(7)、$O(s^2)$ 条出边及 $D(E)\gtrsim1$ 于 $E\cap Q_{2s}\ne\varnothing$，
$$
 \sum_{b\in E\cap\mathrm{box}} W_{ob}(S^p)
                 \le C_p s^5 D(E)(s^2B(s))^p .
$$
在此 $D(E)$ 可指数小。先用 Hölder，普通链总质量至多为 $D(E)$，再由一阶时间公式送自由盒耗尽，得
$$
 \begin{aligned}
 \sum_{y\in D_s,\,b\in E} C_\beta(2o-y-b)
 &=\sum_{y\in D_s,\,b\in E}C_\beta(2y-o-b)\\
 &\le C_p s^{5/p}D(E)\,s^2B(s).
 \end{aligned}                                                     \tag{8}
$$
等号从右向左看，对固定 $y$ 把三处位置平移 $-y$，再用 $E-y=E$ 和 $D_s=-D_s$ 重排。式中点名作为荷表时，减号表示负荷。

## 两个任意远端

对 $y\in D_s$ 用[三点交换三角式 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)，
$$
 C_\beta(2o-u-v)G_\beta(y)
 \le C_\beta(2o-y-u)G_\beta(v)+C_\beta(2o-y-v)G_\beta(u).
$$
对 $u,v,y$ 求和，用 (8)、(4)，取 $5/p<\varepsilon/2$，得 (1)，例如可取 $\delta=\gamma\varepsilon/7$，进一步缩小也无妨。

对 $u\in\Pi_0,v\in\Pi_n$ 的普通链，必访问任一中间层 $\Pi_t$。固定 $u$、在 $v$ 和中间层求和，横移改成固定中间点与两个端层。由[普通链一访](../../../ising-to-o-n/work/switch/visit/ordinary.md#一访与二访)，
$$
 H_n\le\sum_{u\in\Pi_{-t},v\in\Pi_{n-t}}C_\beta(2o-u-v)
                 \le C\tau^\delta H_t H_{n-t}.
$$
第一式在有限盒先求和，用全格非负矩上盖即可。取 $t=\lfloor n/2\rfloor$，乘 $e^{mn}$ 送 $n\to\infty$，因 $a\ge1$，得 (2) 首式。

对任一邻边 $ij$，由[有界电荷局部换位 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)有 $C_\beta(i+j-u-v)\le C C_\beta(2i-u-v)$，常数在 $\beta_\chi/2\le\beta\le\beta_\chi$ 统一。故[层导数 (4)](inversion.md#温度导数的两侧)中 $Z_d(t,n)\le C\tau^\delta H_t H_{n-t}$。代入分母和上界，按该页最后一节的极限，恰得 (2) 的两侧导数。将上界对 $n$ 求和即得 $\chi'$ 界，对 $1/\chi$ 积至 $\beta_\chi$ 给 (3) 第一式。第二式用 $a\le\chi\tanh(m/2)$。

最后由层谱，$\sum_{|x|_\infty>l}G_\beta(x)\le 6\chi e^{-ml}$，取 $l=\lceil 4/m\rceil$ 有 $\chi\lesssim X_l\lesssim m^{-2+\eta}$，遂得 (3) 末式。上述估计尚未给出 $a\gtrsim m X_{1/m}$ 或 $\chi\gtrsim X_{1/m}$。
