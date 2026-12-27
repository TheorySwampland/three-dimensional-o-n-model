# 首根消失时当前图的全色 Wick 张量

**研究推导，待复核。** 三维最近邻零场球面，固定有限整数 $N\ge3$，先在偶周期磁化率端点 $\beta_*$ 取原温度周期热力学极限。设 W，沿 $3/2<\rho<2$ 宽二荷纪录取共同子列。使用[首达时整张二点差](spike.md#结论)的真首达当前图、镜像终窗和未动开侧内盒，沿用[高阶张量](lock.md#结论)的 $U,A,F,a,b,l$。$a=V(h,h)-G_R(h,h)$ 是当前单窗二点的上冲量，允许取负的格距误差。$b^\top l=1$，$F=X_y^e/V(y,h)$ 是入点的归一磁腿。以下把实锥报告用于全部颜色，包括一根虚纵轴。

## 结论

在 $a\to0$ 的情形，每个固定 $k\ge1$ 均有
$$
         \boxed{\qquad
           \left\|\left\langle {:}U^{\otimes k}{:}_A
                               \right\rangle_q\right\|_{\rm HS}
                            \longrightarrow0 .
                   \qquad}                                         \tag{1}
$$
这里用全部 $N$ 根轴。准确的概率说法是，若 $\eta_R\downarrow0$，将左侧范数乘 $\mathbf1_{\{|a|\le\eta_R\}}$，则依概率趋零。若 $a=o_{\mathbb P}(1)$ 则无需乘这一指示。特别由[首根缺口](../spur/lock.md#第一枚根不能单独消失)适用于三、四分量的全体首达报告。在更多分量尚未排除 $a$ 不小的情形。

按[归一外腿的一行](lock.md#归一外腿的一行)取确定性的候选违例列。除该处的全阶上界、固定阶外腿收敛和 $\|l\|\le C$ 外，现在还有
$$
             \|\langle UU^\top\rangle_q-A\|_{\rm HS}\to0             \tag{2}
$$
由[二点差 (1)](spike.md#结论)及 $a\to0$。所有当前场均值为零。以下的概率和期望只对一张辅助高斯表取。

## 全色有号报告

将 $U$ 的第 $e$ 分量乘 $-\mathrm i$，记所得列为 $Z$，初图双线性协方差记作 $A'$，即第 $e$ 块改号。以 $u$ 表只在第 $e$ 块取 $l$ 的列。取充分小的固定 $s>0$，令
$$
 \begin{aligned}
     \Gamma&=I+sA',& B&=\sqrt s\,\Gamma^{-1/2},&
             H&=\Gamma^{-1},\\
     m&=A' B^\top z,& C&=A'-A'B^\top B A',&
             Y&=\Gamma^{1/2}z,\qquad z\sim\mathcal N(0,I).
 \end{aligned}
$$
$\|A'\|_{\rm op}$ 一致有界，故可令 $\Gamma\succeq 3I/4$。在当前图以
$$
       W_Y=\frac{\exp(\sqrt s\,Y^\top Z-s Z^\top Z/2)}
                 {(d\mathcal N(0,\Gamma)/d\mathcal N(0,I))(Y)},
       \qquad E(w)=\exp(w^\top(Z-m)-w^\top Cw/2)
$$
定义两个整函数
$$
     P_z(w)=\langle W_Y E(w)\rangle_q,\qquad
     D_z(w)=\mathrm i\langle F W_Y E(w)\rangle_q .
$$
两个函数在实 $w$ 处取实值，这是第 $e$ 轴反号和复共轭的联合对称性。$P_z$ 允许变号。

把无报告的对应初始 Wick 张量分别记作 $P_k^0,D_k^0$，即以上两函数去掉 $W_Y$ 并以 $0,A'$ 替换 $m,C$ 后在零点取导。由所选序列，
$$
 \begin{gathered}
      P_0^0=1,\quad P_1^0=0,\quad \|P_2^0\|_{\rm HS}\to0,
       \qquad D_1^0=u,\quad\|D_k^0\|_{\rm HS}\to0\quad(k\ne1),\\
       \|P_k^0\|_{\rm HS}^2+\|D_k^0\|_{\rm HS}^2\le k! C_0^{k+1}.
 \end{gathered}                                                      \tag{3}
$$
以下写 $P_k,D_k$ 为有报告时两函数在零点的 $k$ 阶导数。对标准 Hermite 张量 $\mathsf H_j$，[一步 Hermite 恒等式 (1)](../forecast/signal.md#恒等式)给
$$
    E_z[P_k\otimes\mathsf H_j(z)]
          =(H^{\otimes k}\otimes B^{\otimes j})P^0_{k+j},           \tag{4}
$$
$D$ 同式。令
$$
                       \xi=(Bu)^\top z,\qquad L=Hu .
$$
把 $D_z$ 换成 $D_z(w)-\xi-L^\top w$ 后，各固定阶导数的二阶平方和均趋零。事实上有更强的控制。对 $P_k,D_k$ 中任一张量 $T_k$，有
$$
                \sum_\alpha\|(T_k)_\alpha\|_{L^4(z)}^2
                                     \le k! C_1^{k+1}.             \tag{5}
$$
$\alpha$ 遍历全部槽下标。对 $D_z-\xi-L^\top w$ 的每个固定阶，左侧还趋零。为见此，对 (4) 的第 $j$ 阶 Hermite 分量，逐项用高斯超收缩再求平方和，所得平方根至多
$$
        3^{j/2}\|H\|^k \|B\|^j
                    \sqrt{(k+j)! C_0^{k+j+1}/j!}.
$$
用 $\binom{k+j}k\le 2^{k+j}$ 并取 $s$ 足够小，即可对 $j$ 求和并在余项上用支配收敛。故对任一固定半径，Taylor 级数以各阶张量范数作绝对上界已经在四阶均值下可和，任意固定次导数也一样。这些上界在整个相应半径球成立，方向允许看过 $z$ 后再选。

## 切到两条锥方向

锥 $\mathcal C$ 指各点分别满足 $v_{i,e}\ge |v_{i,\perp}|$ 的实列。令 $b_0$ 只在第 $e$ 块取 $b$。则
$$
     \|b_0\|+\|L\|\le C,\qquad L^\top b_0\ge1,\qquad
                             L^\top v\ge0\quad(v\in\mathcal C).
$$
确实在第 $e$ 块，$H$ 是非负磁矩阵 $sA_{ee}$ 的 $I$ 减去该矩阵后的逆，由 Neumann 级数逐项非负且保留恒等项。

对任意实基点 $w$ 及锥方向 $v$，有实稳定的二变量整函数或零
$$
                    P_z(w+t v)-\lambda D_z(w+t v)                  \tag{6}
$$
在去掉公共的无零指数因子后理解。事实上 $\lambda$ 的项来自插入 $1-\mathrm i\lambda F$，入点的磁腿带正单位。各点的源沿闭未来锥，实平移不变。报告的二次项在格点上为纵向正平方加横向负平方，均保[实锥稳定性](../../continuity/cone-source.md#实铁磁图)。具体地，纵向正平方对应实锥时间导数平方的负指数，横向负平方对应空间导数平方的负指数。前者可用实根多项式逼近，后者因球面定长可改成时间方向及其余空间方向上的[波算子](../../continuity/cone-heat.md#陈述)，与[逐点报告](../blocktilt/boost.md#实锥)相同。共同的 Wick 指数和归一分母不影响零点。可先在有限图用一次截取，再取原温度极限。

给任意可随 $z$ 选择的 $v\in\mathcal C$，$\|v\|\le1$，看二元函数
$$
                     P_z(r b_0+t v),\qquad D_z(r b_0+t v).
$$
沿任何控制住 (5) 后局部上界的确定性样本列，若第二份在复紧集逼近 $\xi+L^\top(r b_0+t v)$，可再取子列使其趋于 $\xi_*+c r+d t$，$c\ge1,d\ge0$，并使第一份趋于整函数 $P_*(r,t)$。上述局部上界、$\xi$ 的紧性及第二份逼近均由 (5) 保证，所以可在任何概率有正下界的违例序列上如此选样本。对局部上界只需取可数个递增半径，使各半径失败概率之和足够小。

在任意实基点沿 $(p,q)$、$p>0,q\ge0$ 的直线上，(6) 给出第一份极限除以第二份是上半平面到闭下半平面的函数。确实分母是正斜率实一次式，若商取开上半平面的值，就给二变量稳定式一个禁零。以分母的根为原点，商在复平面至多有一个简单极点，因此只能为
$$
                            A/t+B-Dt,\qquad A,D\ge0 .
$$
这里 $t$ 只是重取的直线参数。可直接在上半圆 $Re^{\mathrm i\theta}$ 上将虚部配 $\sin(m\theta)$，由 $|\sin(m\theta)|\le m\sin\theta$ 及虚部定号，各 $m\ge2$ 的 Taylor 系数乘 $R^m$ 至多 $C_m(R+R^{-1})$，令 $R\to\infty$ 即可，首尾符号由纯虚轴给出。

故 $P_*$ 的总次数至多二，二次齐次项在第一象限非正。次数由开集方向的三次及以上齐次项逐个消去。特别取 $v=0$，$\big(b_0^\top P_2 b_0\big)_+\to0$ 依概率。由 (3)、(4)，该量未取正部的均值趋零，(5) 给一致可积，故
$$
                        b_0^\top P_2 b_0\to0
                          \quad\text{于 }L^2(z).                   \tag{7}
$$

## 从二次项到梯度

在前节的任何二元聚点还可要求 (7) 成立。因第一象限上二次项非正而 $r^2$ 项为零，$rt$ 项非正。所以
$$
         \sup_{v\in\mathcal C,\ \|v\|\le1}(v^\top P_2 b_0)_+
                                    \longrightarrow0
                                    \quad\text{依概率}.             \tag{8}
$$
否则选取达到正下界的方向即可反驳前一节。下面这一步把一侧的判断变成整个梯度的二阶范数比较，避免在格点数上付费。

令 $g=P_2 b_0$，对每根横轴 $j$ 考察向量 $g^e\pm g^j$。将 (8) 的方向在各点取非负权乘 $e\pm j$，可知 $(g^e\pm g^j)_+$ 的欧氏范数都趋零，由 (5) 也在二阶均值趋零。另由 (3)、(4)，$\|E_z g\|\to0$。若 $v=g^e\pm g^j$，则
$$
    \left(\sum_i(E_z |v_i|)^2\right)^{1/2}
                    \le 2\big\|E_z v_+\big\|+\|E_z v\|\to0 .
$$
而 $\sum_i\|v_i\|_4^2$ 由 (5) 及 Cauchy 一致有界。因此逐项插值再按下标求和，
$$
               E_z\|v\|^2\le
                    \left(\sum_i\|v_i\|_1^2\right)^{1/3}
                    \left(\sum_i\|v_i\|_4^2\right)^{2/3}\to0 .
$$
合并正负两向便有 $E_z\|P_2 b_0\|^2\to0$。

由 (4)，$P_1^\top b_0$ 作为高斯变量的函数，其梯度为 $B H^{-1}P_2 b_0$。这是逐阶 Hermite 微分，(5) 的证明保留任意固定次的阶数因子仍可求和。因其均值为零，高斯 Poincaré 给
$$
                          P_1^\top b_0\to0
                              \quad\text{于 }L^2(z).               \tag{9}
$$

## 两侧的实平移

在前述二变量极限中，(7)、(8)、(9) 的加强结论给
$$
                     P_*(r,0)=p_0,\qquad
                  \partial_t P_*(r,0)=g_0 ,
$$
两项都与 $r$ 无关。现在只沿 $v$ 用 (6)，对任一实 $r$，稳定性给 Rayleigh 式
$$
                      d\,p_0-(\xi_*+cr)g_0\ge0 .
$$
若 $d=0$，也可先用 $v+\epsilon b_0$ 后令 $\epsilon\downarrow0$。取正负无界的 $r$，必有 $g_0=0$。因 $v$ 可看过记录后选择，故 $P_1$ 与所有单位锥方向的内积一致趋零于概率。一根实列可分成两根锥列之差，模长之和只付固定倍数，在各点把横向量平分并给时间坐标补上横向模即可。于是 $\|P_1\|\to0$ 依概率，按 (5) 也在二阶均值趋零。

最后固定 $k\ge1$，在 (4) 取一根保留槽、$k-1$ 根 Hermite 槽。由 Parseval，
$$
        \|(H\otimes B^{\otimes(k-1)})P_k^0\|_{\rm HS}^2
                         \le (k-1)!\,E_z\|P_1\|^2\to0 .
$$
$s>0$ 已固定，$H,B$ 的逆一致有界。将纵轴乘回 $\mathrm i$ 不改范数，得 (1)。
