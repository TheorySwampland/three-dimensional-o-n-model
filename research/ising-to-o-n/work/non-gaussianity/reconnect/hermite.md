# 横向场的 Hermite 比较恢复任意条远臂后的磁矩

**研究推导，待复核。** 沿用[固定切口](kernel.md#两个尺度)的 W、三维周期磁化率端点 $\beta_*$、固定 $3\le N<\infty$ 和 (1) 的两尺度条件。取实际色 $s=(X,Z,Y)$，$z=X+\mathrm i Z$，横色 $Y$ 可取全部 $N-2$ 轴。对根 $o$ 开 $m$ 条指定普通桥，$k$ 条到 $w=v_R(f)$、$m-k$ 条到 $u=v_L(l)$，$0\le k\le m$。以 $\Pi_{m,k}$ 记[实际时间权](../traceaxis/active.md#普通链的绝对时间)，只除一次原图配分。给定这些路，$\langle\cdot\rangle_q$ 在含剩余半径 $q^{1/2}$ 的零场余图上抽取。实横向磁窗为
$$
       M=\sum_i a_i\cdot Y_i,\qquad
       a_i=\frac{\sqrt2}{L^3\sqrt{g_L}}\,a(i/L)
$$
其中 $a$ 是固定光滑紧支实向量窗。用 $\mathbf X$ 表连续磁高斯场，每轴协方差 $G$。

## 结论

取[同根系数](return.md) $C_m$。则对每个固定整数 $m\ge1$ 和任意固定组横色磁窗的多项式 $P$，
$$
    \boxed{\qquad
         \int \langle P(M)\rangle_q\,d\Pi_{m,k}
                    \ \longrightarrow\  C_m\,E P(\mathbf X(a)).
              \qquad}                                               \tag{1}
$$
特别对 $C_m>0$，任意 $k$ 的归一余图在这 $N-2$ 轴上的磁场收敛到高斯场，含全部固定阶混合矩。这里取完两层平均才比较矩。未断言在每张余图上集中。对于两条远臂，另有[固定切口 (5)](kernel.md#结论)的强核收敛，同样先取路径平均。

证明中不要求 $R g_R/(L g_L)$ 趋于一。两条远臂比较时，以抵消单副本对角项的负二次场配合实高斯场，留下两副本之间的乘积和一道可以取负的光滑二次型。

## 三张表的初等矩界

以下先取 $m=2$ 和 $a$ 支在远离 $0$ 的定标紧集内。用 $ab=ww,wu,uu$ 的记号，$P_{ab}$ 已按各自质量 $B(a,b)$ 归一。在此记号中，下标 $a,b$ 代表两端，磁窗另由 $M$ 指明。取同样远离 $0$ 的非负光滑紧支 $\chi$，记
$$
         \lambda_i=\frac{\chi(i/L)}{L^3g_L},\quad
         \Lambda=\operatorname{diag}(\lambda_i I),\qquad
         V=\sum_i\lambda_i Y_i\cdot Y_i' .
$$
$I$ 的维数为所取横色个数，撇号为另一份独立抽样，可取不同类型。则 $p\ge1$ 时
$$
             \|M\|_p\le C\sqrt p,\qquad \|V\|_p\le C p .            \tag{2}
$$
第一式也可令 $a$ 的支撑含零。第二式中 $C$ 可依赖离开零的距离。

先看真空。第一式对非负单轴窗由[单轴同窗矩界](../amplitude/tilt.md#一根外腿的高阶相对估计)成立，任意窗可逐项取模。第二式用[两表重叠 (1)](overlap.md)，其 $B$ 由[向内估计 (3)](kernel.md#两个尺度)及 $2\rho<3$ 一致控制。

余图的偶次矩用[特殊标号的抽取](window.md#固定一组相邻环)去掉每份表上的 $z_o^2\bar z_a\bar z_b$。具体对 $V$ 可先分轴，每一轴换到平面内实色，再去掉四枚标号必须内部相接的限制。对 $M$ 先取绝对窗放大。每份表用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)至多四次，$n$ 次矩的总损失至多 $C^n$。取
$$
              \xi_o=\sqrt{g_L},\qquad
              \xi_w=\xi_u=1/\sqrt{g_L}.
$$
特殊标号 $d$ 接光滑磁窗至多 $C\xi_d$，各特殊标号直接相接必为根接终端。一个 $V$ 因子上抽走一枚标号 $d$ 时，余下线性场的系数为 $\lambda_i G_{\rm lat}(d,i)$ 或固定倍数，在 $\chi$ 支撑上至多 $C\xi_d/(L^3\sqrt{g_L})$。抽走两枚标号 $d,e$ 付
$\sum_i\lambda_i G_{\rm lat}(d,i)G_{\rm lat}(e,i)\le C\xi_d\xi_e$。每份表的四枚 $\xi$ 乘积为一。余下完整因子求和还原成真空的 $M$ 或 $V$ 幂，至多八个残余线性场用 Hölder 即得 (2)。特殊标号只一正一负时同理。

## 带负二次场的判别式

取任一实对称矩阵 $F$ 使 $\Lambda+F\succeq0$，矩阵指标同时含位置及横色。令 $\xi$ 是该协方差的中心高斯向量。在整图上给出实场
$$
              t(\xi+xa)\cdot Y -\tfrac{t^2}2 Y^{\mathsf T}\Lambda Y ,
$$
其中 $x,t$ 为实数，$a$ 在此式为格点权 $(a_i)$。由于二次项逐点半负定且仅用横色，[两种独立荷源 (2)–(3)](../../continuity/cone-source.md#两个独立荷源及定向作用)给[横场判别式](window.md#比较式)的同一证明。每个场腿均留在余图，二次项亦如此。将两份表的判别式乘积对 $\xi$ 积分，得到
$$
 \boxed{\begin{aligned}
   &B(w,w)B(u,u)\ E_{ww,uu}\exp H_t
                         \le B(w,u)^2 E_{wu,wu}\exp H_t,\\
   & H_t=t x(M+M')+t^2 V+
                       \tfrac{t^2}2 (Y+Y')^{\mathsf T}F(Y+Y').
 \end{aligned}}                                                     \tag{3}
$$
两边均已在原图的零场配分下计算。对角负项消掉了各份自己的 $\Lambda$ 二次项，故 $F$ 可以只取负的一阶投影。下文只对每一固定实 $x$ 取 $t=0$ 的一个邻域，先取格距极限，待常数项取等后才使用 Taylor 系数。

## 一次磁窗的全部幂

放大 $\chi$ 使 $F=-aa^{\mathsf T}$ 可用，即在正支撑上 $\sum_i |a_i|^2/\lambda_i\le1$，在其余位置 $a_i=0$。则
$$
        \exp H_t=e^{t^2V}
                \exp\left(t x(M+M')-\frac{t^2}2(M+M')^2\right).
                                                                    \tag{4}
$$
对固定 $x$，(2) 保证 (4) 在某一复圆盘有一致可积的绝对上界，也允许逐项取限。对任意共同子列可先抽取可数稠密测试及所需各阶矩的极限。下述论证对每个固定 $x$ 给同一组矩所满足的不等式。

设 $\operatorname{He}_j$ 由 $\exp(tx-t^2/2)=\sum_j\operatorname{He}_j(x)t^j/j!$ 定义。常数项由[三质量取等 (2)](kernel.md#两个尺度)相等，奇次项由同时换号消失。二次项里的 $V$ 均值为零，$wu,uu$ 的磁矩由[固定切口 (4)](kernel.md#结论)已知。于是
$$
      \operatorname{He}_2(x)
           \big(\lim E_{ww}M^2-E\mathbf X(a)^2\big)\le0
                        \qquad(x\in\mathbb R).
$$
因 $\operatorname{He}_2$ 变号，括号内为零。对所有这类光滑窗取极化，用[平均核上界 (6)](kernel.md#用近反射范数估计远腿)移去根附近小邻域，故 $C_{ww}$ 在每个有界盒积上弱收敛到 $G$。

现在 (3) 两边每一对副本中，至少一份的平均磁核强收敛，另一份至少弱收敛。故由[两份表的重叠](kernel.md#两份表的重叠)，在所有固定阶矩中都可用光滑磁窗的乘积和逼近 $V$。为说明高阶逼近，先对每个固定的平滑半径取格距极限。平滑双线性式的系数是
$$
        \frac1{L^6g_L}\int\chi(x)
             \eta_\epsilon(x-i/L)\eta_\epsilon(x-j/L)\,dx ,
$$
其中 $\eta_\epsilon$ 是光滑概率核。其余图各阶范数对 $\epsilon\downarrow0$ 一致有界。确实真空用[任意两表的矩阵重叠](overlap.md)，$B$ 有界由两个位置分别平滑后的磁核在局部二阶范数有界，或直接用 Jensen 和 (3) 的向内幂估计。抽出四枚特殊标号时只需上述系数的行和、列和至多 $C/(L^3g_L)$，以及两下标都远离根。行列和的常数在先固定 $\epsilon$ 送格距后可一致选取。于是由二阶逼近和高矩插值得所有固定阶逼近。固定 $\epsilon$ 时可先将连续积分换为有限和，再作精细分割。

假设 $ww$ 的全部低于 $2j$ 阶横向磁矩已等于高斯矩，$j\ge2$。在 (4) 的 $2j$ 次项中，每个含 $V$ 的项只用每份表至多 $2j-1$ 次的磁矩，因为至少有一枚标号在另一份。以上逼近及归纳使这些项在两边相同，低于 $2j$ 的系数也都相同。于是
$$
      \operatorname{He}_{2j}(x)
          \big(\lim E_{ww} M^{2j}-E\mathbf X(a)^{2j}\big)\le0
                            \qquad(x\in\mathbb R).
$$
每个正次数 Hermite 多项式关于标准高斯积分为零且不恒为零，故必变号。得到 $2j$ 阶等式。对 $a$ 取实线性组合即恢复混合矩，奇阶为零。去掉支撑避根条件时由 (6) 给出小球内线性场的二阶小量，再用 (2) 插值。这证明两条远臂的横向磁矩结论。

## 二阶时还可取振荡的矩阵

下面补证 $C_{ww}$ 的强收敛，不用于上述归纳。取一个横色，令
$$
    \Delta_{ij}=C_{ww}(i,j)+C_{uu}(i,j)-2C_{wu}(i,j),\qquad
                   F_{ij}=\frac{g_L}{2}\lambda_i\lambda_j\Delta_{ij}.
$$
$\Lambda\pm\epsilon F\succeq0$ 对某一固定 $\epsilon>0$ 成立，因 $\Lambda^{-1/2}F\Lambda^{-1/2}$ 的平方迹由 (6) 及 $2\rho<3$ 有界。将 (3) 用于这两个符号且 $x=0$，若二次项指数在零的一邻域一致可积，则两个二次 Taylor 系数的比较给
$$
                  g_L^2\sum_{ij}\lambda_i\lambda_j\Delta_{ij}^2
                                                  \longrightarrow0 .
$$
确实含不同副本各一枚标签的项均值为零。取 $\chi$ 盖住任意远离根的紧区，再用 (6) 及已知的两份强核即可。

核对所需的指数矩。取 $H_{ij}=|F_{ij}|$，则其行和及列和至多 $C/(L^3g_L)$，且
$$
    |H_{ij}|\le\frac C{L^6g_L}\left(\frac L{1+|i-j|}\right)^\rho
$$
在支撑内成立。跨副本双线性式已由重叠估计处理。单份的真空二次式可用全色正边展开上控，即加 $t\sum_{ij}H_{ij}s_i\cdot s_j$。在[重叠估计的微分](overlap.md#加上两层之间的铁磁边)中改成一层取 $W=2H$，两处初值 $X(0),Y(0)$ 皆 $O(1)$，因 $L^3 g_L H$ 和 $G_{\rm lat}/(L^3 g_L)$ 限于该盒时的平方迹都有界。对角项为常数直接计费。一样得到固定小 $t$ 的一致指数矩。单轴实色的偶次矩亦受此界，按正展开把指定的轴放宽到全色即可。再如 (2) 的证明抽出四枚标号，所用的仍只有行列和及离根支撑，故余图的指数矩也成立。

## 从二阶到每个固定荷数

固定任一光滑实横场 $a$，以 $e^M$ 倾斜原图后**按该场配分**归一，记相关量为 $G_a,B_a$。由 (2)、两条臂的结论及未插路的 W，
$$
             B_a(w,w),\ B_a(w,u),\ B_a(u,u)\longrightarrow c>0 .
$$
一臂的 $G_a(o,w),G_a(o,u)$ 有界，用 (2) 的一对特殊标号版本。由[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)在实横场下的证明，
$$
     gg^{\mathsf T}-B_a\succeq0,\qquad
                          g=(G_a(o,w),G_a(o,u))^{\mathsf T},
$$
此处矩阵限制在 $w,u$ 两个方向。任一极限中 $gg^{\mathsf T}$ 支配 $c\,\mathbf1\mathbf1^{\mathsf T}$，故 $g$ 平行于 $\mathbf1$。特别 $G_a(o,w)-G_a(o,u)\to0$。

考虑
$$
               F(s,t)=\left\langle
                          e^{z_o+s\bar z_w+t\bar z_u}\right\rangle_a .
$$
在 $s,t\ge0$ 上，$-\nabla^2\log F$ 半正定，在方向 $d=(1,-1)$ 上于零的二次型趋零。[同号三阶符号](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)使这一二次型在任意正点不超过零点处的值。$F$ 的系数非负，$F(0,0)=1$，在复紧集由 $\exp(C(|s|+|t|))$ 控制，因在正象限可用原点的一阶对数切面。任一整函数聚点在正象限的对数 Hessian 因而消去 $d$，其沿 $d$ 的对数导数为常数且由原点知为零。所以极限只依赖 $s+t$。取任意阶系数，得
$$
    \frac{\langle z_o^m\bar z_w^k\bar z_u^{m-k}\rangle_a}{m!}
       - \frac{\langle z_o^m\bar z_u^m\rangle_a}{m!}\to0 .
$$
第二项由[单点位势展开](../paint/shift.md#位势的局部性)及[最高磁系数](../paint/product.md)趋于 $C_m$。确实 $\bar z_u$ 只能与 $z_o$ 相接，横场与两者正交，单点谐波的位势只读平面分量。把带场配分乘回，左项正是 $\int\langle e^M\rangle_q\,d\Pi_{m,k}$，因横场不能接平面臂，根的 $m!$ 个编号接法等权。因此得到所有实窗的矩母函数极限 $C_m E e^{\mathbf X(a)}$。对任意固定有限个实磁窗，复紧集用实部各符号的矩母函数上控，故可取各阶导数，得到 (1)。
