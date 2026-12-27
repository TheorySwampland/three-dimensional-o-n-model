# 带荷环上全部有界读数的精确收缩

**伸缩不动磁聚点上的研究推导，待复核。** 使用[普通角环](annulus.md)、[局部相位转移](../clock/sense.md)、[完整表上的环算子](../clock/word.md#有限字母的转移)和[物理正锥](../fixed/cone.md)。在时零面取 $0<s<1$ 的开环，内外半径为 $s,1$。$F$ 可读此环内全部角及可数多个有界支于 $M_1$、在 $M_s$ 上实施指定 $g_j\in G$ 的局部角相位 $u_j$，均取正余量。允许有完整的多层联合读数。以下荷 $\chi$ 任意，$d=d_\chi$，$v=v_\chi$ 为正单位底态，$D$ 为完整径向能量。

## 结论

写 $x_b(X)=L_{1/b}\Delta_b^{1/4}X\Omega$ 为盘模读数。对有界 Borel 表达式 $F$ 和有荷 $\chi$ 的 $X\in M_s$，
$$
 T(F)x_s(X)=x_1(FX),\qquad
 \nu(F)=s^{-d}\langle v,T(F)v\rangle
$$
分别给出本荷的环算子和[平稳带荷律](../clock/word.md#带荷的平稳概率)。有
$$
 \boxed{\begin{aligned}
     \|T(F)|_{\mathcal K_\chi}\|&\le s^d \sup|F|,\\
     \max\big\{\|T(F)v\|,\ \|T(F)^*v\|\big\}
                      &\le s^d\sqrt{\nu(|F|^2)} .
 \end{aligned}}                                                      \tag{1}
$$
第一行的常数一在 $F=1$ 取到。特别是两段任意长度的完整环读数，空白环半径比为 $l$ 时，在带荷平稳律下最大相关至多 $l^\eta$，$\eta$ 为本荷底层至下一能级的差。正转移的两端只要各留一段半径比至多 $l$ 的空白，在中间整个联合记录上的总变差误差就是 $O(l^\eta)$，与中间长度无关。

## 盘模坐标上的锥

令
$$
 \mathscr P=\overline{\{x_1(X):X\in M_1\ \text{保正，荷为 }\chi\}}.
$$
此处保正指两孔真实角表示上的非负函数锥。$\mathscr P$ 闭且对非负线性组合封闭，复线性包稠密于 $\mathcal K_\chi$。后一点见[正制备](../fixed/fusion.md#可选保正的制备)，将局部保正算子的有界强星逼近取荷分量，真空的盘模读数仍收敛。$\mathscr P$ 中任意两元素的内积非负，因为
$$
         \langle x_1(Y),x_1(X)\rangle
                        =\omega((J_1YJ_1)X)
$$
且[模共轭保正](swap.md#正制备的两边各读一次)。$s^D$ 由缩盘得出，保持此锥。取保正制备 $X$ 的底分量非零，再让 $s^{D-d}x_1(X)$ 趋于正底态的正倍数，故 $v\in\mathscr P$。不需要此锥等于真实角锥，亦不需要自对偶性。

**每个 $0\le F\le1$ 的 $T(F)$ 和 $T(F)^*$ 都保持 $\mathscr P$。** 直接方向由 $FX$ 保正及定义得到，$x_s$ 与 $x_1$ 的正制备像相同。对伴随方向须处理局部相位。把表达式 $F$ 内各个 $u_j$ 分别换成 $u_j g_j^*$ 得 $\widehat F$。所有这些变量都是角乘子，故换后仍为正效果。局部实施给 $u_jg_j^*\in M_s'$，普通环也在 $M_s'$，因而
$$
           \widehat F\in M_s',\qquad
           \widehat F\Omega=F\Omega,\qquad
           J_1\widehat F J_1\in M_{1/s}.
$$
中式用 $g_j$ 固定真空并与角乘子对易，末式是[圆反演及盘对偶](../fixed/inversion.md)。可先在略内外的盘留余量。令 $F^\chi$ 表将每个 $u_j$ 换成 $\chi(g_j)u_j$ 的表达式。若 $Y\in M_1$ 有荷 $\chi$，用 $FX=XF^\chi$，则
$$
 \begin{aligned}
       \langle T(F)x_s(X),x_1(Y)\rangle
           &=\overline{\omega((J_1YJ_1)XF^\chi)}\\
           &=\omega((J_1XJ_1)Y(J_1 F^\chi J_1))\\
           &=\omega((J_1XJ_1)Y(J_1\widehat{F^\chi}J_1))\\
           &=\langle x_s(X),x_{1/s}(Y J_1\widehat{F^\chi} J_1)\rangle .
 \end{aligned}
$$
第二行用 $J_1$ 取共轭，再用 $Y$ 与 $J_1XJ_1$ 对易。末行用 $J_1 X J_1=J_{1/s} X_{1/s^2} J_{1/s}$，见[环伴随](../clock/sense.md#添两份普通角读数)。故
$$
           T(F)^* x_1(Y)
                      =x_{1/s}(Y J_1\widehat{F^\chi} J_1).          \tag{2}
$$
代换 $\widehat{F^\chi}$ 仍是正效果且荷为一，故 (2) 正是所需的保锥性。

## 由正锥得到整个荷上的范数

先取简单函数 $F=\sum_i c_i\mathbf1_{E_i}$，$\{E_i\}$ 为有限分割，记 $R_i=T(\mathbf1_{E_i})$。设 $\sup |F|\le1$。对任意 $w\in\mathscr P$ 和正整数 $k$，展开
$$
               \langle w,(T(F)^*T(F))^k w\rangle .
$$
每项去掉系数后均为 $w$ 与若干 $R_i$、$R_j^*$ 的乘积作用于 $w$ 后的内积，故为非负。将全部系数换为一，只增不减。由于 $\sum R_i=s^D$，得到
$$
            \langle w,(T(F)^*T(F))^k w\rangle
                   \le\langle w,s^{2kD} w\rangle
                   \le s^{2kd}\|w\|^2 .
$$
因此 $T(F)^*T(F)$ 在 $(s^{2d},\infty)$ 的谱投影消去整个 $\mathscr P$，由稠密性该投影为零。

对底态取 $w=v$、$k=1$，将 $|\bar c_i c_j|$ 以 $(|c_i|^2+|c_j|^2)/2$ 上盖。由于
$$
       \sum_j \langle R_i v,R_j v\rangle
                  =s^d\langle R_i v,v\rangle=s^{2d}\nu(E_i)
$$
且 $R_i^*$ 满足相同等式，得 (1) 第二行。一般有界 $F$ 由一致逼近得出，原环算子到有界表达式的延拓已由[盘模插值](../clock/word.md#有限字母的转移)给出。

## 整段相关和端点替换

在半径递减的外段、内段分别读 $F,H$，各自段的整体半径比为 $s,t$，段间空白比为 $l$。按环乘法，去掉均值积后只将中间的 $l^{D-d}$ 换成 $l^{D-d}-|v\rangle\langle v|$。两侧用 (1) 第二行作用于中心化读数，故
$$
                   |\operatorname{Cov}_\nu(F,H)|
                       \le l^\eta\sqrt{\operatorname{Var}_\nu(F)
                                           \operatorname{Var}_\nu(H)}.
                                                                    \tag{3}
$$
两段长度任意，故经截幅及鞅收敛也适用于两边的无穷记录。

对[正转移的端点公式 (3)](../clock/word.md#带荷的平稳概率)，中间段的归一算子 $s^{-d}T(F)$ 范数至多一于一切事件成立。两端的 $l_i^{D-d} z$ 换为各自的底投影时，只付 $l_i^\eta\|z\|$。分母有不依赖长度的正下界。因此两端空白比各至多 $l$ 时，对整个中央表的总变差误差至多 $C_Z l^\eta$，得所述结论。

还有一个似然尾界。在[方片表](../clock/rate.md#方片版本和单点质量)上记 $u=r/R$，$a$ 为内侧相位，$b=\chi^{-1}a$，$w_c$ 为给定共同角 $c$ 的真空条件质量。定义有限测度
$$
            H_\chi(dc,da)=p(dc)
                        \sum_a \sqrt{w_c(a)w_c(\chi^{-1}a)}\,
                                      \delta_a(da).
$$
对每一事件 $E=E(c,a)$，用端点各留比 $l$ 的实际转移逼近。按[两端同号块上的 Cauchy](hellinger.md#归一转移在余面上的密度)保留内侧标签，得到
$$
              \nu(E)\le C_Z\big[l^\eta+
                              l^{-2d}u^{-d} H_\chi(E)\big] .
$$
常数吸收方片与圆环的固定半径比。于是对 $d>0$、$\kappa=\eta/(\eta+2d)$，
$$
         \boxed{\qquad
             \nu(E)\le C\big(u^{-d}H_\chi(E)\big)^\kappa .
               \qquad}                                             \tag{4}
$$
取 $l$ 为括号内量的 $1/(\eta+2d)$ 次幂，小量以外直接用概率上界。故 $d\nu/dH_\chi$ 的对数在 $\nu$ 下超过 $d|\log u|+t$ 的概率至多 $C e^{-\kappa t}$。这是上尾的加性常数控制，对所有非平凡荷成立，未给出下尾的对应界。
