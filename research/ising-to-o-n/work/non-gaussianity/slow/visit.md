# 一张经过筛选的末图在多数壳上有实质的一访

**研究推导，待复核。** 固定有限 $N\ge3$，三维最近邻铁磁球面，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变选态和 W。沿用[末图的约定](sheet.md#末图的约定)。允许旧路进入测试盒和任意花费不超过固定幂的筛选。所得是在同一份余图上重新开的普通桥，未指定它是原桥的一段。

## 结论

$R=2^n$。取共同的末图 $\mathcal G$，即扣完固定有限条普通桥的实际时间后的余图，或在它上面再按真实振幅抽取的条件 XY 图。无论哪种，令 $z$ 读其中一个平面的两实轴，已包含实际半径。初始端点是格点概率，混合总权至多 $R^{C_0}$，筛选后未归一质量至少 $R^{-C_0}$。对只读两根实轴全部自旋的任意非负函数 $H$ 有
$$
           \mathbb E_{\mathcal G}\langle H\rangle_{\mathcal G}
                                    \le C R^{2 C_0}\langle H\rangle .   \tag{1}
$$
在[共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)中将全部旧桥给这两根轴以外的块，仍至少剩一根轴，放开筛选并在该块逐条积分即可。右边在原图。若给定振幅后先在另一块读路且只改变所选平面振幅的边缘，只要其密度代价有固定幂上界，同一结论仍适用。

给定中心 $b$，固定 $\xi\in\mathbb R^3\setminus\{0\}$，$0<a<|\xi|_\infty/16$。每个二进 $s\le R$ 至多取一项，要求
$$
        b_l\le C_1(s/l)^\rho b_s\quad(1\le l\le s),\qquad
                            1<\rho<3/2 .
$$
写 $D_s=b+\lfloor s\xi\rfloor+Q_{\lfloor as\rfloor}$，$F_s$ 为 $D_s$ 的均匀概率除以 $\sqrt{g_s}$，$m_s=s^3 b_s$。给定 $\theta,M>0$，对充分大的最小尺度，有常数 $c>0,C<\infty$，使除概率 $O_M(R^{-M})$ 外，至多 $\theta n$ 项例外，其余满足
$$
      \boxed{\qquad
           V_{\mathcal G}(F_s,F_s)\le C,\qquad
         \mu_{F_s,F_s}^{\mathcal G}\{T(D_s)\ge c m_s\}\ge c .
       \qquad}                                                       \tag{2}
$$
这里 $\mu$ 是[实际时间普通桥](../traceaxis/active.md#普通链的绝对时间)，总质量为 $V_{\mathcal G}(F_s,F_s)=\langle|z_{F_s}|^2\rangle_{\mathcal G}$。还有一种局部版本。每个好项可在 $D_s$ 内一组预定的小格胞中选一个 $Q_r(o)$，$r\asymp s$，令 $f$ 为该格胞均匀概率除以 $\sqrt{g_r}$，则
$$
       \mu_{f,f}^{\mathcal G}
          \{c m_r\le T(Q_{\lfloor r/8\rfloor}(o))\le C m_r\}\ge c .
                                                                    \tag{3}
$$
因此在此小格胞的中心盒上可另加任意固定倍数的 $1/m_r$ 剂量，仍有常数量的普通桥在此真正花费 $m_r$ 量级的时间。常数允许依赖该倍数。对 $b$ 和格胞表可同时取多项式多个选择，预先增大 $M$ 即可。

## 一个有界斜率的读数

先在一张任意的有限球面图或条件 XY 图上，写 $z=Y+\mathrm i Z$，两实轴均未乘 $\sqrt2$。用[单格胞](double.md#结论)的 $f,\nu,F=z_f$，置
$$
       C_i=b_r^{-1}\sum_x\nu_x z_x^2,\qquad
       A_i=C_i\bar F^2,\qquad
       \phi_t(x)=\max(-t,\min(t,x)),\quad t>0 .
$$
读数取为
$$
       J_{i,t}=4\int_0^{2\pi}
                \Re(e^{\mathrm i\alpha}F)^2\,
                \phi_t\big(\Re(e^{2\mathrm i\alpha} C_i)\big)\,
                                                  \frac{d\alpha}{2\pi}.
$$
若 $|C_i|\le t$，则 $J_{i,t}=\Re A_i$。总有
$$
                    |J_{i,t}|\le 4\min(|A_i|,t|F|^2).              \tag{4}
$$
给每条普通桥置 $w=\sum_x\nu_x T_x/b_r$，再在扣完这条桥后的真实余图上读 $U=b_r^{-1}\sum_x\nu_x(Y_x^2-Z_x^2)$。由旋转对称性及[共同染色](../traceaxis/color.md#一份公共的底层测度)，
$$
       \langle J_{i,t}\rangle_{\mathcal G}
           =2\int\mathbb E_{\rm 余}\, h_t(w,U)\,d\mu_{f,f}^{\mathcal G},
        \qquad h_t(w,u)=\frac{\phi_t(w+u)+\phi_t(w-u)}2 .          \tag{5}
$$
确实在角积分里可只取零角。$2Y_f^2$ 的插入给一条指定给 $Y$ 的普通桥，在给定余振幅后原 $Y$ 平方比余 $Y$ 平方恰多 $T$，原 $Z$ 平方不变。余图上交换 $Y,Z$ 给 $U$ 的对称性。条件 XY 图用两根轴各一维作同一计算。

当 $w\ge0$ 时 $0\le h_t(w,u)\le\min(w,t)$。此外
$$
       h_{2t}(w,u)\ge h_t(w,u),\qquad
       h_{2t}(w,u)\ge\tfrac32 h_t(w,u)\quad(w\ge 2t).
$$
例如取 $u\ge0$，若 $w\ge2t$，两式中的正向项已经分别截在 $t,2t$。在 $w-u\ge0$ 时增量至少 $t/2$，在 $w-u<0$ 时保留的差至少加倍或原差为零。一般的单调性由 $w+|u|\ge|w-|u||$ 可知。因此
$$
      \tfrac32\langle J_{i,t}\rangle_{\mathcal G}
                       -\langle J_{i,2t}\rangle_{\mathcal G}
           \le\int_{\{w<2t\}}\min(w,t)\,d\mu_{f,f}^{\mathcal G}.     \tag{6}
$$
两种截断合用，左边的正下界能直接选出既不太短也不太长的时间。

## 格胞分组

每个 $s$ 内取 $H$ 组，每组 $L$ 个格胞，半径共同为 $r=r(s)$。$H,L$ 都是随后决定的大常数，与 $n$ 无关。要求所有格胞组成的整张表满足[双次读数 (1)](double.md#结论)中任意预定的小行和 $\epsilon$。格胞中心可沿 $D_s$ 中一条直线等距排放，在内部保留一半空隙。不同尺度的中心距至少为较大尺度的固定正比例。先令 $r\le\kappa s$，其中 $\kappa$ 足够小，行和便至多
$C_{\xi,a}(HL)^{3/2}\sqrt\kappa$，尺度间取几何和。

为使局部常数与 $\kappa$ 无关，固定 $\rho<\rho'<3/2$，在二进 $l\le\kappa s$ 中取 $l^{\rho'}b_l$ 最大处为 $r$。此时格胞满足指数 $\rho'$、常数 $2^{\rho'}$ 的纪录，且
$$
          (\kappa/2)^{\rho'}s^{\rho'} b_s
                       \le r^{\rho'} b_r
                       \le C_1 (r/s)^{\rho'-\rho}s^{\rho'} b_s .
$$
故 $r\asymp_\kappa s$。对所有这些格胞，记原图均值 $\mu_i=\langle A_i\rangle$，有
$$
                         c_0\le\mu_i\le C .                       \tag{7}
$$
上界来自[局部估计 (2)](double.md#同一格胞中的费用)。下界只需在 $x$ 附近两个普通端均取在格胞内一个完整的固定比例壳，再用[壳平均一访 (2)](../twoplane/regular.md#结论)。这些常数均不依赖 $H,L,\epsilon,\kappa$。

以下按 $N_0=H n$ 作为组数的单位。为方便可略去有界个最小尺度，使组数至多 $N_0$。组记作 $E$。我们要证对任给的小 $\eta>0$，可选 $L,t,H,\epsilon$ 及其它常数，使除概率 $O_M(R^{-M})$ 外，有一批组 $\mathcal E$，漏掉至多 $\theta N_0/4$ 个，且
$$
 \begin{aligned}
     & V_{\mathcal G}(f_i,f_i)\le C_*
                       &&(E\in\mathcal E,\ i\in E),\\
     &\frac1{N_0}\sum_{E\in\mathcal E}
        \left|\operatorname{av}_{i\in E}
                    (\langle J_{i,\tau}\rangle_{\mathcal G}-\mu_i)\right|
                                       \le\eta
                       &&(\tau=t,2t).
 \end{aligned}                                                       \tag{8}
$$
这里 $C_*$ 可以依赖 $L$。这个结论只对组平均提出要求。

## 将不同格胞的乘积传给共同末图

若非负原图读数 $X_j$ 在所有互异子表上满足
$\langle\prod_{j\in J}X_j\rangle\le B^{|J|}$，则对 $D>0$，
$$
   \left\langle\exp\big(D^{-1}\sum_j\min(X_j,D)\big)\right\rangle
                     \le\exp((e-1)B\,\#\{j\}/D).
$$
确实 $e^u\le1+(e-1)u$ 于 $0\le u\le1$。用 (1)、条件 Jensen 和 Markov，若表长至多 $K n$，则除概率 $O_M(R^{-M})$ 外，
$$
      \frac1{Kn}\sum_j\langle\min(X_j,D)\rangle_{\mathcal G}
                           \le 2B+C(M,C_0)D/K.                    \tag{9}
$$
组表用 $K=H$，格胞表用 $K=HL$。

各格胞普通磁窗的原图协方差阵有统一的算子范数上界，同胞用 (2) 的普通窗估计，异胞用[远处预测](../../continuity/prediction.md#结论)及行和。于是[平方指数矩](energy.md#多窗的有限图估计)及同样的转移给
$$
          \sum_i V_{\mathcal G}(f_i,f_i)\le C(M,C_0)N_0 L.
$$
故可按 $L,\theta$ 取 $C_*$，舍去至多 $\theta N_0/4$ 个含超界方差的组，得到 $\mathcal E$。相同论证在原来的 $F_s$ 表给 $\sum_s V_{\mathcal G}(F_s,F_s)\le C(M,C_0,\xi,a)n$，由普通壳行和与尺度间的 $O(\sqrt{s/S})$ 界，见[薄片的尺度比较](sheet.md#原图的尺度比较)，此处是固定厚度。由此先处理掉 (2) 第一项的 $\theta n/4$ 个例外。

在保留组中，(4) 和[单色高斯矩界](../amplitude/tilt.md#一根外腿的高阶相对估计)给
$\langle |J_{i,\tau}|^4\rangle_{\mathcal G}\le C t^4 C_*^4$。对 $X_i=|A_i|^2$ 用[双次读数 (1)](double.md#结论)第三式及 (9)，取 $D\ge 1+t^4 C_*^4$，再令 $H$ 足够大，得
$$
       \frac1{N_0 L}\sum_{E\in\mathcal E}\sum_{i\in E}
                          \langle |J_{i,\tau}|^2\rangle_{\mathcal G}
                                   \le C\quad (\tau=t,2t).          \tag{10}
$$
事实上对 $|J|^2\le16D$ 用 $16\min(|A|^2,D)$，其余用 $|J|^4/(16D)$。右边的常数与 $L,t,C_*$ 无关。

给定小的 $d_0>0$，一个组在实际自旋抽样中称为异常，如果
$$
   |\operatorname{av}_E Y_i|> d_0,\quad
   |\operatorname{av}_E(B_i-\langle B_i\rangle)|>d_0,\quad
                     \text{或某个 }i\in E\text{ 有 } |C_i|>t
$$
三者至少一项成立。前两项由[双次读数 (1)](double.md#结论)前两式对组表应用 (9)，用 $D=d_0^2$，异常的条件概率总和除以 $N_0$ 至多
$$
                 C(\epsilon^2+1/L)/d_0^2+C(M,C_0)/H .
$$
末项中对 $0<d<1$，要么 $|F|\le d$，要么 $|A_i|>td^2$。第二种在互异格胞的乘积概率至多 $(C/(t^2d^4))^{|J|}$。第一种至多 $(Cd)^{|J|}$，这里先固定 $d$，再取 $\epsilon$ 足够小及尺度下界足够大。的确 $|F|\le d$ 蕴含一根归一磁轴落在 $[-C d,C d]$。在[复多盘 (1)](sample.md#小相关与小亏损的联合使用)上用纯虚频率 $|u|\le c/d$，再按[小区间的三角核](sheet.md#小值及大差的计数)积分即可。异胞根号行和小，单窗四阶亏损由 W 趋零。格盒指标可先在体积窗 $L^2$ 中光滑逼近，由普通行和界及偶次矩的正展开转移。

对这两种指示各用一次 (9)，$D=1$，再在组内求并。合计异常的条件概率除以 $N_0$ 至多
$$
      C\left(\frac{\epsilon^2+1/L}{d_0^2}+Ld+\frac{L}{t^2d^4}\right)
                                      +C(M,C_0)/H .                \tag{11}
$$
在非异常组的自旋抽样中，对两个 $\tau$ 都有
$|\operatorname{av}_E(J_{i,\tau}-\mu_i)|\le2d_0$。异常部分用 (10) 和 Cauchy，故 (8) 的第二行左端至多 $2d_0$ 加 (11) 平方根的固定倍数。先取小 $d_0$，再取大 $L$、小 $d$、大 $t$、大 $H$ 和小 $\epsilon$，最后安放格胞及取足够大的尺度下界，得到 (8)。

## 选出真实时间

取 $\eta$ 小于 $c_0\theta/200$。由 (7)–(8)，再舍去至多 $\theta N_0/4$ 个组后，每个剩余组中至少有一枚格胞使 (6) 左端不小于 $c_0/4$。由 $V_{\mathcal G}(f_i,f_i)\le C_*$，去掉 $w<c_0/(8C_*)$ 仍至少留 $c_0/8$，而被积函数至多 $t$。因 $w\asymp T(Q_{\lfloor r/8\rfloor}(o))/m_r$，得到 (3)。每个尺度放置 $H$ 组，损失全部组的尺度数至多 $\theta n/2$。最后 $r$ 与 $s$ 的比例已固定在正区间内，$m_r\asymp m_s$，$F_s$ 逐点支配 $f_i$ 的固定正倍数。路径测度按端点双线性且非负，因此有 (2)。

这给出一份共同末图的局部普通桥试验。尚未把外端到达切口时的两条真实臂替换成这里的同窗普通桥。(3) 中的上界只控制中心盒的时间，不控制同一桥在更远旧势上的指数衰减。
