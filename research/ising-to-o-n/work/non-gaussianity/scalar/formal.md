# 先取格距的正二次倾斜与留侧占用

**研究推导，待复核。** 用[单侧场](sweep.md)的 W、牛顿平台、可积纪录、$N\ge3$。本页将[共截断的 Wick 比较](../rotation/truncate.md)接到[留侧桥的全部标量占用](interior.md)。只需[连续极限的指数半径](../frequency/residual.md#阶乘增长)。不假设格点有统一的小正指数矩。

## 结论

$D$ 是开坐标半空间，$h$ 非负、非零、光滑紧支于 $D$，$p=G_Dh$，纵场为 $tX_{f_\epsilon}$，$f_\epsilon$ 由 $h$ 按[贴面扫掠](sweep.md#将负电荷放在面附近)制作。$v\ge0$ 光滑紧支于 $\{h>0\}$，$g$ 是任意非负光滑紧支内窗，$0\le l\le C_0 h$ 光滑，$\mathcal A$ 表示实际步列严格留在 $D$。$\Gamma$ 是给定的固定条数普通桥表，端窗可在任一侧，$q$ 为末图。取限顺序为热力学、格距，再令 $(t,\epsilon)\to(\infty,0)$。则任意 $\lambda\ge0$ 有
$$
 \boxed{\quad
     \int\left|\int_{\mathcal A} e^{-\lambda L(v)} d\mu^q_{gl}
                 -\langle g,(G_D^{-1}+\lambda\alpha v)^{-1}l\rangle
          \right|\,d\Pi_\Gamma\to0 .
       \quad}                                                        \tag{1}
$$
这里 $L(v)$ 为实际定标时间。因而[半空间穷竭](visible.md)中的标量占用、各内移平面的实际命中和可见时空连续性也不再需要该页另列的格点指数假设。

写 $C=G_D$。本页小参数 $u>0$，记
$$
   G_u=(G^{-1}-u\alpha v)^{-1},\quad C_u=(C^{-1}-u\alpha v)^{-1},
     \qquad h_u=h-u\alpha vp\ge h/2,\qquad C_u h_u=p .
$$
取两条横色 $Y,Z$，带 $\sqrt2$，$D_R=D_R(v)=(Y^2-Z^2)(v)/2$，含实际单位 $1/m_R$。同一记号用于末图，平方按该图的实际半径算。$D_\infty$ 为零场格距极限的该读数，$M(u)=\mathbb E\exp(uD_\infty)\ge1$。在任一固定纵场中，$Y,Z$ 的磁窗及 $D_\infty$ 在格距极限都保持同一联合律。

## 给定面后的协方差

本节固定 $\epsilon,t$，另加 $sY_g$ 或 $\delta U_R$，其中
$$
    U_R=\sum_{i<j} g_i g_j Y_iY_j,\qquad
      g_i=g(i/R)/(R^3\sqrt{g_R}),\qquad
           0\le Y_g^2/2-U_R\le\sum_i g_i^2=o(1).
$$
取 $s\ge0$ 固定，或 $\delta\ge0$ 充分小，下文 $s\delta=0$。取 $K$ 为非负偶数，记 $T_K(x)=\sum_{j=0}^K x^j/j!$，在零场上放非负密度
$$
      \mathcal W_K=
        \exp(tX_{f_\epsilon}+sY_g+\delta U_R)\,
                                    T_K(u D_R/2)^2.
$$
$P$ 表示零场给定周期两镜面真自旋后的条件期望，$\operatorname{Cov}_K$ 用 $\mathcal W_K$ 倾斜后的条件律。对于任意非负光滑紧支内窗 $l,w$，
$$
 \begin{aligned}
 &\lim_{K\to\infty}\lim_R
  \frac{\mathbb E_0[\mathcal W_K
               \operatorname{Cov}_K(Y_l,Y_w\mid\xi)]}
       {\mathbb E_0\exp(tX_{f_\epsilon})}\\
 &\quad=M(u)\,\frac{\exp(s^2G_u(g,g)/2)}{\sqrt{1-\delta G_u(g,g)}}
      \left[C_u(l,w)+
                  \frac{\delta C_u(l,g)C_u(g,w)}{1-\delta C_u(g,g)}
      \right] .                                                     \tag{2}
 \end{aligned}
$$
迭代极限允许内层换成上下极限。$u,\delta$ 的小量门槛可不依赖 $\epsilon,t$。

格距极限中，按[独立余项 (1)](../frequency/residual.md#等式)，有
$$
       D_\infty=
       \tfrac{\alpha}{2}\int v({:\mathcal Y^2:}-{:\mathcal Z^2:})
                                                  +E(v),
$$
且 $E(v)$ 连同镜像独立于全部高斯磁场。对固定 $K$，权本身和带任意固定多项式的权在所需固定低阶范数下可通过格距极限，用磁窗次高斯和格点张量的各**固定**高矩。随后令 $K\to\infty$，只在极限模型中用 $|T_K(x)|\le e^{|x|}$ 及连续指数半径。两个镜面反射的乘积也同样。因而在极限的计算中可直接用 $\exp(uD_\infty)$。余项与镜像不必彼此独立。

在极限高斯磁场上，给定镜面后按真二次指数完成平方，$Y_l,Y_w$ 的协方差为 (2) 方括号中的 $C_*$，条件均值 $m_l,m_w$ 为面上仿射高斯量。整图归一因子除去纵场后为 (2) 方括号以前的量。完成平方可先在有限维磁二次型上计算，随后按紧支 Hilbert–Schmidt 逼近和指数矩取限，见[条件磁协方差](moment.md#条件磁协方差)。下面说明为何对格点条件化也可如此计算。

以本侧的磁窗和常数 $b_{l,j},b_{w,j}$ 分别在高斯二阶范数下逼近 $m_l,m_w$。可用[单侧逼近](../polar/box.md#一个半空间)。在格点置 $B_{l,j}=Y_l-P b_{l,j}$，对 $w$ 同样。则
$$
 \lim_{j\to\infty}\limsup_{K\to\infty}\limsup_R
             \|P(\mathcal W_K B_{l,j})\|_2=0 .                     \tag{3}
$$
确实把 $P b_{l,j}$ 换成 $b_{l,j}$ 的二阶误差，在取限后由 $b_{l,j}$ 到其高斯面投影的距离控制，用[半空间磁预测](../reservoir/defect.md#同一个有界密度)及磁矩插值。乘上 $\mathcal W_K$ 仍可如此换，先格距、再 $K$ 时其固定低阶范数一致有界。换后条件期望平方就是本侧变量与镜像的配对，按前面的取限顺序，在极限中分离出有限的 $E(v)$ 及镜像指数。高斯磁场给定面后两侧独立，取 $j\to\infty$ 时两侧的中心项在各自加权下条件均值都为零，故得 (3)。同样地
$\mathbb E_0[\mathcal W_K B_{l,j}B_{w,j}]$
除以纵场归一因子后趋于 (2) 右端。

最后条件协方差还要扣掉两均值的乘积。对任意 $\eta>0$，约定分母为零时比值取零，有
$$
 \mathbb E_0\frac{|P(\mathcal W_K B_{l,j})|^2}{P\mathcal W_K}
 \le\eta^{-1}\|P(\mathcal W_K B_{l,j})\|_2^2
         +\eta^{1/2}\big(\mathbb E_0[\mathcal W_K B_{l,j}^4]\big)^{1/2}.
$$
后项先在 $P\mathcal W_K<\eta$ 上用条件 Cauchy，再用该处的总权不超过 $\eta$。由 (3) 和最后送 $\eta\downarrow0$，乘积误差趋零。这证明 (2)，无需截断多项式的逆矩。所用极限中的高斯和张量小指数界均在固定 $\epsilon,t$ 后处理，最终 (2) 不含这两参数。

## 逐阶取限的桥表

在带纵场的原图上，给有限张编号普通桥表，允许逐条指定留侧、两端权及有界路径筛选 $F$。记整个未归一积分为 $d\Pi$，末图为 $q$，所有指定桥在 $v$ 上时间的和为 $W$。在同一子列对每个固定阶数取限。定义两种**先取系数极限再求和**的读数
$$
 \begin{aligned}
    Q_u(F)
      &=\sum_{a\ge0}\frac{u^a}{a!}
                           \lim\int F W^a\,d\Pi ,\\
    \widetilde Q_u(F)
      &=\frac{1}{M(u)}
          \sum_{a,b\ge0}\frac{u^{a+b}}{a!b!}
               \lim\int F W^a\langle D_R^b\rangle_q\,d\Pi .
 \end{aligned}                                                       \tag{4}
$$
$F$ 及路径表可随格距，若需再取子列只保留证明中所用可数项。$W$ 还可只对指定的一部分桥求和，届时特别注明。空表读数都是一。奇数 $b$ 时末图因子为零，偶数 $b$ 时展开成带正偶数时间标记的被动圈。逐阶正性给出
$$
          0\le Q_u(F)\le M(u)\,\widetilde Q_u(F)\quad(F\ge0).
                                                                    \tag{5}
$$
特别是右端的代价与指定的桥数无关。

说明共同收敛半径。给所有桥端同一正窗 $B$ 作上包络，放开全部配对和路径限制。第 $r=a+b$ 阶两下标的全部正项带相应二项式系数之和，由原图
$\langle Y_B^{2j}D_R^r\rangle$
上控，$j$ 为桥数。事实上把所有磁腿染作 $Y$，实张量 $\operatorname{diag}(1,-1)$ 只用横平面。开放链每次标签给一枚时间，闭圈迹在正偶阶为二，奇阶为零；不抽出任何额外纵源。给定桥的指定配对只是其中一项。见[绝对矩的半径](damped.md#绝对矩的半径)。格距极限后的控制是
$$
                 C_{j,B}\, r!\, C_v^r .
$$
由 Cauchy 对磁窗取 $4j$ 阶矩、对张量取 $2r$ 阶矩即可，故 $C_v$ 不依赖 $j$ 或端窗。其它固定次数的磁腿或时间只移动固定阶数。对于增添任意多条 $g,g$ 桥的级数，若系数按磁指数 $e^{sY_g}$ 或 $e^{\delta Y_g^2/2}$ 展开，则总上界同样只在**格距极限**读
$\mathbb E[\mathcal Y_B^{2j} e^{s\mathcal Y_g+\delta\mathcal Y_g^2/2+u D_\infty}]$
的正项，取略大的参数即可统一去尾。此处只需 $s\delta=0$。

下文 (4) 中每条普通桥都付时间，另行给定的外表 $\Gamma$ 可以不付时间。对 $Q_u$ 或 $\widetilde Q_u$，投掉一条 $g,h_u$ 留侧桥等价于乘
$$
                         C(g,h)=C_u(g,h_u).                          \tag{6}
$$
允许保留其余给定桥的一切有界读数。这里先证明 (6)，独立于共截断比较。

给定其它普通桥及固定条有偶数枚时间的被动圈，写联合测度为 $d\Theta$，当前表 $q$。在[指定终窗 (4)](lifetime.md#在对侧的强势之外加一份内势)中把内势取为 $\lambda v$，$\lambda\ge0$。这个负轴公式允许上述 $\Theta$，见[裸权证明](interior.md#裸的正时间权)第一段。该步只用[给定圈的负轴相消](damped.md#负轴)，固定阶时间比较及[撤去对侧的低尾](sweep.md#从时间到格步)，未用格点小指数。故对 $r\ge1$，在零点作 $r$ 次右差分，得到
$$
 \int_{\mathcal A}\frac{L(v)^r}{r!}\,d\mu^q_{g h}
    -\alpha\int_{\mathcal A}\frac{L(v)^{r-1}}{(r-1)!}\,d\mu^q_{g,pv}
                        \longrightarrow0
                     \quad\text{于 }L^1(d\Theta).                   \tag{7}
$$
多一阶的余项按固定矩截尾即可。零阶为 $C(g,h)$。在 (4) 的每个固定阶，先把被动圈和其余桥读完，保留其上已有的时间幂，再用 (7)；这些权可先截断，用高一阶矩去尾。被动圈可先读是因为裸时间配分只看全部扣量之和。将 $h_u=h-u\alpha vp$ 分开后，恰有 (7) 的相消，零阶投影给 (6)。最后用共同半径求和。这是 (6) 对两种读数都成立的原因。

## 在形式倾斜下加一条长边

以下 $A(l,w)$ 表 $\widetilde Q_u$ 的一条 $l,w$ 留侧桥，$V(g)$ 表一条不限制的 $g,g$ 桥，星号表在同一张表上指定这两条桥，$A_2(l,g;w,g)$ 表两条都留侧。放开一条 $g,g$ 桥时，$V(g)=G_u(g,g)$，由 (4) 逐阶等于
$\mathbb E[\mathcal Y_g^2 e^{uD_\infty}]/M(u)$。

用[共截断比较 (1)](../rotation/truncate.md#结论)于 $l,w$ 端。乘回基准图相对于只含纵场图的配分比，令绝对值内协方差换为本身，将协方差一边按 (2) 取限并除以 $M(u)$。记另一边的极限读数为 $\mathcal B(s,\delta)$。则
$$
 \mathcal B(s,\delta)\ \ge\
   \frac{\exp(s^2G_u(g,g)/2)}{\sqrt{1-\delta G_u(g,g)}}
      \left[C_u(l,w)+
           \frac{\delta C_u(l,g)C_u(g,w)}{1-\delta C_u(g,g)}\right] .
                                                                    \tag{8}
$$
具体地，比较中的标记路严格留侧，在 $\delta U_R$ 时允许走新增的标量边。它乘以截至 $K$ 阶的实际 $uL(v)$ 指数，末图乘 $T_K(uD_R/2)^2$ 的物理积分。本节只用比较在**每个固定** $\epsilon,t$ 先格距、再 $K\to\infty$ 时的误差趋零。随后再让 $(t,\epsilon)\to(\infty,0)$。

为说明 (8) 左端确实可用 (4)，先在固定 $K$ 展开 $sY_g$ 或 $\delta U_R$。所有剩余磁腿都是 $Y$，故在 $\delta U_R$ 中也只用不同格点间的正项。若新增边被标记路走过，其 $Y$ 色权和标量权相同，切开给两段普通路，分配时间后的和仍是整路时间。其余所有 $Y$ 腿在余图按实磁配对求和。各项非负，因未被磁腿使用的张量只出偶圈。放开标记路的限制即由同一份全磁矩上控，先对每个固定总张量阶和固定 $K$ 取格距极限，磁指数尾用固定高矩与略大参数处理。随后增加 $K$，标记路和余图的截断各系数不超过完整指数相应系数，在每个固定阶最终取等。由 (4) 的磁指数上界可逐阶去尾。最后这份界与 $\epsilon,t$ 无关。上述步骤没有在格距取限以前给格点张量作正指数求和。

因此零参数及两个低阶展开是
$$
 \begin{aligned}
       \mathcal B(0,0)&=A(l,w),\\
       \mathcal B(s,0)&=A(l,w)+\tfrac12s^2 A(l,w)\star V(g)+O(s^4),\\
       \mathcal B(0,\delta)&= A(l,w)
                  +\delta\big\{\tfrac12 A(l,w)\star V(g)
                                         + A_2(l,g;w,g)\big\}
                  +O(\delta^2).
 \end{aligned}                                                       \tag{9}
$$
第一条新增长边未被标记路使用时，给余图磁平方的一半；用在路上时按实轴单位对两个端点求和，给两条留侧桥，见[长边单次项 (6)](../longitudinal/edge.md#一条带标量上界的长边)。在每个固定张量阶 $r$，被略去的同点项由
$\sum_i g_i^2\langle Y_lY_wY_i^2D_R^r\rangle$
的正项控制，$|Y_i|\le\sqrt2$，用固定高矩即可见趋零。然后仍用上述完整级数上界去尾。

## 分拆与去掉被动圈

对 $l,w\le C_0 h_u$ 先用 (8) 的零参数，得 $A(l,w)\ge C_u(l,w)$。在 $h_u,h_u$ 用 (6) 取等，把两个窗分别拆开即可知 $A(l,w)=C_u(l,w)$。再比较 $s^2$ 系数，得
$$
                       A(l,w)\star V(g)\ge C_u(l,w)G_u(g,g).
$$
在 $h_u,h_u$ 取等仍用 (6)，故各分拆取等。最后比较 $\delta$ 系数，得
$$
                 A_2(l,g;w,g)\ge C_u(l,g)C_u(w,g).
$$
对 $h_u,h_u$ 连用 (6) 两次取等，故又在全部分拆项取等。这里 $g$ 不用受控，$h\le 2h_u$。全过程只用了各级数在零点取等后的右侧比较。

现在取 $g\not\equiv0$。按 (4) 给 $n$ 条 $g,h_u$ 留侧桥，每条除以 $C(g,h)$，两种读数各记为 $Q_{u,n},\widetilde Q_{u,n}$。两者都由 (6) 可交换且投影一致。给每条加读 $B_i=l(z_i)/h_u(z_i)$，$z_i$ 为实际终点，分母为零时置零。单条均值在 $\widetilde Q_{u,n}$ 为 $\beta=C_u(g,l)/C(g,h)$，异编号的乘积均值为 $\beta^2$。这两式分别由 $A$、$A_2$ 的取等得到，其中 $A(l,g)$ 在 $g$ 任意时用 $A_2(l,g;h_u,g)$ 和 (6)。令 $\bar B_n$ 为经验均值，由 (5) 得
$$
          Q_{u,n}[(\bar B_n-\beta)^2]
              \le M(u)\widetilde Q_{u,n}[(\bar B_n-\beta)^2]
              \le C_1 M(u)/n .
$$
只从 (4) 的固定阶取限构造这些正线性读数，也可用 Cauchy，因为每一份非负平方均有非负读数。

在 $Q_{u,n}$ 末图按**原纵场**再读给定普通桥表 $\Gamma$，不加时间权，保留其任意 $[0,1]$ 筛选。末图读数的二阶矩按 Jensen 至多由额外固定阶横色磁矩控制，用固定大窗放开指定配对。将这些磁矩先写成固定条普通桥，再投掉 $n$ 条 $g,h_u$，由 (6) 得到与 $n$ 无关的上界。若只给第一条读 $B_1-\beta$，可交换性允许换成 $\bar B_n-\beta$，故绝对积分至多为 $O(n^{-1/2})$。而此读数在每个固定 $n$ 上，又由 (6) 恰等于只给一条桥时的读数。令 $n\to\infty$ 得零。

换言之，对任意这类筛选 $F_\Gamma$，按 (4) 只给最后一条留侧桥计时，有
$$
     \sum_{r\ge0}\frac{u^r}{r!}\lim
       \int F_\Gamma\,d\Pi_\Gamma
               \int_{\mathcal A} L(v)^r\,d\mu^q_{gl}
          = C_u(g,l)\lim\int F_\Gamma\,d\Pi_\Gamma .               \tag{10}
$$
实际取限可以先保留所有有理小参数所需的可数个系数和筛选，依次抽取共同子列。固定 $u$ 后端窗依赖 $u$ 不影响 (6)，因只在投掉该条时展开 $h_u$，其余端窗视作固定。

最后在 $F_\Gamma$ 的联合正测度上保留 $L(v)$ 的分布聚点。固定矩通过极限，由 (4) 的共同半径，(10) 就是这个聚点的小正参数矩母函数。右边为参考 Dirichlet 布朗桥相应系数，按时序积分或 Neumann 级数计算。矩母函数唯一性给全部负参数读数。选择 $F_\Gamma$ 为所需差的正部或负部支撑指示，即得 (1)。

这里的关键顺序是先在格距极限中恢复带余图圈的级数比较，再由 (5) 只付一次 $M(u)$ 撤去所有余图圈。没有把物理格点正二次倾斜当作一致可积的概率族。
