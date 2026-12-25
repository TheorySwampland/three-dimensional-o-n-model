# 稀疏次数、局部绕路与条件点积的对数方差

研究推导，待复核。沿用[随机角时间](cable.md)，取 $u_e=e^{-\tau_e/2}$，$P_\beta$ 为抽时间的真空律。给定完整时间表后的自由点积记作 $G_u(x,y)$。条件二点可以趋于零，因此[磁窗负阶矩](windowpower.md)的逐边 Lipschitz 估计不能直接使用。本页处理普通点积和行和，得到零阶处的矩比较与方差估计。关键是局部角积分只出现 $u^{n^2}$ 这些稀疏的次数。一个有限组上的变化若集中到所有观测值都接近零的角落，在固定的内盒上仍必须看得到。

## 结论

先取任意有限三维立方环面，边长至少 $20$。也可取有限立方体的自由边界，前提是下文所有需要使用的局部小盒都能放下。本页先对环面给出一致常数，末节说明如何只在固定大小的块内作几何检查。任取不全为零的确定性非负权 $w_{xy}$，写
$$
             F(u)=\sum_{x,y}w_{xy}G_u(x,y),\qquad f=\log F.
$$
点可相同。固定正紧区间，存在 $C$ 只依赖区间，使
$$
 \boxed{\begin{aligned}
        \operatorname{Var}_{P_\beta} f
             &\le C\,\partial_\beta\mathbb E_{P_\beta}f
                            &&\text{几乎处处},\\
        M_{\beta,q}(F)&\le M_{\beta',q'}(F)
           &&\left(0\le q'\le q\le1,\quad C(q-q')\le\beta'-\beta\right).
 \end{aligned}}                                                     \tag{1}
$$
这里 $M_{\beta,q}$ 为 $q$ 次均值，$M_{\beta,0}=\exp(\mathbb E_{P_\beta}\log F)$。不要求角时间在零附近或无穷远处截断。对只有一个点对的情形，不能将 $q'$ 换成任意负数，因为只要一个端点全部入边很弱，二点便可指数小，而这种事件只有幂次尾。

## 平方次数的内区控制

存在固定 $0<a<b<1$ 和 $C$，对任何在 $[0,b]$ 一致收敛的级数 $P(x)=\sum_{n\ge0}d_n x^{n^2}$，有
$$
                      |P(0)|\le C\sup_{a\le x\le b}|P(x)| .        \tag{2}
$$
可取 $b=1/2$。以下给出初等证明，只使用 $L^2$ 内积。

先在 $[0,1]$ 上取有限和，写 $\lambda_n=n^2$。$x^{\lambda_n}$ 到其余各项所张空间的距离，按 Gram 行列式之比开根，等于
$$
       (2\lambda_n+1)^{-1/2}
         \prod_{m\ne n}
            \frac{|\lambda_m-\lambda_n|}{\lambda_m+\lambda_n+1},
$$
其中乘积只到该有限和的末项。这是矩阵 $1/(\lambda_i+\lambda_j+1)$ 的 Cauchy 行列式，通分后用行、列各自的交错性即可得到。故
$$
             |d_n|\le C \exp(C(n+1)\log(2+n))\,\|P\|_2 .
$$
事实上对于 $m\le2n+1$ 的不同项，每个商至少为 $c/(1+n)^2$，更远的负对数和至多 $C\sum_{m>2n+1}(1+n)^2/m^2\le C'(1+n)$。于是 $0\le x\le1/2$ 时 $|P(x)|\le C_0\|P\|_2$。取 $\delta>0$ 充分小使 $C_0^2\delta\le1/2$，得到 $\|P\|_2\le\sqrt2\sup_{[\delta,1]}|P|$。再将自变量换成 $x/b$，以 $a=b\delta$ 得 (2)。取一致极限即可。对有限多个坐标，每个坐标的次数都取平方时，逐坐标应用得
$$
                |P(\mathbf0)|\le C^s
                         \sup_{\mathbf v\in[a,b]^s}|P(\mathbf v)| .
                                                                    \tag{3}
$$

## 小盒中的条件律

固定一条边 $e$，在它周围取一组有限的边 $S$，大小有绝对上界。先假设下列两条，几何在末节给出。

* 对每个 $i\in S$，有若干条连接 $i$ 两端的边不交短路 $\mathcal P_i$，只用 $S$ 中的边，包含直接走 $i$ 的一路。各路的长度和条数有绝对上界。令
  $$
       K_i(u)=\log\frac{|\mathcal P_i|}
                    {\sum_{\gamma\in\mathcal P_i}\prod_{j\in\gamma}u_j}.
  $$
* 给定 $S$ 以外的时间，按其条件律 $\mu$，一致有
  $$
           \mathbb E_\mu\left[K_e\left(1+\sum_{i\in S}K_i\right)\right]\le C.
                                                                    \tag{4}
  $$

固定外表 $h$，条件律 $\mu=\mu_h$ 相对于 $S$ 上各单边先验的乘积有密度正比于 $Z_0(u,h)$。由[删边和单边密度](clockpower.md#一步读出)，每个坐标条件密度都有统一的正下界和上界 $D(u)=\sum_{n\in\mathbb Z}u^{n^2}$。因而内区 $[a,b]^S$ 下方和上方的小立方体各有一致正的概率。$\mu$ 满足格条件。以下用
$$
                    \mathcal D_\mu(H)
                     =\sum_{i\in S}\operatorname{Cov}_\mu(H,u_i).
$$
任何可积不减函数 $H$ 都有
$$
     \mathbb E_\mu|H-H(\mathbf a)|
           + H(\mathbf b)-H(\mathbf a)\le C\mathcal D_\mu(H),
                 \qquad \mathbf a=(a,\ldots,a),\
                             \mathbf b=(b,\ldots,b).                \tag{5}
$$
确实逐坐标读出 $H$ 的条件均值，每步的不减函数用[单变量的总变差估计](cable.md#整张表的耦合)，即
$\mathbb E|H(U)-\mathbb E H(U)|\le C\operatorname{Cov}(H(U),U)$。条件协方差的平均至多为原协方差，因为两个条件均值都随过去不减。把各步相加得关于均值的绝对偏差界，再用两个小立方体的正概率即可。

## 小盒中低值角落的费用

在本节取 $H=f$ 或 $H=F^q$，$0<q\le1$。写
$$
                 L(u)=F(u,h)=N(u)/Z_0(u,h).
$$
分子、分母在 $[0,b]^S$ 绝对一致收敛，每个坐标只有平方次数。这由固定外表后整数流的直接求和得到。$Z_0(\mathbf0,h)>0$，因为仅留零流即可。另有
$$
        Z_0(\mathbf b,h)\le D(b)^{|S|} Z_0(\mathbf0,h),
$$
用每次删去一条边时的配分比较。对
$N(u)-L(\mathbf a)Z_0(u,h)$ 用 (3)，由 $L$ 不减得
$$
        0\le L(\mathbf a)-L(\mathbf0)
                       \le C_*[L(\mathbf b)-L(\mathbf a)].        \tag{6}
$$
即使 $S$ 删掉后切断了某些点对，也不影响这个论证。

令 $D_H=H(\mathbf b)-H(\mathbf a)$。下证
$$
      [H(\mathbf a)-H(u)]_+
               \le C D_H\left(1+\sum_{i\in S}K_i(u)\right) .       \tag{7}
$$
当 $L(\mathbf b)-L(\mathbf a)\le L(\mathbf a)/(2C_*)$ 时，由 (6) 有 $L(\mathbf0)\ge L(\mathbf a)/2$。对数或 $q$ 次幂在这个区间的导数可比，常数可对 $0<q\le1$ 一致，故 (7) 成立。

另一种情形，若 $H=f$，则 $D_H\ge c$。若 $H=F^q$，则 $D_H\ge c q L(\mathbf a)^q$。另一方面，逐坐标降低到 $u\wedge\mathbf a$，由[共同绕路上界 (3)](logcost.md#逐边灵敏度的一份共同上界)得
$$
         \big[\log L(\mathbf a)-\log L(u)\big]_+
                 \le C\sum_{i\in S}K_i(u\wedge\mathbf a)
                 \le C'\left(1+\sum_{i\in S}K_i(u)\right).
$$
这里对每个点对的对数导数上界也适用于它们的非负线性组合，只取相应加权平均。每条短路长度固定，上式末步只用了 $u_j\wedge a\ge a u_j$。幂次情形再用 $1-e^{-x}\le x$，就得到 (7)。

因为 $K_e\ge0$，协方差的负部估计只须处理 $H$ 的低值。由 (4)、(5)、(7)，
$$
        0\le \operatorname{Cov}_\mu(H,-K_e)
              \le \mathbb E_\mu K_e[H(\mathbf a)-H]_+
                    +\mathbb E_\mu K_e\,|\mathbb E_\mu H-H(\mathbf a)|
              \le C \mathcal D_\mu(H).
                                                                    \tag{8}
$$

## 从条件估计返回整张表

取任意两份外表 $h\le h'$。密度比 $J=d\mu_{h'}/d\mu_h$ 不减，由格条件。这一比也有正系数平方次数的分子、分母，差一个正常数。因此同样的 (6) 直接用于 $J$，不必取对数。$J$ 在 $\mathbf a$ 以下的下降至多 $C_*[J(\mathbf b)-J(\mathbf a)]$，故按 (5)、(8) 的证明有
$$
       \mathbb E_{\mu_{h'}}(-K_e)-\mathbb E_{\mu_h}(-K_e)
               \le C\sum_{i\in S}
                   [\mathbb E_{\mu_{h'}}u_i-\mathbb E_{\mu_h}u_i].
$$
所以 $C\sum_{i\in S}\mathbb E[u_i\mid h]+\mathbb E[K_e\mid h]$ 是外表的不减函数。又 $\mathbb E[H\mid h]$ 不减。对这两个条件均值用正关联，再加回 (8) 中的条件协方差项，得
$$
 \boxed{\quad
           \operatorname{Cov}_{P_\beta}(H,-K_e)
               \le C\sum_{i\in S}\operatorname{Cov}_{P_\beta}(H,u_i)
            \qquad(H=f,\ F^q,\ 0<q\le1).
         \quad}                                                      \tag{9}
$$
其中右侧的各项均非负。常数与零场关联长度及图的总边数无关。

## 比较与所需的可积性

取每条边的一份上述小盒，重叠有绝对上界。写 $K=\sum_e K_e$。由对数逐边灵敏度，$f+C K$ 关于 $u$ 不增，因而
$$
   \operatorname{Cov}_{P_\beta}(H,f)
       \le C\operatorname{Cov}_{P_\beta}(H,-K)
       \le C'\sum_e\operatorname{Cov}_{P_\beta}(H,u_e).
                                                                    \tag{10}
$$
这里 $K_e$ 的分母中每个 $u_j$ 都不减，且对本边的导数已足以支付 $\partial_{u_e}f$。直接求导时要对所有 $e$ 一起求和。取 $H=f$ 并用[温度方向不等式 (4)](windowpower.md#对数方向的比较)得到 (1) 第一式。对 $H=F^q$，有
$$
       \operatorname{Ent}_{P_\beta}F^q
                    \le q\operatorname{Cov}_{P_\beta}(F^q,f)
                    \le Cq\,\partial_\beta \mathbb E_{P_\beta} F^q .
$$
按[正负阶比较 (3)](windowpower.md#对数方向的比较)的同一积分即得 (1) 末式，这次只到零阶。在固定图上 $f$ 的负部二阶可积足够用于 $q\downarrow0$ 的连续性。

说明取 $H=f$ 时的积分与导数。对数的负部可用任一权重非零的点对的有界常数加沿一条格路的 $\sum K_e$ 控制，每个 $K_e$ 用中央边的那一组路。若这些 $K_e$ 有二阶矩，(10) 中全部项都有限。温度微分的下界也可避免对无界函数的直接求导。先把 $f$ 截到 $[-m,m]$，在任意温度区间积分[温度方向不等式 (4)](windowpower.md#对数方向的比较)，送 $m\to\infty$，由非负性和 Fatou 即得任意区间内 $\sum_e\operatorname{Cov}(f,u_e)$ 的积分上界。再由单调函数的几乎处处微分定理得到所需方向。这里未要求 $\mathbb E f$ 对温度绝对连续。

## 局部小盒的取法

对环面，取一条中央边及其四条方格三步绕路作 $\mathcal P_e$，共五条路。$S$ 取以中央边某一端为中心的半径七立方体全部内部边。凡一条边 $i\in S$ 两端都离该中心不超过五，同样取五条路。其它边只取本边和在盒内的两条方格三步绕路。这组后三路与 $\mathcal P_e$ 所用的全部边不交。每一组 $k$ 条路的 $K_i$ 都有 $Cs^{-k/2}$ 的尾，由[三条绕路时的估计](logcost.md#逐边灵敏度的一份共同上界)同理。对于两组各五条路的情形用二阶矩和 Cauchy。对于不交的情形，先给定一组边后另一组仍有同样的可积尾，故 (4) 也成立。

自由立方体的边缘和角点需要额外处理。直接在整个自由盒上用 (1) 的证明会在角点只剩三条互不共边的路，此时对数距离到该角点可以没有二阶矩。以上全图版本先只用环面。若仅在离自由边界至少八层的边上求和，逐边 (9) 不变。下文另处理边界不收取角时间的图。

## 外围一层固定键

还允许取自由立方体，并在靠近边界的若干层保留确定性的普通正强度。具体地，所有距边界至少三的点之间的边按上文抽时间，其余边始终用普通强度 $\beta$。此时中央待测边即使靠近抽样区边缘，也可取全部五条短路；其中经过普通键时，以固定下界 $b_0=\inf_{\beta} I_1(\beta)/I_0(\beta)>0$ 代替该步的 $u$。$S$ 只读小盒中真正抽取的时间。所有属于 $S$ 的边都可用刚才的绕路，若小盒与自由边界相交先截到盒内即可。$K_e$ 的逐边导数、(4) 和 (6) 不变，混合图的格条件用[部分读数](cable.md#任意未读部分与正向相对熵)。证明 (10) 时对确定键不计入导数。温度升高同时还升高这些确定键，按 Ginibre 及格条件只会增大 $\mathbb E H$。详言之，时间固定时 $F$ 随普通键不减，而增大普通键的配分比也随 $u$ 不减，后一条可对普通键取对数导数，它是该普通边的点积。这证明了该版本的 (1)。
