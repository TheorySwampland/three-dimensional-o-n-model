# 不加通场腿，用同一路的局部离散曲率恢复严格正号

研究推导，待复核。用[两点访问次序](sequence.md)、[体积与角积分得分](balance.md)的三维有序紧逆温区间，$N\ge3$。$v$ 为任意内点，$x,y$ 固定，三个距离 $r=|x-v|,s=|y-v|,A=|x-y|$ 同阶 $R$。令 $u_i=T_i^{\rm path}/q$ 为从 $x$ 到场的**同一条路**在 $i$ 的耗时比例，$u=u_v,w=u_y$。$\lambda$ 是该文的正时间系数测度，$c(f)=\int f\,d\lambda$，$a=c(t\mapsto t)$，$\eta=c(1)$。记 $\Delta$ 为六邻点和减六倍中心值。

## 结论

把单条路按 $g(w)$ 改权，均值记作 $\mathbb E^g$。$f,g$ 非负可测，在零处均另赋为零，$0<c(f),c(g)<\infty$。有某个 $\sigma>0$ 使
$$
 \boxed{\begin{aligned}
    &(\mathbb E^g-\mathbb E_x)
          \left[6 f(u_v)-\sum_{j\sim v} f(u_j)\right]\\
    &\hspace{15mm}=-\frac{c(f)}{\pi\rho}
          A\,\frac{(x-v)\cdot(y-v)}{r^3 s^3}
                     +O\big(c(f)R^{-3-\sigma}\big).
 \end{aligned}}                                                     \tag{1}
$$
误差常数同时适用于固定位置后任意选取的这些函数。允许 $f,g$ 指示任意正耗时集合，尤其都可取无门槛首达。$f$ 也可取体积得分的 $t/(1-t)$，或直接取耗时 $t$。后一种选择的证明只用两个切口，见下节。

取 $x=-y=R\mathbf e_1,\ v=0$，$g$ 指示任意首达门槛。则 (1) 左端除以 $2c(f)$ 后是
$$
                    \frac1{\pi\rho R^3}+O(R^{-3-\sigma}).
$$
这和[在原点加一枚腿](tag.md#结论)的 $q_v$ 得分差同阶且同系数。现在不改变单条路的分布，只在这条路上测有界的局部访问差即可。例如选 $f=\mathbf1_{\{t>0\}}$，令
$$
        B_R=(\mathbb E^g-\mathbb E_x)
        \left(6\mathbf1_{\{u_0>0\}}-\sum_{j\sim0}\mathbf1_{\{u_j>0\}}\right).
$$
对大 $R$ 有严格的 $B_R>0$。以 $S_R$ 表示[真实无腿的首达得分差](stop.md#全部门槛的同一响应)，得
$$
    \boxed{\quad
       \frac{S_R}{B_R}=\frac{\rho'}{2\eta}+O(R^{-\sigma}).
                \quad}                                             \tag{2}
$$
若有限退序右端存在，沿该分支从固定内点 $b_0$ 趋近 $b$ 时
$$
    \lim_{z\uparrow b}\lim_{R\to\infty}
             \int_{b_0}^z \left(\frac{S_R}{B_R}\right)_- d\beta
                   =+\infty .
$$
这是因为 $\eta/\rho$ 在端点趋零且分支内有界，见[扩散退化](speed.md#靠近零磁化集合)，而 $(\rho'/\rho)_-$ 的积分发散。因而若能把真实得分的负部控制在同一路的这个正差乘可积函数内，便可排除退序。此处没有建立这一侧界。

## 只读实际时间

令 $f(t)=g(t)=t$，由[连续切口 (4)](sequence.md#连续切口与无交替的主项)及交换两点可得严格零场下的精确式
$$
    \mathbb E_x u w=\frac4m \nu(Y_x Y_v Z_v Z_y T_y+
                                       Y_x Y_y Z_y Z_v T_v).
$$
每个位置的标签度均有界。对 $v$ 作任意固定高阶格差分，可由[空带转移](../thresholdshell/elbow.md#从波到点)把 $j$ 阶差分绝对值控制到 $C_j R^{-j}$。可先在 $v$ 与其余两个窗有共同空带的方向上操作，任意给定差分方向的处理见下文。单点式同理。已有[联合密度 (1)](sequence.md#结论)的主项可用[高阶差分插值](tag.md#落到两个几何核)取二阶差分。于是 (1) 正是对
$$
    (\mathbb E^g-\mathbb E_x)f(u_v)
       =\frac{c(f)}{2\pi\rho}\left(\frac A{rs}+\frac1s-\frac1r\right)
                 +O(c(f)R^{-1-\delta})                               \tag{3}
$$
取负 Laplace。两项单极核连续调和，乘积的 Laplace 是两梯度点积的两倍。以下证明任意门槛也可取这个差分。

## 任意多个切口只要三根轴

固定 $k,l\ge1$。以 $v$ 或 $y$ 记一个时间切口，切口字中各出现 $k,l$ 次。对给定字作顺序时间积分，时间单位仍取 $q$。所有字的积分之和乘 $k!l!$ 就是 $\mathbb E_x u^k w^l$。字首在 $v$ 的部分按换字母次数 $d\ge1$ 分组，令
$$
 \begin{gathered}
   e=\begin{cases}v,&d\text{ 偶},\\y,&d\text{ 奇},\end{cases}
   \quad
   p=2k-\mathbf1_{\{e=v\}},\quad b=2l-\mathbf1_{\{e=y\}},\\
   n=k-1-\lfloor d/2\rfloor,\qquad
   j=l-\lceil d/2\rceil,\qquad
   L_d=\binom{k-1}{\lfloor d/2\rfloor}
              \binom{l-1}{\lceil d/2\rceil-1}.
 \end{gathered}
$$
只取 $n,j\ge0$。这里 $e$ 是字尾，$n,j$ 分别是 $v,y$ 自返段数。连续同字母的各组长度构成两份正整数组合，所以字数为 $L_d$。

取另外两根横轴 $Y,Z$，令 $Y(z)=\sqrt{1-z^2}\,Y+z Z$，写
$$
  F_e(z)=\frac{\nu\big(Y_x\, Y(z)_v^{p} Z_y^{b} T_e\big)}
                    {\sqrt{1-z^2}},\qquad
  N_d=\frac{p!\,b!}{d!\,2^{n+j}n!\,j!}.
$$
$F_e$ 是多项式。对任何上述组，该组的有序积分和恰为
$$
       \boxed{\qquad
           \frac{2^{k+l}}m\,\frac{L_d}{N_d}\,[z^d] F_e(z).
                       \qquad}                                      \tag{4}
$$
因为在实配对中 $Y_x$ 必配到 $v$，产生分母中的根号，$T_e$ 须接场。其余两站间每条跨线给一个 $z$，本站自返给一。系数 $d$ 正好要求 $d$ 次跨站。先选配到 $x$ 的那枚标签，再选两站的跨线端口并作匹配，最后在两处各自两两匹配，即有 $N_d$ 个连接。给定一个匹配，所有段步权和余图分母的乘积都只读各段的端点、步列及合计扣量。无论这些段按哪个同组字拼接，都可按端点固定重排和反向，未改变积分。因此一个匹配给一份固定字的有序积分，换到单位时间后还需乘 $2^{k+l}/m$。对字首在 $y$ 的情形交换两站和次数。

公式在有限正场已成立，撤场后没有另给任意多腿的路取无穷归类。与[消去单次交替 (6)](sequence.md#不另加第四个颜色即可消去交替项)不同，这里把任意多次交替按次数逐项分开。

## 任意门槛的空间差分

以 $\nabla_i^j$ 表示在第 $i$ 个格方向移动 $v$ 的 $j$ 次向前差分。由 (4) 和三窗的[坐标转移及切向谱锥](../thresholdshell/elbow.md#从波到点)，
$$
           |\nabla_i^j\mathbb E_x(u^k w^l)|
                        \le C_j C^{k+l}R^{-j}.                       \tag{5}
$$
具体地，从三点中任取一对，取其相差至少 $cR$ 的格轴，第三点在这一轴上不可能同时靠近两点。对每一对都这样做，三点中至少两点可各自在某个格轴上与其余每一点隔开固定比例的空带。这两点的移动可在各自空带用正转移及切向谱锥，第三点的移动用另两点共同反移和[三处平滑](../thresholdshell/axes.md#三处平滑)的差分证明。系数提取取 $|z|=2$，多项式表示的分母在该圆上离零，读数的上确界至多指数增长。$L_d\le2^{k+l}$ 且 $k!l!/N_d$ 至多指数增长，因 $d+n+j=k+l-1$ 及 $p!\, b!\ge (k!l!)^2/(4kl)$。单点正时间矩同理，去掉 $w^l$ 即可。

作密度的差分时需要保住 (5) 的任意高幂。令 $F_R(t,z)$ 是两点正时间联合密度除以 $w_0=(1-t)^{\alpha-1}(1-z)^{\alpha-1}$ 后的 $\nabla_i^j$。由[时间密度的全纯界](sequence.md#密度的相对误差)，对任意给定复双圆盘有模上界 $C_{B,j}$。对任意 $\epsilon>0$，
$$
             \|F_R\|_{\infty,[0,1]^2}
                         \le C_{j,\epsilon} R^{-j+\epsilon}.         \tag{6}
$$
说明这一插值。将 $F_R$ 在各变量次数至多 $n$ 处截断为 $P$，在实方块的误差至多 $C_{B,j} B^{-n}$，$B$ 可任意大。多项式 $P$ 的系数绝对和至多 $C^n\|P\|_\infty$，在两变量逐次展成平移后的 Chebyshev 多项式即可。另一方面
$$
          \|P\|_\infty^2
                  \le C (1+n)^C\int_{[0,1]^2} t z w_0 |P|^2 .
$$
由 Markov 多项式导数界，在极值点附近边长 $c(1+n)^{-2}$ 的小方块内模至少为上确界的一半。代入 $P=F_R+(P-F_R)$ 于绝对平方的一因子，用 (5) 对另一因子的每个单项式估计，得
$$
       \|P\|_\infty\le C_{B,j} C_1^n(R^{-j}+B^{-n}),
$$
$C_1$ 与 $B$ 无关。先取 $n$ 为充分小的 $\epsilon$ 倍 $\log R$ 的整数部，使 $C_1^n\le R^\epsilon$，再取足够大的 $B$，得 (6)。同一论证用于一点正时间密度。该密度的全纯界也可直接对[门槛的整函数](stop.md#一枚未配对的根)求导后提去 $(1-t)^{\alpha-1}$。

因 $d\lambda(t)/dt\gtrsim(1-t)^{\alpha-1}$，(6) 可以在任意 $f,g$ 上积分，费用至多乘 $C c(f)c(g)$。且 $\mathbb E_x g(w)\asymp c(g)/R$，与 $v$ 无关。因此 (3) 的误差除以 $c(f)$ 后，任意 $j$ 次差分至多 $C_j R^{2-j}$。取 $j$ 个间距 $l=\lfloor R^{1-\delta/4}\rfloor$ 的节点，用次数小于 $j$ 的插值求中心二差。节点误差至多 $C_j l^{-2} R^{-1-\delta}$，截断误差至多 $C_j l^j R^{2-j}$，这两项用[格差分 Taylor 插值](tag.md#落到两个几何核)。先固定足够大的 $j$，再送 $R$ 趋无窮，即证 (1)。若权随 $R,\beta$ 甚至中心位置变化，作差分时只须在每次比较的七点共用同一个 $f,g$。
