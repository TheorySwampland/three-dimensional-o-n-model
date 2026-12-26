# 用压强的局部平均选择开角

**研究推导，待复核。** 固定三维最近邻 XY 在零场自由态的磁化率端点 $\beta_\chi$。全部几何量取[同一次转动和格胞平移](../modular/mean.md)，在真空态上算信息再平均。这里给出一条有限尺度下界。它用一只事先指定的物理时间窗、两半径试验和一根相对长度固定的直臂。误差可以在任意晚的整条时间轴上一致趋零。能否以该直臂支付条带率，仍是另一项条件。

**逐尺度加强。** [固定角的局部输运 (2)](../secant/local.md#结论)已经在 XY 上把下文 (4) 末项中的 $B(t)$ 替换为一。因此在 (5) 中可直接固定 $\epsilon_k=\eta v_k^{16}$。这一步另用[逐尺度费用](bootstrap.md#闭口与局部求和)及[多边形的局部比较](../secant/local.md#真实割线少掉的小角)，未直接上盖 (1) 所定义的完整包络。

## 读数

取 $a>2$，取 $[-a,a]^2$ 内任一概率 $\chi(d\xi,d\zeta)$，可集中在 $(\log 3,0)$ 附近，也可取正方形上的均匀分布。取紧支非负 $C^1$ 概率密度 $\varphi$。写
$$
 [f]_t=\int\varphi(u-t)\,du\int f(u+\xi,u+\zeta)\,d\chi,
 \qquad \Sigma f(x,y)=f(x)+f(y).
$$
有两个自变量时下标 $t$ 只对这两个变量作上述平均。采用[双半径变分](../modular/fillet.md#公式)的 $D_*,I_b,W_b,M_b$，设
$$
 U_b(x,y)=\frac{D_*(e^x)+D_*(e^y)}2+\pi(e^x+e^y)I_b(e^x,e^y),
 \qquad H_\epsilon(x,y)=\int_0^1p z^{p-1}M_{\epsilon z}(e^x,e^y)\,dz .
$$
因此 $M_b(e^x,e^y)=b^{-1}\int_0^b U_l(x,y)\,dl$，$U_l$ 对 $l$ 不减。这里 $U_l$ 指双半径势。单肩误差仍用[单肩估计](../modular/solo.md)中单变量的记号。按[角输运](../modular/angle.md#真实格点读数)取 $\Lambda=e^{2a}$，固定充分小的 $p>0$ 和 $\epsilon_*>0$，使其条件在 $0<\epsilon\le\epsilon_*$ 成立。记该文的最大速度为 $c>0$。令
$$
 \begin{aligned}
 M(t,\epsilon)&=[H_\epsilon]_t,\\
 A(t,\epsilon)&=\partial_{\log\epsilon}M(t,\epsilon)
          =p\big([M_\epsilon(e^x,e^y)]_t-M(t,\epsilon)\big)\ge0,\\
 W(t,\epsilon)&=[W_\epsilon^*]_t,\qquad
 Z(t,\epsilon)=[\Sigma Z_\epsilon]_t,\\
 F_v(x)&=E_{e^x}(v e^x)/v,\qquad
 G_v(t)=[\Sigma(F_v-X)]_t .
 \end{aligned}
$$
$Z_\epsilon$ 见[有号双臂 (2)](../modular/variation.md#幂平均)，$X(x)=e^x[s_*-s(2e^x)]$ 是条带率缺额。$F_v$ 是[割线](../modular/secant.md)的读数。$0<v\le1$，越短则越大。

用上述 $X$、[直臂总量](../modular/sweep.md#直臂) $Y$、[实际矩形代价](../modular/mean.md) $V$ 及[单肩误差之和](../modular/selection.md#前缀和尺度)取非负函数 $Q\ge1$，包含该处 $Z$ 的全部项，其中 $V$ 加大到覆盖[公共顶弧](../modular/shelf.md#公共顶弧)及[有号双臂](../modular/variation.md#单个开角)的 $V_*$。负时间可用常数上盖这些项，见各处的小半径估计。于是
$$
              \int_0^{n\log2}Q(s)\,ds\lesssim P_n .
$$
$P_n$ 为[周期压强的加权前缀](../modular/mean.md#共同的尺度代价)。固定
$$
 0<\delta<\min(1/64,c/100),\quad
 B(t)=1+\int_{\mathbb R} e^{-\delta|t-s|}Q(s)\,ds .                     \tag{1}
$$
本页只用 $B(0)<\infty$。[全尺度周期压强 (2)](../cofinal/bound.md)已给出 $P_n\lesssim n+1$，故由 $Q$ 的前缀界及负时间的延拓可得。实际上甚至 $\sum_{i\ge2} 2^{-\delta i}\Pi_{2^i}<\infty$ 就够，后者先将 $\delta$ 缩至小于定义 $P_n$ 的 $\sigma$，再按几何级数求和。$B$ 属于 $C^1$ 且 $|B'|\le\delta B$，由对积分核求导及局部支配即得。

## 仅用一个角截断

对充分小的 $\epsilon$、$\epsilon^{1/16}\le v\le1$ 和一切充分大的 $t$，有
$$
 0\le [\Sigma L_{\epsilon,v}]_t
       \lesssim \epsilon^{1/32} B(t),                               \tag{2}
$$
其中 $L_{\epsilon,v}$ 用[割线 (1)](../modular/secant.md#割线)及角输运中的保留权 $m_\epsilon$。这里晚期阈值与 $v,\epsilon$ 无关。

证明时令 $n=\lceil\epsilon^{-1/8}\rceil$，$h=\sqrt\epsilon$，$\phi=\pi/(2n)$。缩小 $\epsilon_*$ 可令 $n\ge10^7$，$nv\ge10^3$，$h\le\phi/2$。对 $\theta>h$，$1-m_\epsilon(\theta)\le\epsilon/\theta$，这一段付 $\sqrt\epsilon\,[\Sigma Y]_t$ 即可。对 $\theta\le h$ 用[小角积分 (4)](../modular/secant.md#小角的积分)。为说明费用，以下对 $s\in[t-d,t+d]$ 积分，$d$ 固定，覆盖两份标签和 $\varphi$ 的支撑。取 $t\ge d+1$。

* $0<w<10^3/n$ 直接用 $Y$，取 $w$ 平均后付 $C B(t)/(nv)$。
* $10^3/n\le w\le v$ 时，该处的 $G_{n,w}$ 在这段上的积分至多为 $C(nw)^{-1+\delta} B(t)$。确实需要的 $Q$ 位于 $[t-d,t+d+\log(nw)]$，交换积分后每点重数至多 $2d$。
* 同一 $w$ 上的 $W_{n,w}$ 由[公共顶弧 (2)](../modular/shelf.md#公共顶弧)至多付 $C n^{2+2\delta}B(t)$。先在 $[t-d-\log2,t+d]$ 对起点积分，每个所需时间覆盖长 $\log2$。右边 $V,E$ 的位移不超过 $C+2\log n$，$E\le Y$，负时间亦已计入 (1)。

乘对应角权并对 $w$ 平均，总费用除以 $B(t)$ 后至多为
$$
 C_\delta\left[\sqrt\epsilon+(nv)^{-1+\delta}
                         +\sqrt\epsilon\,n^{2+2\delta}\right]
       \lesssim_\delta \epsilon^{1/32} .
$$
这给 (2)。$1/32$ 只为固定数值方便。此处没有把求上确界移到任意远未来，也不要求 $B(t)$ 一致有界。

## 两项非负余量

设 $\mu_\epsilon$ 为 $[0,\epsilon]$ 上由先取 $p z^{p-1}dz$、再在 $[0,\epsilon z]$ 均匀取值得到的概率。对任意非负标签平均，$M$ 正是 $U$ 的 $\mu_\epsilon$ 平均。固定 $0<h_1<h_2<1$，有
$$
  \left[\sup_{h_1\le h\le h_2}|U_{h\epsilon}-H_\epsilon|\right]_t
       \le C_{p,h_1,h_2} A(t,\epsilon).                             \tag{3}
$$
事实上逐标签固定 $x,y$，把 $f(z)=U_{\epsilon z}(x,y)$ 分解成常数及高度一的非负跳跃。对跳点 $0<w<1$，$\mu_\epsilon$ 在 $\epsilon w$ 左侧的质量为 $m(w)=(w^p-pw)/(1-p)$。对应 $A$ 的被积项为 $p(m(w)-w)$。当 $w<h_1$ 左边为 $m(w)$，当 $w>h_2$ 为 $1-m(w)$。两者与 $p(m(w)-w)$ 的比在相应区间有界，分别用 $w\downarrow0$ 的 $w^p$ 阶及 $w\uparrow1$ 的一次界即可。中间紧段的分母严格正，左边至多一。单调函数在跳点的取值可用两侧值夹住，故对任意实角也成立。积分得到 (3)。

第二项非负量是 $W(t,\epsilon)$。若把实角 $h\epsilon$ 中的 $h$ 按支于 $[h_1,h_2]$ 的有界密度抽取，则两侧 $W_{h\epsilon}$ 的平均至多是常数乘 $W(t,\epsilon)$。这一项须用密度支配，(3) 自身并未控制单个角上的作功。

## 同一张表的斜率

存在只依赖已固定试验和模型的常数，使得在 (2) 的参数范围内
$$
 \boxed{\quad
  \partial_t M(t,\epsilon)-c A(t,\epsilon)
      \ge \tfrac{\pi}2 G_v(t)+\tfrac{\pi}2 W(t,\epsilon)+p Z(t,\epsilon)
               -C\epsilon^{1/32}B(t).
 \quad}                                                            \tag{4}
$$
用[双半径角输运 (2)](../modular/angle.md#真实格点读数)的速度 $c$。先把时间平移和开角变化的有限增量按 $\varphi,\chi$ 平均，再取导。$H_\epsilon$ 的角导数由幂积分的变上限给出，紧半径和正开角紧段内由[力上界](../modular/pivot.md)支配。时间导数可移至 $\varphi$。原输运中的修正 $K\Sigma L_\epsilon^*$ 在这两项导数所付的绝对代价至多为
$$
 C p\epsilon^{2/3}\int (|\varphi'|+\varphi)(u-t)
                    \int\Sigma Y(u+\xi,u+\zeta)\,d\chi\,du
        \lesssim p\epsilon^{2/3}B(t),
$$
由[原始函数的两项界](../modular/variation.md#幂平均)。余下的 $p\epsilon^{1/8}$ 费用由 $Q$ 支付。最后 $Y_\epsilon^{\rm ret}\ge F_v-L_{\epsilon,v}$，用 (2) 即得。在有限增量右侧取极限可用时间窗平移和幂积分的变上限，作功项有力上界，$Z_\epsilon$ 由 $Y$ 控制。故 (4) 对每个中心成立，$M$ 在开参数区间为 $C^1$。

取任意 $v_k\downarrow0$，不要求几何速度。设 $0<\eta\le\epsilon_*$ 且
$$
 \epsilon_k(t)=\eta v_k^{16}B(t)^{-40},\qquad M_k(t)=M(t,\epsilon_k(t)).
$$
由于 $|\partial_t\log\epsilon_k|\le40\delta<c/2$，
$$
 \boxed{\quad
 M_k'(t)\ge\tfrac{\pi}2 G_{v_k}(t)+\tfrac c2 A(t,\epsilon_k(t))
         +\tfrac{\pi}2 W(t,\epsilon_k(t))+p Z(t,\epsilon_k(t))
         - C\eta^{1/32} v_k^{1/2}.
 \quad}                                                            \tag{5}
$$
事实上 $\epsilon_k^{1/32}B=\eta^{1/32}v_k^{1/2} B^{-1/4}$。全部开角缩小所付的代价已从 (4) 中的 $cA$ 扣除。用 $\log B(t)\le\log B(0)+\delta t$，每个固定 $k$ 的 $e^t\epsilon_k(t)$ 趋无穷。若希望取对角时角仍含许多格，可提高各表开始的时间。

这里可令 $G_v$ 改为 $G_v-C_0'$，同时在 $M_k$ 上扣去 $\pi C_0/2$，$C_0$ 为与 $k$ 和开角无关的 $C^1$ 函数。(3) 里的实角试验也须扣去同一个量。后续所需的共终上界、同场端点差应针对修正后的读数陈述。

## 用未来一侧的稀疏读数给共同上界

上述包络 (1) 有限时，还能对所有开角和原始标签给出局部上界。固定 $a$ 和 $d>a+2$，令
$$
 B_+(t;d)=1+\int_{t-d}^{\infty} e^{-(s-t)/6}Q(s)\,ds .
$$
在 $Q$ 中包含[固定切点扫掠](../modular/anchor.md#结论)固定取 $b=\epsilon_*$ 所需的 $V$ 及其有限次固定平移，或把 $d$ 增至覆盖这些位移。后者可避免改变 $Q$。存在固定 $d$ 使所有足够大的 $t$ 满足
$$
 \boxed{\quad
   \sup_{\substack{|\xi|,|\zeta|\le a\\0<\epsilon\le\epsilon_*}}
                  H_\epsilon(t+\xi,t+\zeta)
                    \ \le\ C B_+(t;d).
 \quad}                                                            \tag{6}
$$
不再要求整个过去的均值有界。这里 $\epsilon_*$ 固定，常数可依赖它。右边的 $1/6$ 用了两半径试验的对称性。

先对 $t+[0,\ell]$ 中独立均匀的两份对数半径作平均，$\ell=\log2$。记 $F(t)$ 为 $M_b$ 的平均，$w(t)$ 为单侧 $W_b$ 的平均，$b=\epsilon_*$。取足够大的固定 $D$，$L(t)=1+\int_{t-D}^{t+D}Q(s)\,ds$。由[固定切点的上界 (1)](../modular/anchor.md#结论)及[半径变分](../modular/angle.md#半径方向)，
$$
              F(t)\le C L(t)+12\pi w(t),\qquad
              F'(t)\ge 2\pi w(t)-C L(t).
$$
确实两半径比在 $[1/2,2]$，$M_b\le U_b$。圆盘余项的差只付其导数在固定长度内的积分，扫掠项 $A_b$ 用[固定开角上界](../modular/top.md#对单个开角)中的 $(r,R)\mapsto(r,r+R)$ 换元，$b^{-2}$ 是固定常数。变分中的 $G_b$ 由 $X,Y$ 和单肩 $U_{2b}$ 支付，两侧作功的平均相同。$F$ 局部绝对连续，不等式按几乎处处理解。

故 $F'-F/6\ge-C L$。由[水平力](../modular/pivot.md)和 $D_*'=\pi(Y-X)/r$，$|F(t)|\lesssim P_{\lfloor t/\ell\rfloor+O(1)}$ 对大 $t$ 成立。$Q$ 包含每级的 $H_j$，所以 (1) 保证该上盖至多为 $C B(0)e^{\delta t}$。乘 $e^{-t/6}$ 积到无穷，末端为零，得到
$$
      F(t)\le C\int_t^\infty e^{-(s-t)/6} L(s)\,ds .
$$
最后 $H_\epsilon\le M_b$，从各原始标签分别向上走到 $t+a+[0,\ell]$ 中任一标签。由[单半径变分 (1)](../modular/fillet.md#公式)，负的偏导数部分仅由当前一侧的 $X,Y$ 和 $U_{2b}$ 控制，作功非负。故原值至多为新值加 $C L(t)$，允许加大 $D$。再对两个新标签取均匀平均，用上式即得 (6)。对给定紧支时间窗还可直接取平均，只须增大 $d$ 和常数。

特别地，$\liminf_{t\to\infty} B_+(t;d+1)<\infty$ 就给所有表共同的共终整数上界，取其附近的整数即可。若已知 $\liminf P_n/n<\infty$ 和 (1)，这个稀疏条件自动成立。沿 $P_k=O(k)$ 的前缀，在 $[k\ell/4,k\ell/2]$ 对 $t$ 取平均。积到 $k\ell$ 的部分以 Fubini 估计，均值有界，余项至多为 $C B(0)e^{-(1/12-\delta)k\ell}$。这一推论中使用的未来权比选角包络中的权衰减得快，故不要求稀疏中心的 $B$ 本身有界。
