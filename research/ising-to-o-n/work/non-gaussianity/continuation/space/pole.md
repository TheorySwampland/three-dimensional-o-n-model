# 普通桥亲和度改进任意分量的增场尺度

**研究推导，待复核。** 取[交错根估计](../weight/middle.md)的零场有限图列及其全部记号，固定有限 $N\ge3$，不要求振幅正关联。用 $x=t^2$，$d=\eta^4$，单位方差磁窗 $M=X_f$，$Q=\sum_i v_i z_i^2$，$f,v\ge0$，$K=\langle |Q|^2\rangle\le C$。写
$$
     m(x)=\langle |Q|^2\rangle_t,\qquad
     B(x)=2\langle Q\rangle_t/x,\qquad
     B(0)\to B_*,\qquad [x]m(x)\to L_* .
$$
原文[结论 (1)、(2)](../weight/middle.md#结论)现在可在下列任一情形使用。

1. $t\to\infty$，$t=o(\eta^{-3/4})=o(d^{-3/16})$，无需其它假设。
2. $t\to\infty$，$a=t\eta^2\to0$，且
   $$
                H_t=o(t),\qquad a\log(1/a)\,H_t\to0,\qquad
        H_t^2=\sum_{ij}v_i v_j G_t(i,j)^2,                          \tag{1}
   $$
   其中 $G_t$ 是与场方向垂直的一根实际磁轴乘 $\sqrt2$ 的二点矩阵。特别，在极点尺度 $t\asymp\eta^{-1}$，只须初图满足 $\eta\log(1/\eta) H_0\to0$。

对于所有 $t\to\infty$ 满足 $t\eta^2\to0$，**不加 (1)** 已有
$$
 \boxed{\begin{aligned}
    0\le B(0)-B(x)&\le C\min(t\eta^2,t^2\eta^3),\\
    \big|t^{-1}\operatorname{Cov}_t(\Re Q,M)-B(0)\big|
                                  &\le 2(B(0)-B(x)),\\
     \left\langle |t^{-2}Q-B(0)/2|^2\right\rangle_t
        &\le C(t^{-2}+\eta^{3/2}+\min(t\eta^2,t^2\eta^3)).
 \end{aligned}}                                                     \tag{2}
$$
这里只控制二荷除以 $t^2$ 后的集中，不足以控制除以 $t$ 后的一阶涨落。下面同时说明两种估计的差别。

## 一访的损失

在零场单条普通 $f,f$ 桥的概率律 $\Pi$ 下，用 $S=\sum_i v_i T_i$ 记桥的实际停留时间加权和。令 $R_t$ 为扣去这条桥的实际时间后，余图上 $M$ 的实场矩母函数与初图同一量的比。用原磁窗单位。由[场腿接法](../../larger/pair.md#有限图上按磁端接法分开)和[两次时间标记](../../armmass/extension.md#一条带场桥的两次读数)，
$$
 \begin{gathered}
      B(x)=\int S R_t\,d\Pi,\qquad l(x)=\int S^2 R_t\,d\Pi,\qquad
      k(x)=\langle|Q_\perp|^2\rangle_t,\\
      m(x)=k(x)+x l(x)+\langle Q^2\rangle_t,\qquad
      0\le\langle Q^2\rangle_t\le x^2 B(x)^2/4 .
 \end{gathered}                                                      \tag{3}
$$
$Q_\perp$ 用任何与场正交的平面，最后一个上界由[同号比较](../weight/middle.md#纵向方差)。$l(0)\le C$，因为 $k(x)R(t)$ 是非负系数级数，故 $k'(0)\ge-K/2$，再取 (3) 的一次系数即可。

[两场亲和度 (2)](../../plateau/affinity.md#两个实场)给出
$$
                \int(\sqrt{R_t}-1)^2d\Pi\le t^2d/2 .              \tag{4}
$$
原文取单位半径，这里将确定半径并入耦合与窗。在实际时间密度中把每次停留改为占该点初始平方半径的比例，即得单位半径桥，余图的相对配分比不变。又 $S\ge0$，故只须控制一个方向，
$$
         0\le B(0)-B(x)\le
              2\int S(1-\sqrt{R_t})_+d\Pi\le C t\eta^2 .
$$
首个不等号用同号交错。更细地，令 $b_i(x)=2\langle z_i^2\rangle_t/x$。在[稳定逼近](../weight/middle.md#二荷插入的低次部分)上
$$
     b_i(x)/b_i(0)=\prod_j(1+\mu_j x)/(1+\lambda_j x),\qquad
     \lambda_{j+2}\le\mu_j\le\lambda_j\le\eta^2 .
$$
每个因子为一常数与 $(1+\lambda_j x)^{-1}$ 的凸组合。乘积在正轴递减、凸，故 $0\le -x B'(x)\le B(0)-B(x)$。这证明 (2) 第二行，因为协方差除以 $t$ 等于 $B(x)+xB'(x)$。

写 $\delta_i=-b_i'(0)$。在 $x=\eta^{-2}$ 处，上式各因子取负对数再求和所得值在 $\eta^{-2}\sum_j(\lambda_j-\mu_j)/2$ 与 $2$ 之间。由 $\sum_j(\lambda_j-\mu_j)$ 在逼近极限趋于 $\delta_i/b_i(0)$，传到实际图得
$$
           \sum_i v_i\delta_i=-B'(0)
           \lesssim \eta^2(B(0)-B(\eta^{-2}))\lesssim\eta^3 .
                                                                    \tag{5}
$$
凸性给 (2) 首行的余下部分。对 $0\le h\le 1/(4\eta^2)$，在负轴上同样逐因子取对数给
$$
                 0\le b_i(-h)-b_i(0)\le C h\delta_i .              \tag{6}
$$
这里用了 $h\sum_j(\lambda_j-\mu_j)\le1/2$。零项直接略去。

## 在负轴比较两根

采用[两正两负的分解 (3)](../weight/middle.md#二荷插入的低次部分)，写
$$
   m_{ij}(x)=(k_{ij}+q_{ij}x+p_{ij}x^2)H_{ij}(x),\quad
   D_{ij}=m_{ij}(1)+b_i(0)b_j(0).
$$
三系数非负且至多 $C D_{ij}$。$H_{ij}(x)$ 由删去分子前两根后的交错比给出，因此在正轴至多一，在 $-1/(4\eta^2)\le x\le0$ 上至少一。置 $X=\eta^{-3/2}$。有
$$
     4p_{ij}\le b_i(0)b_j(0)
        +C\left[D_{ij}/X+
              X\big(\delta_i b_j(0)+\delta_j b_i(0)\big)\right].     \tag{7}
$$
与[原判别式](../weight/middle.md#带误差的判别式)不同，小圆盘的复误差只用于存在性，估计常数时利用了实零点的位置和 $H_{ij}$ 在负半轴的符号。

略去下标，记 $D=D_{ij}, p=p_{ij}, b=b_i(0)b_j(0)$。只须证 $4p>b,\ p>C_0D/X$ 的情况。可先正则化图与窗使 $b>0$。取 $\lambda,\mu>0$ 使
$$
       \lambda\mu=1/(pX^2),\qquad
                \lambda b_i(0)=\mu b_j(0)=\sqrt{b/p}/X .
$$
在 $x=Xy,\ |y|\le4$ 上用
$$
   1+\lambda x b_i(x)/2+\mu x b_j(x)/2+\lambda\mu m_{ij}(x)
       =1+\sqrt{b/p}\,y+y^2+O(\eta^2X+D/(pX)).
$$
取 $C_0$ 足够大。右边二次式在外圆模至少七，在 $|y|\le1/4$ 上模至少 $1-1/2-1/16$。由 Rouché 及[两因子稳定性](../../larger/pair.md#两个二次因子的判别式)，左边有负实零点 $y=-r$，$1/4\le r\le4$。在那里 $H_{ij}(-rX)\ge1$ 且一致有界，保留二次项的方向，用 (6) 估计两个线性项，得
$$
      1-\frac b{4p}\le 1-\sqrt{b/p}\,r+r^2
         \le C\left[\frac D{pX}
             +X\sqrt{b/p}
                \left(\frac{\delta_i}{b_i(0)}
                       +\frac{\delta_j}{b_j(0)}\right)\right].
$$
乘回 $p$ 后最后一项暂含 $\sqrt{bp}$。若 $p\le b$ 已得 (7)。若 $p>b$，由 $\delta_i/b_i(0)\le2\eta^2$ 及 $X\eta^2=o(1)$，左侧至少 $3/4$，而右侧至多 $C/C_0+o(1)$，不可能。退去正则化即证。

乘 $v_i v_j$ 求和，用 (5) 和 $\sum v_i v_jD_{ij}\le C$，
$$
             4\sum v_i v_j p_{ij}\le B(0)^2+C\eta^{3/2}.
$$
因此在所有 $x\ge0$ 上
$$
       m(x)\le K+([x]m+O(\eta^2))\,x+
                                (B(0)^2+C\eta^{3/2})x^2/4 .
$$
这和一访损失给出 (2) 末行。在 $t=o(\eta^{-3/4})$ 时，
$m(x)\le\langle Q\rangle_t^2+(L_*+o(1))x$。由 (3) 有
$\operatorname{Var}_t(\Re Q)\le(m(x)-\langle Q\rangle_t^2)/2$。再用单轴乘积给出的 $|\operatorname{Var}_t M-1|\lesssim t^2 d$，即得第一种情形。

## 普通平方和控制整桥的指数尾

在 $t$ 场下取垂直平面，$\zeta_i=s_i^2+\mathrm i s_i^3$，$Q_\perp=\sum_i v_i\zeta_i^2$。对 $n\ge1$ 有
$$
  \int S^{2n}R_t\,d\Pi
       \le\langle |Q_\perp|^{2n}|\zeta_f|^2\rangle_t
       \le e^{2n+1}(2n+1)!\,H_t^{2n} .                             \tag{8}
$$
首式是[实际时间的切口](../../traceaxis/active.md#普通链的绝对时间)。在同一条桥上按次序标 $2n$ 次，乘回 $(2n)!$ 即得左边。右边只取从 $\zeta_f$ 开始，按负、正交替顺序经过全部带编号二荷，最后到 $\bar\zeta_f$ 的指定配对路径。两类二荷各自可排列，每次到达二荷点有两种入腿，共 $2^{2n}(n!)^2\ge(2n)!$ 个配法。对格点求和后每种均给上述有序积分。重复格点仍用编号腿，所有余项非负。

为证第二式，对各有 $r$ 枚标签的正负窗表 $A_i,C_j\ge0$，在该正交平面用
$$
    \left\langle\prod_{i=1}^r\zeta_{A_i}\prod_{j=1}^r\bar\zeta_{C_j}
                                        \right\rangle_t
       \le e^r\operatorname{per}\big(G_t(A_i,C_j)\big)_{ij}.
$$
确实，任取 $u_j>0$，令 $h=\sum u_j C_j$。左边乘 $\prod u_j$ 至多是
$\langle(\prod_i\zeta_{A_i})\exp(\bar\zeta_h)\rangle_t$，用平面配对非负。固定负源为 $h$ 时，[同号对数导数比较](../weight/middle.md#纵向方差)给它至多 $\prod_i G_t(A_i,h)$，因单独负源的配分为一，允许其它轴有实场见[平面荷逼近](../../../continuity/cone-source.md#两个独立荷源及定向作用)。用[容量估计](../../frequency/permanent.md#消去辅助权)于正线性形式的乘积，除去 $\prod u_j$ 后的下确界至多是相应永久式的 $r^r/r!$ 倍。

对 $r=2n+1$ 应用此界。永久式每一项按 $v$ 求和后为一条 $f$ 到 $f$ 的链乘若干圈，圈长至少二，因为每个二荷的两腿同号。令 $D=\operatorname{diag} v$。每个长 $l$ 的圈至多 $H_t^l$，由 $\sqrt D G_t\sqrt D$ 的迹幂得到。经过 $l$ 枚二荷的链至多 $G_t(f,f) H_t^l$，用 $G_t^{1/2}DG_t^{1/2}$ 的算子范数即可。$G_t(f,f)=\langle M\rangle_t/t\le1$ 由旋转及磁源乘积得出。于是 (8) 成立。

若 $H_t>0$，(8) 给出数值常数 $c,C>0$ 使
$$
          \int e^{cS/H_t}R_t\,d\Pi\le C ,
$$
用 $e^u\le2\cosh u$ 于 $u\ge0$。取 $b=C_1 H_t\log(1/a)$，$C_1$ 充分大。在 $S\le b$ 上由 (4) 得
$$
       \left(\int_{S\le b} S^2R_t\,d\Pi\right)^{1/2}
                      \le\sqrt{l(0)}+b a .
$$
在 $S>b$ 上，指数矩给积分至多 $C H_t^2 a^2$。所以
$$
         \sqrt{l(x)}\le\sqrt{l(0)}+C a\log(1/a) H_t .              \tag{9}
$$
$H_t=0$ 时 (8) 已足够。

## 二访的常数与临界应用

有 $\limsup l(0)\le L_*$。为看清这里的符号，注意 $[x]m=k'(0)+l(0)$。由[奇异点对 (1)](../../larger/pair.md#结论)知 $k(s^2)\ge k(0)-o(1)$ 对每个固定实 $s$ 成立。这也给 $\liminf k'(0)\ge0$。确实 $k(s^2)R(s)$ 是非负系数的偶整函数，在一处有统一上界，由 (3) 与 $m(1)\le C$ 得到。因此零点附近泰勒余项一致，先取图列下极限再送 $s\to0$ 即可。

由[横向平方和 (1)](../../larger/transverse.md#结论)有
$$
      k(x)\le2H_t^2,\qquad H_t\le2e^{C t\eta}H_0 .
$$
在条件 (1) 下由 (3)、(9) 得
$$
  m(x)-\langle Q\rangle_t^2\le k(x)+x l(x)\le (L_*+o(1))x .
$$
如第一种情形即得结论，且极点尺度的初图条件充分。这个证明只需要 $k=o(x)$ 和整桥时间在带场桥律下的二次尾控制，并不需要带场二荷二点逐项受初图支配。

在[临界设定](../weight/README.md#临界设定与量词)的 W 及可积二荷纪录下，取[两种磁窗与固定光滑张量测试](../weight/apply.md#系数及实际观测)。原来的[条件方差趋零](../weight/apply.md)、[条件谱律](../weight/law.md)、[多块同时加场](../weight/joint.md)现在对任意固定有限 $N\ge3$ 都可用 $t=o(d^{-3/16})$。多块证明所用的实部和虚部方差之和正是上面估计的 $m(x)-\langle Q\rangle_t^2$。

进一步，极点尺度 $t\asymp\eta^{-1}$ 只须另有
$$
                   \eta\log(1/\eta)\,g_R/b_R\to0 .                 \tag{10}
$$
确实固定光滑速率下 $H_0\lesssim g_R/b_R$。在[普通增长 (1)](../../twoplane/regular.md#结论)第一式选任意 $3/2<\rho'<3$ 来构造 $B(r)$，原可积纪录指数 $\rho<3/2$ 给 $B(r)\lesssim b_R(R/r)^\rho$。故 $g_r\lesssim g_R(R/r)^\rho$ 对 $1\le r\le R$ 成立，平方可和至所述量级，离开该范围用轴向上界，原点用 $g_1>0$。每图取足够大周期体积使此有限求和估计仍成立。

即便不假设 (10)，对每个 $t\to\infty,\ t=o(d^{-1/2})$，任意固定非负非零张量测试的[振幅读数](../weight/apply.md#任意分量在更强场下的一条下界)已有
$$
                D(v)/t^2\to B_*/2>0
                          \quad\text{于带场均方}.
$$
对有限多个实部应用 (2) 后按系数组合即可。由零场固定高矩界，对每个固定 $A$ 有
$\pi_t\{d\pi_t/d\pi_0>t^A\}\to1$。只须取 $D(v)\ge B_*t^2/4$ 的事件，零场概率比 $t^{-A}$ 更快地趋零。这里仍未把 (10) 从一般分量的极点尺度一阶预测中去掉。也没有从大场表的集中推出零场四阶亏损有正底。

## 最大磁根较小时的范围

第一种情形还可放宽。用 $R(t)=\prod_j(1+\lambda_j t^2)$ 的实际参数并令 $\Lambda=\max_j\lambda_j$，则 $\eta^4/2\le\Lambda\le\eta^2/2$，由 $\sum_j\lambda_j=1/2,\ \sum_j\lambda_j^2=d/4$ 得到。只须
$$
                 t\to\infty,\qquad t=o(d^{-1/8}\Lambda^{-1/8}).
$$
特别 $\Lambda=O(d)$ 时涵盖 $t=o(d^{-1/4})$。

确实，每图的稳定逼近可取到最大根参数至多 $2\Lambda$，因为真空乘积在距零最近的根之前没有零点，逼近在紧集上一致。在 (5)、(6) 的交错论证里把根上界 $\eta^2$ 换成 $2\Lambda$，而 (4) 仍用 $d=\eta^4$。于是
$$
       -B'(0)\lesssim \Lambda \big(B(0)-B((2\Lambda)^{-1})\big)
                   \lesssim \eta^2\sqrt\Lambda .
$$
在 (7) 取 $X=(\eta\Lambda^{1/4})^{-1}$，则 $\Lambda X=O(\eta^{1/2})$，复圆上的误差仍可用，实根处的两项求和共为 $O(1/X)$。在 $x=o(X)$ 时 $x(B(0)-B(x))\lesssim x^2\eta^2\sqrt\Lambda=o(1)$，故同样得方差常数。这个放宽只靠单窗读数。即使 $\Lambda$ 最小，仍不能据此涵盖固定正倍的极点尺度。
