# 三臂上的中间反号腿把真点余项传给内窗

**研究推导，待复核。** 沿用[三层实际三荷](middle.md#结论)的三维最近邻零场球面、固定有限整数 $N\ge3$、偶周期磁化率端点原温度周期热力学极限与 W。取 $u\ll r\ll s$ 同为 $3/2<\rho<2$ 宽二荷纪录，$u,r$ 的磁核均有向外正则半径。外窗 $H_s$ 为[三条弱远臂](thirdarm.md#结论)的标准光滑轴盒，按 $G(0,H_s)=1$ 归一。用该页的 $t,\lambda$ 作 $r,s$ 间的实际单位，$q=d_r/d_u$，$d_v=b_v/g_v$，$\alpha=1/\sqrt2$。$P$ 为 $u$ 级有界密度紧支概率窗。固定 $r$ 级一座与原点有正间隙的同侧小盒，$h$ 为其上的有界密度概率窗。

## 结论

取[真点式 (1)](opposite.md#结论)、[内窗式 (4)](middle.md#两枚与三枚的磁回归)的共同系数聚点。分别记这两式在 $r,s$ 的余项为 $a_r,a_P$，记真点式在 $u,s$ 的余项为 $a_u$。则
$$
        \boxed{\qquad
               3+a_P\ \le\ 3+a_r\
                        \le (1+a_u/2)(3+a_P).
                  \qquad}                                         \tag{1}
$$
因此只要 $r,s$ 的真点余项为零，便可消去内窗余项，不必再假设 $a_u=0$。若仅知 $a_u=0$，也得 $a_P=a_r$。这里不对 $\lambda/t^2$、$q$ 或二者乘积设下界。

## 比较两份三臂单位

在 $u$ 尺度写 $g=g_u,\ S_i=z_i/\sqrt g,\ K=G/g$，取
$$
    X=-\mathrm i\sqrt g\,z_{H_s},\qquad
    B=-\mathrm i\bar S(h),\qquad Y=-\mathrm i\bar S_0,\qquad
    d=\alpha d_u,\qquad d_0'=d_1'=1,\quad d_2'=d .
$$
$C$ 表去相位的标签矩，$W$ 对应 $\mathrm i X$，$-h$ 对应 $\mathrm i B$，$-0$ 对应 $\mathrm iY$。$W$ 与 $r$ 尺度的写法不同，但每个只含 $W$ 和普通反号标签的中性读数在两种写法下完全相同。令
$$
            \Lambda=\pi[z_{H_s}^3\bar z_{P_u^0}^3]/6,\qquad
                          M=\lambda q ,
$$
$P_u^0$ 为 $Q_{u/4}$ 的均匀概率。由[近对 (2)](middle.md#三条远臂中的近对)，取两枚 $P_u^0$，余下一枚也按它平均，得 $\Lambda\lesssim M$。由所引两份 $r$ 级回归的一次系数，
$$
         \frac{C(3W-h-2P)}{2M}\to\beta=3+a_P,\qquad
             \frac{C(3W-h-2\cdot0)}{Md}\to 2(3+a_r).
                                                                    \tag{2}
$$
外窗为了精确配平而所作的 $1+o(1)$ 调整不影响这里的相对读数。

对于 $i,j$ 在任意固定倍数 $u$ 盒内，还可用
$$
   C(3W-h-i-j)\lesssim M,\qquad
   C(2W-h-i)\asymp t,\qquad
   K(h,i)\lesssim\epsilon:=g_r/g_u=o(1).
                                                                    \tag{3}
$$
第一项按[近对证明](middle.md#三条远臂中的近对)即有逐点版。$q$ 有正底时用 $r$ 尺度全普通点界。若 $q\to0$，该文已对每个中心 $y$ 给出
$\operatorname{av}_{k\in y+Q_{\delta u}} C(3W-h-y-k)\lesssim M$。对 $|i-j|\le\delta u/2$，在两座盒的交集均匀取 $k$，用该文末尾的三角式
$U(i,j)\lesssim U(i,k)+U(k,j)$。再沿有限链给出 (3)。第二项用[两团逐点比较](../onset/pin.md#结论)，$h$ 与 $i$ 分离。最后一项用[轴值尺度比较](../../continuity/prediction.md#逐点的尺度比较)。另由两团界有
$C(2W-i-j)\lesssim d_s/d_u\lesssim t$，$C(2W-2\cdot0)\lesssim t d_r$。

## 带中间腿的方向界

取 $u$ 尺度的固定有界磁区，与根有一张坐标面隔开，磁列 $U$ 及 Wick 指数 $E(w)$ 如[真点式](opposite.md#初始表的方向值)，写
$$
  w^\top U=\mathrm i\bar S(l)+\mathrm i S(f),\qquad
       x=\pi[X w^\top U],\qquad y=\pi[Y w^\top U].
$$
仍以 $x,y$ 表两行极限，即 $x=\lim\sum l_i$，$y=\lim K(0,f)$。置
$$
   Q_k(w)=\frac{\pi[X^3Y^k E(w)]}{\Lambda d_k'},\qquad
   R_k(w)=\frac{\pi[X^3 B Y^k E(w)]}{M d_k'}\qquad(0\le k\le2).
$$
$Q_k$ 已有整张磁回归。$R_k$ 有[共同实位移](../duplicate/translate.md#结论)所需的固定阶非负方向界。以下 $f,l$ 为格胞二阶密度有界的非负窗。若只有 $R_0$，磁区可经过原点。

对 $k=0,1$，同真空[整组交换](../../xy-cft/endpoint/groups.md#共同交换)移出所有普通正腿。若 $-h$ 留下，用 (3) 的第一项。若 $-h$ 移出，抽出的一对至多付 $C\epsilon$，余下三枚 $W$ 接三个内端，由[三臂普通点界 (3)](thirdarm.md#保留一个可能很大的比值)至多 $C\Lambda$。其它普通配对有界。

对 $k=2$，以 $D=2W-h-0$ 记背景。由 (3) 有 $C(D)\asymp t$。先有
$$
     C(D+mf-ml)\lesssim_m t,\qquad
     C(D-0+mf-(m-1)l)\lesssim_m td\quad(m\ge1).
$$
首式移出普通正腿后只须 (3) 中两枚 $W$ 的界。次式先证 $m=1$。在 $W-0$ 背景用四标签三角，主项
$C(D)\,C(W-2\cdot0+f)\lesssim td$，用[一近一远的上界](../twoplane/regular.md#结论)。交叉项
$C(2W-2\cdot0)\,C(W-h-0+f)\lesssim t d_r\lesssim td$。
一般 $m$ 时在该表与 $D$ 中冻结共同背景，交换多出的一枚 $-0$，只能与一枚 $f$ 一起移出。用 $m=1$ 及首式即可。

再在 $3W-h-2\cdot0+mf-ml$ 与 $D$ 上冻结共同背景，交换第三枚 $W$。若移走 $-0$，两表各用 (2) 和上一段首式；若移走 $-l$，各用 (3) 和上一段次式。乘积均至多 $C_m Mtd$，除以 $C(D)$ 得证。普通 Wick 减法只用普通核的算子界。由共同位移，各固定阶平方和有界，有限维的每个系数聚点都是多项式，$\deg R_k\le4+k$。

## 中间腿只消去一枚外腿

先证在任意固定批上述可变方向上
$$
                       R_0(w)\longrightarrow-\beta x^2 .          \tag{4}
$$
允许增加 $P$ 作一枚测试。沿子列取有限维系数极限。总荷使 $R_0$ 只含 $(l,f)$ 双次数 $(2,0),(3,1)$，而 $Q_0=x^3$。对任意实 $l,f$，将 $l$ 沿一份非负内窗作平移，取该平移的复参数在上半平面。由于在 $X^3$ 背景添一枚 $B$，有[相邻商的虚部符号](derivative.md#增加一枚负腿)，故 $R_0/x^3$ 在 $x=0$ 至多有简单极点。此处可沿 $P$ 平移，其 $x$ 为一。因此两个齐次部分均被 $x^2$ 整除，二次项由 (2) 为 $-\beta x^2$。四次项除去 $x^2$ 后为 $l,f$ 的双线性式。在上式的实剩余参数下，极点留数只能有一种符号，故当 $x=0$ 时该双线性式必为零，否则放大或反转 $f$ 即违背符号。因此
$$
                    R_0=-\beta x^2+x^3 L(f).
$$

给定 $f\ge0$，另取一枚与它远离的 $u$ 级窗 $l$，位于约 $A u$ 处，$A$ 任意大而固定，总质量一。上述证明仍给相同的 $\beta,L(f)$，由在 $P$ 上的取值定出。原始四次项的绝对值有界于
$$
 \frac{C}{M}\big\{K(f,l)\, C(3W-h-2l)+K(f,h)\, C(3W-3l)\big\}.
$$
这是指定一枚正腿的交换，$C$ 为绝对常数。第一份三臂读数除以 $M$ 趋于 $2\beta$，由刚得的二次项，第二份除以 $M$ 有界于固定 $A$ 下的常数，因 $\Lambda\lesssim M$。扣除 Wick 配对另付 $\beta K(f,l)$。由于 $K(f,h)\to0$，得
$|L(f)|\lesssim\beta\limsup K(f,l)$，右侧在 $A\to\infty$ 时趋零。由此得 (4)。

在任意有限方向组上可添根势及质量为正的固定普通窗。对 $R_1/R_0$ 用[正射线相邻商](../duplicate/translate.md#固定维数的方向表)，分子次数至多比分母多一，由大半圆上的虚部符号可知。因此 $\deg R_1\le3$。$R_1$ 不会恒零，因为在 $X^3$ 背景上用 $B,Y$ 的 Rayleigh 式，
$Q_0 R_1\le Q_1 R_0$，其中 $Q_1=x^3 y-3x^2$，右端可严格负。于是同样的相邻商给 $\deg R_2\le4$。这里沿正射线使用的多项式极限只要求分母不恒零的开集。总荷进一步给
$$
        \deg_l R_1,\ \deg_l R_2\le2 .
                                                                    \tag{5}
$$

## 三个实根与两个实根

在 $u$ 尺度用[相反均值报告](transport.md#报告及两列对偶测试)，令 $w=x w_x+y w_y$，$w_x$ 只用 $l$ 槽，$w_y$ 只用 $f$ 槽。对每份固定壳数先取方向多项式。按[线性式回拉](invert.md#线性不等式的回拉)写
$$
        \widetilde R_k=e^{-D(\partial_x-\partial_y)^2/2}R_k,
$$
$Q_k$ 作相同变换。对 $k=1,2$，在 $X^3Y^{k-1}$ 背景上添 $B,Y$ 的 Rayleigh 式，给
$$
                \widetilde Q_{k-1}\widetilde R_k
                          \le\widetilde Q_k\widetilde R_{k-1}.
                                                                    \tag{6}
$$
各自的实际单位成对相消。这里已知表只需 $Q_k$，不要求对带中间腿的表先有逐点回归。非恒零条件由总荷及补一份普通源即可。

令壳数趋无穷，$D\to1$。以 $P_x=x^2-1,\ H_x=x^3-3x$，$P_y=y^2-1$ 记概率 Hermite 多项式。此时
$$
      \widetilde Q_0=H_x,\qquad
      \widetilde Q_1=H_x y,\qquad
      \widetilde Q_2=H_x P_y-a_u P_x y .
$$
各 $\widetilde R_k$ 的系数对壳数一致有界。否则按三份中的最大系数再除，$\widetilde R_0$ 因 (4) 变为零。由 (6) 首式，$H_x\widetilde R_1\le0$。但按 (5)，$\widetilde R_1$ 在 $x$ 的次数至多二，遇到 $H_x$ 的三个变号零点只能恒零。再对固定 $y\ne0$ 用次式，同理得 $\widetilde R_2=0$，矛盾。

取未再除的系数聚点，(4) 给 $\widetilde R_0=-\beta P_x$。将 (6) 首式写成
$H_x(\widetilde R_1-y\widetilde R_0)\le0$，同一三根论证给
$\widetilde R_1=-\beta P_x y$。第二式成为
$$
       H_x y(\widetilde R_2+\beta P_xP_y)
                             \le a_u\beta P_x^2 y^2 .
$$
在 $y=0$ 处过零，左边括号必须为零。由 (5) 和总荷，$R_2$ 只含 $x^2y^2,xy,1$，故
$$
       \widetilde R_2=-\beta P_xP_y+cxy,\qquad
                         c\,x H_x\le a_u\beta P_x^2 .
$$
在 $x=1$ 及 $x\to\infty$ 分别得 $0\le c\le a_u\beta$。反演后
$R_2(0,0)=-2\beta-c$。代入 (2) 即得 (1)。
