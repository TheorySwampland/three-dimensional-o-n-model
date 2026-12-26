# 用有限个格频积分控制整盒模长的复振幅

研究推导，待复核。三维最近邻单位球面，$N\ge2$，二次幂边长 $L$，$V=L^3$，$\beta$ 在有序集内任一紧区间 $J$，$D=\partial_\beta$。记号 $m,\rho,d,B,X_L,A_\rho$ 同[整盒模长](shape.md)。特别 $X_L=L(\sqrt B/m-1)$。本页把该文的逐温度**多项式矩**推进到逐温度**特征函数**。后者在序号与边长同阶的虚场驻点处需要。

## 结论

对任意 $T<\infty$，在 $|t|\le T$ 有
$$
 \boxed{\quad
    D^k\partial_t^p\mu_0 e^{\mathrm i t X_L}
        = D^k\partial_t^p A_\rho(\mathrm i t)+O_{k,p,T}(L^{-\eta})
     \quad (k,p\ge0\text{ 固定}).\quad}                              \tag{1}
$$
可取与固定阶数无关的 $\eta>0$。期望为**严格零场**。论证用一个正小场作中介。对低频平方作振荡高斯积分，高频只须有限次 Taylor 展开。这避开了沿虚轴延拓温度导数时直接用配分绝对值支付指数代价。

## 低格频与高频标记

先取齐次场 $h=L^{-2-\theta}$，写 $\mu=\mu_h$。取 $0<\theta\ll\delta\ll1$，两者可按待估导数阶和允许损失选小。用[平滑截断](../thermal/packet.md#光滑截断与主要估计)的 $W_n,A_n$，$l$ 为不超过 $L^{1-\delta}$ 的最大二次幂。对二次幂 $n<l$ 取高频标记
$$
       R_n=\frac1{2\sqrt V}\langle s,A_n s\rangle,\qquad
       \bar R_n=R_n-\mu R_n.
$$
另取 $W_l$ 非零的所有非零格频，用实正弦、余弦表 $v_a$，归一为 $\sum_x v_a(x)^2=V$，再分别取 $N$ 个分量。指标 $a$ 包含频率和分量，记频率为 $k_a=2\pi b_a/L$，分量为 $\alpha_a$，设
$$
  Y_a=L^{-5/2}\sum_x v_a(x)s_x^{\alpha_a},\qquad
  w_a=W_l(k_a),\qquad \sigma_a=\mu Y_a^2 .
$$
这些 $Y_a$ 两两正交且均值零，由平移、反演和横轴对称性。数目 $M\le C L^{3\delta}$，$\sigma_a\le C/|b_a|^2$ 由[非零频高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)。该支配还给出任意实列 $v$ 上的
$$
               \mu\exp\left(\sum_a v_aY_a\right)\le e^{C |v|^2}.
                                                                    \tag{2}
$$
不同分量直接用固定 $N$ 的 Hölder。按单位长度逐构形有
$$
 \begin{aligned}
        Z&=L(B-\mu B)=P+R,\\
        P&=-\sum_a w_a(Y_a^2-\sigma_a),\qquad
        R=-2\sum_{n<l}\sqrt{n/L}\,\bar R_n .
 \end{aligned}                                                       \tag{3}
$$
由[有限尺寸平滑频带 (2)](../thermal/passage.md#真实倾斜与频带的起始界)，$\|R\|_p\le C_p L^{-\delta/2}\log(2L)$，对任意固定有限 $p$ 成立。

## 加上任意固定数目的高频标记

以下细节用来防止每个高频标记各自付一次小幂。给定温度阶数上限 $k$、允许损失 $\xi>0$，先选极小的 $\epsilon'\le\xi$ 作已知估计的损失，再取 $\delta\le\xi$ 充分小。高频标记数 $b$、额外低频腿数 $j$ 均为固定整数，允许在 $\delta$ 之后指定其有限上限，再取 $\theta$ 足够小。对每一组低格频，记
$$
    T_{b,j}=\kappa_\mu(R_{n_1},\ldots,R_{n_b},
                                     Y_{a_1},\ldots,Y_{a_j}).
$$
当 $b+j\ge2$，对 $0\le u\le k$ 有
$$
  |D^u T_{b,j}|
      \le C L^{1_{\{j\ge1\}}-j/2+
                           C_0(j+u+1)\xi}.               \tag{4}
$$
$C_0$ 为固定常数，指数中无 $b$。只对 $j\ge1$ 处的公式作说明，$j=0,\ b\ge2$ 时直接用平滑频带矩及[有限尺寸变温 (1)](../thermal/passage.md#穿过有限尺寸区间)，正阶温度导数可添一枚真实能量 $U$ 再取剩余导数。

先把低频腿改成强度为 $h$ 的场微分，即改用 $\widetilde Y=h L^{5/2}Y=L^{1/2-\theta}Y$。以下允许每根低频腿为单个复指数，频率上限 $c L^{-1+\delta}$ 中的常数 $c$ 可增大固定倍。$b=0$ 时对数配分的 $j$ 次场微分为 $O(L)$，由[锥管中的对数实部估计](../thermal/passage.md#真实倾斜与频带的起始界)即得。正阶温度导数从该文[统一标量估计 (5)](../thermal/passage.md#统一标量估计)首行乘 $\sqrt V$ 得 $O(L^{1+\epsilon'})$。

对 $b\ge1$，若 $u=0$ 先以**当前**均值 $a_i(H)$ 代替基点均值，即从
$$
       R_n(H)=\frac1{2\sqrt V}\langle s-a(H),A_n(s-a(H))\rangle
$$
开始。$j$ 次场导数后的累积量至多 $C L^{\epsilon'}$，由该文 (2)、(4) 及其实轴插值。若 $u\ge1$，基点 $R_n$ 与温度无关，故先插入一枚 $U$，作同样的场微分，再作 $u-1$ 次温度导数。所有未恢复固定中心的项由该文 (5) 第二行乘 $\sqrt V$ 给出 $C L^{\epsilon'}$。这里 $\epsilon'$ 可以预选很小。使用该表时把允许的频率幂次选得不小于本页 $\delta$，这要求先按 $k,\epsilon'$ 选小 $\delta$，其证明允许后指定固定的场微分阶数，再缩小 $\theta$。

下面恢复固定中心。展开
$$
   R_n(H)=R_n-\langle s,A_n a(H)\rangle/\sqrt V+
                    \langle a(H),A_n a(H)\rangle/(2\sqrt V).
$$
未被场导数打中的修正项在齐次场消失。若有一组非空场导数 $I$ 打在线性项上，则换成一根 $\widetilde Y$，频率为 $k_I$，系数至多
$$
                 \frac{|A_n(k_I) a_I|}{h\sqrt V},
$$
$a_I$ 为当前均值的相应场导数振幅。$k_I=0$ 时系数为零。$|I|=1$ 且无温度微分打在系数上时，它至多 $C$，因为 $a_I=h Q(k_I)$ 乘单位向量，$Q$ 为中心化谱，且
$$
       |A_n(k) Q(k)|/\sqrt V
          \le C n^{3/2}/\sqrt V\le C .
$$
其它情形用 $|A_n(k_I)|\le C L^{-1/2+\delta/2}$ 及 $|D^v a_I|\le C L^{\epsilon'}$，后者见该文 (5) 后的一段。费用至多 $C L^{\delta/2+\theta+\epsilon'}$。一枚常量修正只有在累积量表里没有其它标记时能留下，故 $b=1,u=0$，费用至多 $C\sqrt V L^{-1/2+\delta/2+2\epsilon'}$。

据此依次减少 $b$ 解出用原始 $R_n$ 的读数。每次线性修正使低频腿数从 $j$ 变为 $j-|I|+1$，若多项同时修正就分别计算。付了小幂的修正必使腿数减少或消耗至少一次温度导数，所以共至多 $j+u$ 次，其余修正只付常数。温度导数已用完而仍保留 $U$ 的表，正是尚有一次待插入的温度微分。常量修正至多出现一次。最后每根腿乘回 $L^{-1/2+\theta}$，合并所有损失即得 (4)。若 $u=0$ 且所有反演项的末端仍含有至少一枚高频标记，没有落到常量项，则 $j\ge1$ 时 (4) 的指数还可去掉首项的一次幂。

## 旋转积分路径

令 $I$ 为任意 $b$ 个 $\bar R_n$ 的乘积，允许空积。证明
$$
             \sup_{|t|\le T}|D^k\mu[I e^{\mathrm i tP}]|
                              \le C_{k,b,\epsilon} L^\epsilon .      \tag{5}
$$
这里及下节允许为最终精度预先缩小 (4) 中的损失。写 $c=\sqrt{-2\mathrm i t}$，取实部非负的根。对于 $g\in\mathbb R^M$，$\|g\|\le R_*=L^{13\delta/8}$，置 $Y(g)=\sum_a\sqrt{w_a}g_aY_a$。对任意 $|z|\le1$，
$$
    \log\mu e^{zcY(g)}
       =-\mathrm i t z^2\sum_a w_a \sigma_a g_a^2+O(L^{-1/4}).       \tag{6}
$$
余项的到 $k$ 阶温度导数仍满足同一界，且整个对数的正阶温度导数至多 $C L^{\epsilon_1}$，$\epsilon_1$ 可预选任意小正数。此外
$$
              \frac{\mu[I e^{zcY(g)}]}{\mu e^{zcY(g)}}
$$
及其到 $k$ 阶温度导数为 $O(L^{\epsilon_1})$。为说明最后一处指数，先取比值律下 $b$ 个 $\bar R_n$ 的累积量。其 $z$ 的 $j$ 阶 Taylor 系数用 (4) 乘 $(C_T\sum |g_a|)^j\le(C_T' L^{7\delta/2})^j$。对数的系数也如此。$j\ge3$ 时这些界至多 $O(L^{-1/4})$，且随 $j$ 线性改善指数。$j=2$ 时只有未插入任何标记的对数或至多固定个非空组需要保留这一费用，详见下段。


说明不需按 $b$ 预先选择 $\xi$。$j=0$ 时，单个中心化标记的均值恒为零，多标记的未变温累积量至多是固定次的对数幂。$j=1$ 时因平移不变和每根 $Y$ 非零频，全部为零。$j=2$ 且 $u=0$ 的非空标记表，若反演后仍有标记，用上一节末句即得负幂。剩下所有标记被消掉的项只有如下两种。

* 一枚标记化作常量修正。两根腿必须打在两个不同的均值上，因为 $A_n(0)=0$。
* 一枚或两枚标记各化作一根低频腿，最后读取两腿的协方差。若两枚场微分同时打在一枚线性修正上，则因总动量为零及 $A_n(0)=0$，贡献为零。

按 $Y$ 的归一化，两种贡献的绝对值都至多
$$
      C \sum_a |g_a|^2 \sigma_a
             \prod_{i=1}^b \big(\sqrt L\,|A_{n_i}(k_a)|\,\sigma_a\big).
$$
确实 $\widetilde Y$ 的每次一阶线性替换付 $|A_n Q|/\sqrt V=\sqrt L|A_n|\sigma_a$，常量项由 $\sqrt V A_n(h Q)^2$ 再乘 $L^{-1+2\theta}$ 给同一公式。若考虑相反相位，两腿的乘积用平方和估计。非零贡献要求 $|b_a|\ge c L^\delta$ 且 $n_i\asymp l$，因而 $\sigma_a\le C L^{-2\delta}$，$\sqrt L |A_{n_i}(k_a)|\le C L^{\delta/2}$。上式至多 $C L^{13\delta/4-2\delta-3b\delta/2}\le C L^{-\delta/4}$。这样每个未变温组只有对数幂费用。正阶温度微分最多命中 $k$ 个组，用 (4) 的粗界即可，先按 $k,\epsilon_1$ 选 $\xi$，再选更小的 $\delta$。通过累积量转矩，得到所述比值及其各阶温度导数的估计。

上述 Taylor 计算只需有限项。在 $|z|\le 2L^{1/4}$，复场扰动的逐点模至多 $C_T L^{-5/2+1/4+7\delta/2}=o(h)$。由[锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)无零点，对数在半径 $L^{1/4}$ 内有多项式界，取其实部上界 $C V h$ 再用圆盘估计即可。有限阶插入及温度导数也仅有多项式代价，按多项式展开用单点源微分，每次至少有常数倍 $h$ 的可用半径，见[有限周期实轴插值](../thermal/finite.md#在有限图直接估谱导数)。多项式幂次可仅依赖 $b,k$，故 Cauchy 从某个足够大固定阶起的余项比 $L^{-10}$ 还小。这解释了先指定标记数上限再定所需腿数的次序。

最后做振荡高斯积分。$t=0$ 直接按原表估计。若 $t\ne0$，取
$$
       \alpha=-\operatorname{sgn}(t)(\pi/4-\gamma)
$$
且 $\gamma>0$ 足够小，仅依赖 $J,T,N$。逐构形先在 $e^{\mathrm i\alpha}\mathbb R^M$ 上用标准高斯积分表示
$$
      e^{-\mathrm i t\sum w_a Y_a^2}
       =(2\pi)^{-M/2}\int
          e^{-g^{\mathsf T}g/2+cY(g)}\,d^M g .
$$
这是整函数的普通高斯积分旋转，因 $\cos(2\alpha)>0$。在此路径，以 $g=e^{\mathrm i\alpha}v$，有 $|\operatorname{Re}(ce^{\mathrm i\alpha})|\le C_T\gamma$。由 (2) 且 $\cos(2\alpha)=\sin(2\gamma)$，积分中的绝对值取期望后至多 $C L^{C_{k,b}} e^{-c_0\gamma |v|^2}$，允许插入 $I$ 和到 $k$ 阶的真温度导数，粗糙地逐构形付多项式即可。因此可以去掉 $|v|>R_*$ 的部分，误差小于任意负幂，因 $R_*^2=L^{13\delta/4}\gg M\log L$。

把剩余径向路径转回正实轴。在角度介于零与 $\alpha$ 间的弧上，用 (6) 及比值界，因 $\operatorname{Re}(-\mathrm i t e^{2\mathrm i\varphi})=t\sin(2\varphi)\le0$，半径 $R_*$ 的弧的代价为
$$
     L^{C_{k,b}}\exp(C M\log L-c_0\gamma R_*^2).
$$
这里只旋转共同径向变量，Jacobian 为径向变量的 $M-1$ 次幂，球面积已包含在粗界中。在实轴上 (6) 主项纯虚，故对插入 $I$ 后的期望及其导数可直接按实标准高斯概率积分。中心因子 $e^{\mathrm i t\sum w_a\sigma_a}$ 模为一，导数使用 (4) 的 $b=0,j=2$，求和至多再付 $C L^{3\delta}$。先按目标 $\epsilon$ 和 $k$ 预选 $\epsilon_1,\xi,\delta$ 足够小即得 (5)。若 $I=1,k=0$，还可将 (6) 的首项直接积分，得到
$$
           \mu e^{\mathrm i tP}
             =\prod_a \frac{e^{\mathrm i t w_a\sigma_a}}
                           {(1+2\mathrm i t w_a\sigma_a)^{1/2}}
                              +O_T(L^{-1/4}).                       \tag{7}
$$
平方根取从 $t=0$ 连续的分支。

## 从低频到严格零场

对 $Z$ 用 (3) 及 $R$ 的一阶绝对矩，(7) 的误差改为 $O(L^{-1/4}+L^{-\delta/2}\log(2L))$。横向的 $\sigma_a$ 由[同盒横向谱 (3)](../thermal/casimir.md#纵向响应的离散主项)给出
$$
       \sigma_a=\frac{m^2/\rho}{4\pi^2|b_a|^2+m h L^2/\rho}
                      +O(L^{-2/3+C\theta+\epsilon'}),
$$
纵向的 $\sigma_a\le C L^{-1+C\theta}$ 由[有限盒纵谱 (5)](../thermal/finite.md#在有限图直接估谱导数)。乘积的每项取对数后对非负参数 $w_a\sigma_a$ 的导数不超过 $C_T w_a\sigma_a$。因此上述误差可按 $O(L^{3\delta})$ 个因子合计，质量 $m h L^2/\rho$ 的改动只须付 $C_T L^{-\theta}\sum_{n\ne0}|n|^{-6}$。去掉截断及补齐全部非零格频，费用至多 $C_T\sum_{|n|\ge cL^\delta}|n|^{-4}=O(L^{-\delta})$。于是对某 $c>0$，
$$
       \mu e^{\mathrm i t Z}
          =e^{2\mathrm i t m^2 d g_\square/\rho}
                     A_\rho(2\mathrm i t m^2)+O_T(L^{-c}).           \tag{8}
$$
实正弦、余弦的重数正好对应每个频率及其相反频率，每个频率有 $N-1$ 个横向分量。

对每个给定 $k,\epsilon$，另有
$$
            |D^k\mu e^{\mathrm i tZ}|\le C_{k,\epsilon,T} L^\epsilon .
                                                                    \tag{9}
$$
这里 $\theta,\delta$ 可按 $k,\epsilon$ 重新选取。将 $e^{\mathrm i tR}$ 展到 $b$ 次，按 (3)、(5) 逐项估，每个因子的系数绝对和有界。Taylor 余项求导后至多 $C_{k,b,T} L^{C_k}$ 乘 $|R|^{b+1-k}+|R|^{b+1}$，取期望即可。确实各次显式微分只打在中心常数上，代价为固定体积幂，不随 $b$ 增长。测度求导也如此。先选 $\delta>0$，再令 $b$ 足够大，使 $R$ 的矩界足以吸收 $L^{C_k}$，最后取 $\theta$ 足够小，使前节有限表的估计适用。由始至终无需按标记数缩小 $\delta$。式 (9) 还允许固定次 $t$ 微分。因为 $Z$ 的任意固定阶矩有界，任意阶 $t$ 微分后的粗界是 $C_{k,p} L^{C_k}$，指数不依赖 $t$ 微分阶数。用稍大实区间上的 (9) 和任意高阶实插值即可。

写 $Z_0=L(B-\mu_0B)$。从 $\mu$ 到 $\mu_0$，用[降回零场的式 (5)](../thermal/flat.md#从小场降回零场)。配分比 $g$ 在 $Z$ 中展开，常数项一，其余第 $b$ 项的系数为 $O_b(L^{-b\theta})$，余项在两律下的期望连同到 $k$ 阶温度导数均可由充分高固定阶截断压到任意负幂。乘上 $e^{\mathrm i t Z}$ 仍可这样做，显式求导最多增添只依赖 $k$ 的固定幂。于是 (8) 对 $Z_0$ 在 $\mu_0$ 下成立，可能要缩小 $c$，因 $\mu_0 Z=O(L^{-\theta})$。同样 (9) 及其 $t$ 导数也传给 $Z_0$，用到 $D^k\mu_0 Z=O_\epsilon(L^\epsilon)$，见[零场中心转换 (6) 的证明](shape.md#矩及其变温)。此时左端完全不再依赖 $\delta,\theta$，所以 (8) 可只用一组固定选择，而 (9) 的证明允许每次重选参数。

最后令 $y=L(B/m^2-1)$，它是 $Z_0$ 的仿射函数，系数及各固定阶温度导数一致有界，由[磁化平方 (3)](../thermal/excess.md#任意固定阶的周期差)。按 (8) 及该文的首阶展开，$\mu_0 e^{\mathrm i t y/2}=A_\rho(\mathrm i t)+O_T(L^{-c})$。以 $X_L$ 代替 $y/2$ 再付 $O(1/L)$，用 $|X_L-y/2|\le C y^2/L$。对 (9)，在 $|y|\le L/2$ 以 $\lambda=1/L$ 作 Taylor 展开
$$
              e^{\mathrm i t y/(1+\sqrt{1+\lambda y})}.
$$
每项是 $e^{\mathrm i t y/2}$ 乘 $y,t$ 的多项式及 $\lambda$ 的幂。高阶余项及其固定阶显式温度导数，除相应 $\lambda$ 的幂外，只多付 $y$ 的固定多项式和依赖温度阶数的固定体积幂。另一部分在求导后按任意高固定阶矩估，实际 $X_L$ 的显式温度导数逐构形至多 $C_k L$。由此 (9) 传给 $X_L$，也可带固定的 $t$ 导数。

现在在稍大的温度及 $t$ 紧区间上作高阶实插值。零阶余项已有一组固定的幂次 $c>0$，任意固定高阶导数有 (9) 允许的任意小幂损失，极限式光滑。取插值阶数足够大，即得 (1)，例如可统一取 $\eta=c/4$。
