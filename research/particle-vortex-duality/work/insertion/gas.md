# 末层真实磁通的缓变测试

**研究推导，待复核。** 用[末层贯穿磁通](terminal.md)的参数、结构记号和有隙稳定区。$X^0= *F_0/(2\pi)$ 是**真实末层磁通**，其中包含全部细格整数及主角换支。未把它换成末层主值面。取任意末层实向量表 $A$，按格步记
$$
   Z=(A,X^0),\quad
   \omega=\max_{i,j,x}|A_i(x+e_j)-A_i(x)|+M^{-1}\|A\|_\infty ,
$$
以面起点作 $x$。令 $v$ 为 $A$ 非零起点连一圈邻点的个数。所有体积均按末层格步计。

## 结论

存在小常数 $b>0$，对每个整数 $k\ge2$ 有 $r_k,C_k>0$，使在
$$
        \|A\|_\infty\le b\ell_0,\qquad \omega\le r_k
$$
时，
$$
 \boxed{\quad
       \left|\log E e^Z-\sum_{j=1}^{k-1}\frac{\kappa_j(Z)}{j!}\right|
                            \le C_k v\,\omega^k .
       \quad}                                                     \tag{1}
$$
常数对最细层号 $N$ 和容许环面一致，按共同选数也可对充分大的 $\ell_0$ 一致。$\kappa_j$ 表累积量。特别 $k=4$ 只留二阶，误差为 $O(v\omega^4)$。此处证明只需按 $k$ 调整 $r_k$，不缩小固定幅度上界。还有 $E\exp(zZ)$ 的复无零区
$$
             |z|\|A\|_\infty\le b\ell_0,\qquad
             |z|\omega\le r_2                                    \tag{2}
$$
同时限制幅度和单步变化。末层表的几何大小不出现在两个半径中。

## 分量上的消去

由[末层差额 (3)–(4)](terminal.md#实面和模角之差)及离散分部求和，逐结构、逐非零项有
$$
        Z=\sum_{c\in\sigma} U_c+\sum_x u_x,\qquad
  U_c=(A,*V_c),\qquad u_x=[d^*(*^{-1} A)](x)\cdot b_0(x)/(2\pi).
$$
右式 $d^*$ 为余微分，$*^{-1}$ 为逆星号。$u_x$ 只读由一站出发的三个末层键标签，$|u_x|\le C\omega$。以下一般称 $L_c$ 为分量乘子，只用于无标记和。

令 $r$ 为[分量的连接距离](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L172-L204)，$r\le C\ell_0$。记 $\Delta_c=B_c+E_c$，用上页的对数加权 $B_c$。则
$$
     |U_c|\le C b\,\Delta_c,\qquad
                  |U_c|\le C\omega\,\Delta_c^2.                   \tag{3}
$$
第一式直接用 (4)。第二式分两种情形。$W(c)$ 以步长 $r$ 连通，直径不超过 $r |W(c)|$。若 $r|W(c)|<M/8$，整个支撑可放在不绕回的盒中，$V_c$ 闭，从每一分量选一张离开支撑的截面得 $\sum *V_c=0$。故在配对中可减去一个常向量，余量上界为 $C\omega r |W(c)|$。若 $r|W(c)|\ge M/8$，同一上界直接控制 $\|A\|_\infty$。再用 $\ell_0\|V_c\|_1\le C\Delta_c$，即得 (3)。对单个分量的任意数据，可先把不满足闭性、位置及该范数限制的 $V_c$ 定义为零，因而 (3) 可在分量积分的全部非零处使用。

## 一个复数单站乘子的扩展

在所有末层站乘 $P_x$，每份只读该站拥有的角标签，$\sup|P_x-1|\le\gamma$，$\gamma$ 为下文小常数。处在 $W(c)$ 中的乘子和 $L_c$ 一起并入 $\Phi_c$，要求合并后乘子满足[分量费用 (5)](terminal.md#插入和估计)。移除标签从分量变量读取，未移除的以 $x$ 积分变量读取。此处用 $x$ 也记全表时，站点改写作 $y$。在 $W(\sigma)$ 以外，按[原结构作用量](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L116-L138)，恰有一次单点剩余因子 $e^{-g_R(\{y\})}$，把它改成
$$
                         P_y e^{-g_R(\{y\})}.
$$
下面说明原无零和绝对值上下界仍然成立。这里需处理 $P_y$ 复值，因为原 $\mathrm{Expo}$ 的 $g_R$ 取实数。

先限定分量乘子有界，放宽时用上页的截断法。在[气体分片公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L173-L202)中，单点剩余项改成 $P_y e^{-g_R(\{y\})}-1$。结构和与气体和的等式不变。可先写 $P_y=1+\alpha\,\Re(P_y-1)+\beta\,\Im(P_y-1)$。对原点附近的实 $\alpha,\beta$ 它为正，直接改实数 $g_R$ 后用 Theorem B。分量因子可固定为已改好的复值。两端都是这两个变量的有限多项式，故可取 $\alpha=1,\ \beta=\mathrm i$。气体和的高斯缩放同样是逐项换元。

为验证气体界，用一份实数比较数据。分量因子取合并以后的模，$g_S$ 不变，每个连接项改为 $-|g_T|$，剩余项改为 $-|g_R|$，单点剩余项再减去 $2\gamma$。这是同一几何，原[Expo.Bounds 的小量条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L215-L241)只需 $\theta$ 多付 $2\gamma$。在[原参数预留](../diagonal/tilt.md#一次缩小气体的参数)时再为此选小量的固定比例，先定这个 $\gamma$，再取 $\ell_{\min}$。每份比较分片积分中的符号固定，至多有共同的窗口减一因子，因
$$
       |P_y e^{-g_R}-1|\le e^{|g_R|+2\gamma}-1 ,
$$
所求复分片的模逐点不超过比较分片的模。先对比较数据取[GoodOfBounds](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L243-L254)的价格和连接图，就也满足复分片的[抽象气体条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L1352-L1384)。具体地，支撑和可读性相同，有界性及价格中的钉扎绝对积分均由逐点支配，价格求和与几何不动。由[UnitBulk 中从 Good 得绝对值上下界的部分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtUnit.lean#L103-L130)即得所需结论。其余 $g_R,g_T$ 在这里没有被当作可以任意复化的现成定理。

## 以低阶多项式读取全剂量

取
$$
   P_k(z,w)=\sum_{j=0}^{k-1}\frac{z^j w^j}{j!}
             +z^k\left(e^w-\sum_{j=0}^{k-1}\frac{w^j}{j!}\right).
$$
$z=1$ 给完整指数，$z=0$ 处直到 $k-1$ 阶与 $e^{zw}$ 相同。对各分量乘 $P_k(z,U_c)$，同时每站乘 $P_k(z,u_x)$。归一化的无标记结构和记为 $D_k(z)$。当 $\omega=0$ 时 $A=0$，以下假设 $\omega>0$。存在 $\xi_k>0$，使在 $|z|\le\xi_k/\omega$ 上：

* $|P_k(z,u_x)-1|\le\gamma$。这由 $|u_x|\le C\omega$ 和 $\omega\le1$ 得到。把 $\gamma$ 预先再取至多 $1/8$，则 $W(c)$ 内各站合计至多 $e^{B_c/8}$。
* $|P_k(z,U_c)|\le e^{\Delta_c/16}$。由 (3)，非常数项绝对值之和至多
$$
           \sum_{j=1}^k \frac{(C\xi_k\Delta_c^2)^j}{j!}
                                              e^{Cb\Delta_c}.
$$
先取 $Cb<1/32$，再取 $\xi_k$ 小；$\Delta_c\ge1$，每个固定多项式乘 $e^{-\Delta_c/32}$ 有界。故此和可压到 $e^{\Delta_c/16}-1$。合计仍满足上页 (5)。

故 $D_k$ 在该盘内非零，$D_k(0)=1$。它是次数至多 $2kv$ 的多项式，因每个分离族中能读到非零源的分量占有互异的源起点，单站项只在一圈邻域出现。上述截断去除可直接由绝对可积支配完成，或先在圆上用 Cauchy 取得全部有限系数再去截断。

由逐项真实读数公式，
$$
          D_k(1)=Ee^Z,\qquad D_k^{(j)}(0)=E Z^j\quad(0\le j<k).
$$
具体地，先在原积分插入 $e^{z Z}$ 的纯虚参数，按上页结构传递，同一配对用 (3) 和单站界在小复域内继续，再取所需导数和 $z=1$。这也给出 (2)，对直接指数因子用 $|z|\|A\|_\infty$ 及 $|z|\omega$ 的限制即可。

令 $r_k\le\min(1,\xi_k/2)$，在多项式各根上展开以零为基点的对数。$j$ 阶系数绝对值至多 $2kv(\omega/\xi_k)^j/j$，前 $k$ 阶内为 $\kappa_j(Z)/j!$，其中 $1\le j<k$。从第 $k$ 阶起求和并取实部，即得 (1)。在只关心固定低阶累积量的场合，也可先用任意更高阶的多项式，再独立地让测试幅度趋零。

这里没有声称真面指数本身在半径 $\xi_k/\omega$ 内解析无零。大盘内无零的是**特制的多项式**。这个区分允许极小的非零贯穿概率和随 $M$ 缩短的虚周期共存。

## 纯虚源只需变化量小

若把 $Z$ 换成 $\mathrm iZ$，(1) 的左边改为 $\log E e^{\mathrm i Z}$ 与相应累积量多项式之差的模，则**只需 $\omega\le r_k$，无需幅度条件**。的确
$$
       |e^{\mathrm i w}-\sum_{j=0}^{k-1}(\mathrm i w)^j/j!|
                                   \le |w|^k/k!\qquad(w\in\mathbb R).
$$
所以多项式证明中 $\exp(Cb\Delta_c)$ 可换成一，只用 (3) 第二式。为识别 $D_k(1)$ 和原点的导数，直接用实际历史的有界相位，并在纯虚轴上取实参数导数。各阶矩在固定有限环面按[分量费用](terminal.md#插入和估计)可积，允许直接微分。原特征函数严格正，故取对数实部的证明不变。特别
$$
        \left|\log E e^{\mathrm i Z}
                       +\tfrac12\operatorname{Var} Z\right|
                              \le C_4 v\,\omega^4 .               \tag{4}
$$

## 取回单个好键的弱耦合因子

纯虚源的可用区和误差还可改进。令 $g=g_0,\ \ell=\ell_0,\ \sigma=g\ell^4$。对每个固定 $k$，$\ell$ 充分大时，若 $\sigma\omega\le c_k$，则对纯虚偏移有
$$
  \boxed{\quad
   \left|\log E e^{\mathrm i Z}
                -\sum_{j=1}^{k-1}\mathrm i^j\kappa_j(Z)/j!\right|
                      \le C_k v\,(\sigma\omega)^k .
       \quad}                                                     \tag{5}
$$
$c_k,C_k$ 可与 $\ell,N,M$ 无关。即使 $\omega$ 大于一也可用。作如下两处修改。

* 在 $W(\sigma_{\rm fam})$ 外，每个末层键的实主角至多 $gP_w=g\ell^4$，故单站 $|u_y|\le C\sigma\omega$。在该站标签不满足窗口时将单站乘子定义为一即可，实际外部权已含窗口。对 $P_k(z,\mathrm i u_y)$ 只用纯虚 Taylor 余项，故可取 $|z|\le c'_k/(\sigma\omega)$ 而仍有 $\sup|P_y-1|\le\gamma$。
* 每个 $W(c)$ 内，把所有单站的 $u_y$ 与 $U_c$ **先相加**，然后只用一个多项式。所得 $w_c=U_c+\sum_{y\in W(c)}u_y$ 满足 $|w_c|\le C\omega\Delta_c^2$，因各主值角至多 $\pi$。对同一个 $z$ 盘，
$$
       |P_k(z,\mathrm i w_c)|
                   \le\sum_{j=0}^k (C c'_k\Delta_c^2/\sigma)^j/j!
                   \le \exp(\Delta_c/16).
$$
最后一步使用[末层分量的实际扩大](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L169-L204)和[几何常数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L76-L84)。任一非空 $W(c)$ 含半径 $4r$ 的整球，$r\ge K_{\rm win}\ell_1$，$M\ge100r$。故 $\Delta_c\ge|W(c)|\ge c\ell^3$，而上面有限和的对数仅为 $O_k(1+\ell+\log\Delta_c)$。这里若在大分量内逐站单独取多项式，就不能如此吸收。

非零分量多项式的个数和外部单点个数仍分别至多 $v$，因为分量支撑互离且多计一圈已包括所有单站项。重复根展开证 (5)。若还限制原来的实幅度 $\|A\|_\infty\le b\ell$，同一改进也适用于实源，只需把 $b$ 及 $\omega$ 的旧上界取小，给 $e^{|w_c|}$ 留出一半分量费用。以下主要使用不限制幅度的纯虚式。
