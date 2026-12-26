# 未动侧的格点一访必取到上界

**研究推导，待复核。** 在[格点二荷的两种类型](point.md)中，末图一访相对本点总量很小的第二类仍可能有权。这里在未动侧把它一并处理。真实时间插在开侧的一枚点上，用一次反射把这一点的抽样测度与格点体积比较。这样[一阶和二阶的联合式](../duplicate/polar.md)里的反号配对就能由末图相对二点逐格算出。

## 结论

取三维零场最近邻单位球面、固定有限 $N\ge3$，在偶周期磁化率端点取该温度的周期热力学极限。假设 W，用[宽二荷纪录和磁链](../tensor/apply.md#结论)上 $3/2<\rho<2$ 的共同子列，先热力学后格距。取光滑紧支非负非零的体窗 $w,F$，主桥 $w\to F$。磁窗含 $1/(R^3\sqrt{g_R})$，$F$ 按初图单轴方差一规范，$m_R=R^3 b_R$。用[格点页](point.md#设置与记号)的其余记号，时间 $T_x$ 不除以 $m_R$，$\omega$ 表主桥真实前缀，$i$ 是当前点，$q,p$ 为当前、末图。对 $b,c$ 为任意固定的光滑磁窗，先取在 $[0,F]$ 内。
按任意真停法，要求成功时尚未读完，已走位置及活动点在 $\{x_1\le0\}$，$w$ 紧支于负开侧。允许停留内切口。$K$ 是正开侧的任意定标紧集。置
$$
       B_x(b,c)=\tfrac12\langle z_x^2\bar z_b\bar z_c\rangle_q,\qquad
       C_x(b,c)=\mathbb E_\omega\tfrac12
                         \langle z_x^2\bar z_b\bar z_c\rangle_p ,
$$
$z=s^1+\mathrm i s^2$ 含实际半径，$L(b)=V_q(i,b)/V_q(i,F)$，$d=(V_q(F,F)-1)_+$，$m_x(b)=\mathbb E_\omega[T_x b_I/F_I]$。则在成功部分，
$$
   \boxed{\quad
      \frac1{m_R}\sum_{x/R\in K}
       \big|B_x(b,c)-C_x(b,c)
                   -d L(b)m_x(c)-d L(c)m_x(b)\big|
                                  \xrightarrow{\Pr}0 .
         \quad}                                                      \tag{1}
$$
特别把一枚光滑非负时间窗 $v$ 支在正开侧，有
$$
  \int L(v)\,d\mu^q_{F,F}
    =\alpha\int v\,p_F^2
           +2d\,\mathbb E_\omega L_{\sigma,\zeta}(v)+o_{\Pr}(1).     \tag{2}
$$
这里单独在当前图开一条未归一桥，左侧 $L(v)$ 指其定标时间，右侧是真主桥停下到寿命的定标时间。$p_b=G*b$，$G$ 是初图磁核极限。此式把[一访夹逼](../overlap/heat.md#结论)的上界改成等式。

先只证 $d\ge\delta>0$ 的 (1)，并假设 $F$ 在 $K$ 附近为正，另满足下文所需的支配，末尾撤去这些要求。

## 一次反射使真时间的抽点服从体积控制

在已走侧与 $K$ 之间选一张整格镜面 $\theta$，与两者均有固定的定标间隙。增大 $F$ 的支撑以保证 $\theta w\lesssim F$，另取一枚光滑非负非零体窗 $g\le F$，支在 $\theta$ 的开对侧，离该面及 $K$ 有正定标距离。以 $\mathbb P_0$ 表主桥的概率，对任何报告事件列 $E_x$，有
$$
   \boxed{\quad
       \frac1{m_R}\sum_{x/R\in K}
             \mathbb E_0[\mathbf1_{E_x}m_x(g)]
             \ \lesssim\ \left(R^{-3}
                    \sum_{x/R\in K}\mathbb P_0(E_x)\right)^{1/2}.
         \quad}                                                     \tag{3}
$$
事件只在成功报告上取。这里及以下的有限列估计先在足够大周期盒使用，保证所需的无筛选矩界。

在 $\mathbb P_0$ 的定义中恢复主桥质量。左侧单个期望就是以 $g$ 为终窗的普通桥在 $E_x$ 下过 $x$ 的时间积分。取两根实轴 $X,Y$，均乘 $\sqrt2$。按[镜面前缀](../replica/witness.md#给前缀同时改纵场)在零场留下一枚 $X$ 色的活动腿，与
$$
                           X_x Y_x Y_g
$$
作配对。两色唯一容许的接法在 $x$ 切开路径，所以这就是同一积分。
前缀反射范数的平方至多是 $\mu_{w,\theta w}(E_x)$，因为拼合两臂后只保留一端的筛选。停留内的真实切口亦可按[前缀反射](../duplicate/unswept.md)的实际时间证明处理，或先把停时推到下一枚有限网格时刻，再在固定图上加密。由于 $\theta w\lesssim F$，该上界至多是 $C\mathbb P_0(E_x)$。另一侧的反射范数至多 $C b_R$，因为 $X_xY_x/b_R$ 是一枚非对角张量，展开 $Y_g$ 及其反射以后四个中心一致分离，直接用[分离磁链](../tensor/apply.md#结论)。反射 Cauchy 后再对位置用一次 Cauchy 即为 (3)。

由[真实时间处的极点 (1)](pole.md#在主桥余段按格点取时间的终窗比)，$m_x(g)$ 可以在上述总和中换成 $m_x(F)\,p_g(x/R)/p_F(x/R)$ 加趋零误差。该比在 $K$ 上有正底。故任何关于 $\mathbb P_0$ 乘格点体积 $R^{-3}$ 而言可略的坏集，在按 $m_x(F)/m_R$ 抽点时也可略。这一步只使用一枚二荷，未把 $b_R$ 换成通常较大的 $g_R$。

## 一阶格点响应

写
$$
     A_x=V_q(x,F)+V_q(i,x)/V_q(i,F),\qquad
                      U_x=B_x(F,F)+C_x(F,F)+m_x(F).
$$
在 $\mathbb P_0$ 乘格点体积的意义下，$A_x/\sqrt{g_R}$ 紧。事实上 $F$ 在 $K$ 附近有正底，故
$$
   \frac1{R^3}\sum_{x/R\in K}\frac{A_x}{\sqrt{g_R}}
                   \lesssim V_q(F,F)+1 .
$$
右侧依概率有界。按[末图相对整行 (6)](../overlap/relative.md#支配窗以下及真点起步)，对固定非负体窗 $b\le F$，
$$
 \frac1{R^3}\sum_{x/R\in K}
       \mathbb E_\omega\left|
                  \frac{V_p(x,b)}{\sqrt{g_R}}-p_b(x/R)\right|
                                     \xrightarrow{\Pr}0 .           \tag{4}
$$
这里直接用该页在末时的结论，取空间 Cauchy 及一次均值后才使用条件平均。于是按 $\mathbb P_0$ 乘格点体积，逐点可用
$$
  \frac{\mathbb E_\omega[\chi_b V_p(x,b)]}{\sqrt{g_R}}
               -L(b)p_b(x/R)\longrightarrow0,\qquad \chi_b=b_I/F_I.
$$
以 $b=F$ 代入，因 $\mathbb E_\omega V_p(x,F)\le V_q(x,F)$，还得 $A_x/\sqrt{g_R}$ 依概率有正底。上述各项都由 (3) 传到以 $m_x(F)/m_R$ 加权的测度。

## 两种方向不会重合

现在用[格点二荷](point.md#结论)中以 $U_x/m_R$ 加权的聚点。以 $B,C,m$ 表相应的归一极限。若 $C(F,F)>0$，已有
$$
                      B(b,b)-C(b,b)=2d L(b)m(b).                    \tag{5}
$$
若 $m(F)=0$ 且 $C(F,F)=0$，同页上界会给 $B(F,F)=0$，与归一矛盾。

在剩下的 $C(F,F)=0,\ m(F)>0$ 上，(3)–(4) 适用，因为先限 $m_x(F)/U_x$ 有正底再放开即可。按[直接桥一阶式](../duplicate/polar.md#结论)，有实线性式 $\lambda$ 满足
$$
             \lambda(b)B(b,b)=2d m(b)J(b,b),\qquad
          J(b,b)=\lim\frac{\mathbb E_\omega[\chi_b V_p(x,b)]}{A_x}.
$$
加入 $\xi=\lim x/R$ 及 $a=\lim A_x/\sqrt{g_R}$ 的读数，得
$$
       0<a<\infty,\qquad J(b,b)=a^{-1}L(b)p_b(\xi),\qquad
                m(b)=m(F)p_b(\xi)/p_F(\xi).
$$
这些是多项式恒等式，对有限线性组合按共同极化使用。令 $P(b)=p_b(\xi)$。可在可数测试表中确保 $P/L$ 在非负窗上无界，见[与主桥预报的分离](pole.md#与主桥的预报分开)。所以 $P,L$ 线性无关。

这样 $\lambda B$ 是 $L P^2$ 的严格正倍数，故 $B$ 至少含一份 $P$。于是 $2d Lm-B$ 也含一份 $P$。后者半正定，只能是 $cP^2,\ c\ge0$，因为一个实线性式在整个空间上与 $P$ 同号就必为其非负倍数。又 $B$ 在非负窗上非负，故 $c>0$ 与 $P/L$ 无界冲突。形式上可先在每张含 $F$ 的有限测试表上作分解，$c$ 总由 $F$ 处的值决定，再增添用于检出无界比值的窗。这就给出 (5) 的剩余情形。按总权截断及极化得到 (1)。

## 放开窗与上冲门槛

取任意固定的大窗 $\widetilde F$ 支配 $F$ 并在所需紧区有正底，保持原来的真实停法。按[大窗还原](pole.md#与主桥的预报分开)，高根部分的式子传回原窗。对 $d$ 趋零的部分可以直接用格点证明的低次情形。确实若聚点中 $d=0$，则[格点式 (4)](point.md#格点系数极限)里 $D$ 恒为零，因为此时从原图沿正荷插入两枚后没有额外根。反号插入用正源 $F$、负源 $\mathrm i b$，记 $H=H(F;b,b)=C(b,b)$，与该页 (5) 同一实部比较给
$$
                (1-\lambda C(b,b))(1-\lambda B(b,b))\ge0
                                  \qquad(\lambda\ge0).
$$
所以 $B=C$，包括 $C(b,b)=0$ 的情形。在此处要先对非负 $b$ 取值，此时 $B(b,b)$ 非负，随后再极化。这说明按原窗本身也包含趋零的上冲部分，完成 (1)。最后乘 $v(x/R)$ 并求和，条件末图一访用[从末图传回的系数](../overlap/heat.md#从末图传回的两份系数)，即得 (2)。\n\n(3) 只在有留侧时使用，尚未将逐格等式推广至被前缀围住的内点。\n