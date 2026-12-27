# 高一档混合距离可把移动低层的估计升为整表强距离

**研究推导，待复核。** 用[两条实际链](mobile.md)和[固定检测柱](twostep.md)的 $\Delta x,\Delta u$，仍要求无非磁三次正底。$d_{w,a}(j)$ 如[反向对偶测试](duality.md)。不假定有一份已知不动字母律在两份实际律的互距量级内。

## 从一份窗口进入另一份窗口

给定目标 $\rho\ge2$、$C_{\rm out}>0$ 及任意小的 $\gamma_{\rm out}>0$。可取充分大的有限 $w,C_{\rm in}$ 和充分小的 $\lambda_{\rm in}>0$。令 $d\downarrow0,\ L=\log(e/d)$。在 $|j|\le C_{\rm in} L$ 有同一规则的窗口，各位置趋于同一 $Q$，所需真壁深度与 $L$ 之比趋于无穷。若对某个固定 $a\ge4$，
$$
                 d_{w,a}(j)\le d e^{\lambda_{\rm in}|j|}
                            \quad(|j|\le C_{\rm in}L),               \tag{1}
$$
则可选固定 $a'\ge4$ 使
$$
 \boxed{\begin{aligned}
          d_{\rho,a'}(j)&\le C e^{\gamma_{\rm out}|j|}
                           (|\Delta x|+d^{3/2})
                             \qquad(|j|\le C_{\rm out}L),\\
         |\Delta u|&\le o(1)|\Delta x|+O(d^{3/2}),\\
              (p_j-q_j)f&=D_{J^{-1}\Delta x}f
                                +o_f(1)|\Delta x|+O_f(d^{3/2})
                             \qquad(j,f\text{ 固定}).
 \end{aligned}}                                                       \tag{2}
$$
$w,C_{\rm in},\lambda_{\rm in}$ 可以先于 $a$ 选择，$a'$ 最后决定。只用一次 (1)，$w$ 取大于所需数亦可。符号 $D,J$ 沿用[实际柱极限 (2)](twostep.md#结论)。

## 系数与势

取 $1<r<\rho'$，$s>r/(r-1)$。先固定[有界输入的高矩传播 (1)](small.md#模小的输入)及[低层全阶衰减 (1)](subcell.md#声明)在 $s$ 阶的指数。还固定[反向对偶 (2)–(3)](duality.md#多步测试)的 $\omega$，用 $r_1=\rho'$。以下取 $\gamma>0$ 小于 $\gamma_{\rm out},\omega/4$ 及这些指数的充分小固定倍，亦小于[单侧左逆](signal.md#观测的行矩阵)和[双侧预解](twostep.md#只留下温和增长的低层)的允许指数。令 $K=\lceil C_* L\rceil$，后取 $C_*\gg 1+C_{\rm out}$，并使所有下述初始项、窗口尾小于 $d^3$。$C_{\rm in}$ 比 $C_*$ 略大以多留固定步。选 $\lambda_{\rm in}\ll\gamma$ 使 $\lambda_{\rm in} C_{\rm in}<1/512$。

沿[两动点的实际势递推 (1)–(3)](couple.md#递推)做如下加强。保留 $V_j,\mathcal P_j,U_i,M_{i,l},L_{i,l}$ 的定义不变，在中央半段改为
$$
 \begin{aligned}
        a_j &=\sum_{-K\le i<j}M_{i,j-i}a_i+r_j',\\
        V_j &\equiv\sum_{-K\le i<j}L_{i,j-i}a_i+W_j',\\
        |r_j'|+\|W_j'\|_{s,m;q_j}&\le C_m d^{13/8},\qquad
        |a_j|\le C d e^{\lambda_{\rm in}|j|}.
 \end{aligned}                                                       \tag{3}
$$
$m$ 为任意预定层权。$\equiv$ 仍只去常数和普通平移差，原函数可大。

说明参数和余项。取[高矩小输入 (2)](small.md#高矩小的输入)中的输入矩 $w_0$，传递长度用 $2K$，令 $w$ 足够大使[熵势误差 (2)](../equator/balance.md#结论)能用输出矩 $w_0$ 及 $\gamma_0=31/16$。具体只需 $w(1/w_0-1/u)>\gamma_0$，还可同时保留有限个严格中间阶，因为两份代表及原函数有任意固定阶 $u$ 的指数尾。用 $\widehat d=d e^{\lambda_{\rm in}C_{\rm in}L}$ 作共同上盖，有 $C\widehat d^{\gamma_0}\le d^{15/8}$。每步的准确小势 $Z_{j+1}$ 仍有[截断外的层尾 (4)](couple.md#把每一步误差取到近二次)。因此每个新输入都可用[高矩传播 (3)](small.md#高矩小的输入)。对初端 $V_{-K}$ 先在 $L^2$ **半宽**截断，再以 $d^{-1}$ 截幅。余下的尾用单律任意高矩如该页末段直接传至各步。保留项用该页 (1)，中央半段以前得到 $C_m d^{-2}e^{-c(j+K)}$ 的上盖。$c$ 先于 $C_*$ 固定。各处层权只付 $L$ 的固定幂，$d^{5/3}$ 有余量降到 $d^{13/8}$。

于是按[各起点的合并](couple.md#合并各起点)给前两行及余项。有限柱的 $\mathcal B$ 观测仍由[实际柱的一步估计](couple.md#由实际柱控制系数)给 $C d e^{\lambda_{\rm in}|j|}$，所需较低矩直接从 (1) 降阶。用同一卷积左逆得 (3) 的系数上界。中央半段以前仍保留允许 $d^{-C}e^{-c'(j+K)}$ 的版本，$C,c'$ 与 $C_*$ 无关，足以处理其后的卷积尾。

## 从系数恢复高矩

令
$$
                        A=\max_{|j|\le K/2} e^{-\gamma |j|}|a_j| .
$$
若 $A\ge d^{3/2}$，按[温和增长序列](twostep.md#只留下温和增长的低层)取子列，$a_j/A$ 在每个固定 $j$ 收敛到同一份非零 $v\in\ker H(1)$。确实 $K/8$ 以外的贡献小于门槛，归一后 (3) 的余项消失，任何逃往远处的取大位置都与极限序列为常数矛盾。此时仍由该页的[柱极限](twostep.md#把柱值差交给这份低层)得到 $A\le C|\Delta x|$。那里的实际反向一步可取误差 $O((1+n)^C\widehat d^{15/8})$，按 (3) 已小于本次门槛。若 $A<d^{3/2}$ 则直接使用门槛。两种情形对 $|j|\le K/4$ 都给
$$
            \|V_j^{\rm rep}\|_{s,m;q_j}
                   \le C_m e^{\gamma |j|}(|\Delta x|+d^{3/2}),
                                                                    \tag{4}
$$
并给出 (2) 的后两行。这里 $V_j^{\rm rep}$ 取 (3) 第二行右端，低层用其 $s$ 阶指数尾。

最后取 $|j|\le C_{\rm out}L$，$f$ 为 $B_n$ 上 $\|f\|_{\rho',\mu_{j,n}}\le1$ 的任意实函数。先截幅到 $d^{-N_0}$，其中 $N_0(\rho'-1)>3$，在真实差中所付费用小于 $C d^3$。截后 $q_j$ 的 $\rho'$ 阶仍有固定倍上盖。沿[反向一步 (1)](duality.md#单步)取 $N=2N_0+4$，$w$ 同时大到足以应用该式。用 $\widehat d$ 时有 $\widehat d^N d^{-N_0}\le1$。逐步用 $f_l$，先截到半宽 $C_1(1+n+L)$，再按该页末段放开。以 (4) 替换相应的 $\mathcal B$ 第二槽，不改变值。于是
$$
       (p_j-q_j)f=
         \sum_{0\le l<\lfloor K/8\rfloor}
                     \mathcal B_{j+l}(f_l,V_{j+l}^{\rm rep})
                    +O((1+n)^C d^{13/8})
$$
其中 $f_l$ 取截幅后的反向测试。末端 $\mathcal W$ 项由[局部泛函 (2)](../equator/columnpair.md#取一份连续的局部泛函)和[反向各阶尾 (2)](duality.md#多步测试)上盖为 $C(1+n)^C \widehat d e^{-\omega\lfloor K/8\rfloor}$，用 $w'\le r$，$C_*$ 充分大即可。和项用该页 (3) 与 $\gamma<\omega/4$，总量至多
$$
                   C(1+n)^C e^{\gamma |j|}
                                            (|\Delta x|+d^{3/2}) .
$$
对上述 $f$ 取上确界即得到 $2\|g_{j,n}\|_{\rho,\mu_{j,n}}$ 的界。用足够大的 $a'$ 吸收最后的固定多项式，得 (2)。

以上所用的时间衰减率可在各个空间层权以前选定，层权只参加最后的多项式。因而 (1) 的矩及窗口可以先定，输入的空间权即使很大也不改变这个次序。
