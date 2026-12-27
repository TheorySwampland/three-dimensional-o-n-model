# 在一枚弱桥时间位置上选择另开桥的窗

**研究推导，待复核。** 取[真实终点的一访与有序二访](../frame/restart.md#结论)的三维最近邻零场、$N=3,4$、偶周期磁化率端点原温度周期极限、W、$3/2<\rho<2$ 宽二荷纪录、严格向外幂和有效图列 $q$。该页的[多添普通桥](../frame/restart.md#多添普通桥)允许按弱桥任意选择一个**乘数**。这里还允许根据弱桥一枚真实标记的位置选择每个额外普通编号的整张时间窗，不用位置上的连续性。

## 结论

体积窗含格胞测度 $d\ell=s^{-3}\#$ 及 $1/\sqrt{g_s}$。非负光滑窗 $f$ 在所用开区 $D$ 有正底，按 $V_q(f,f)=V_q(W,f)=1$ 归一。$W$ 是任意非负弱端。设 $\Pi_n$ 是一条 $W\to f$ 和 $n$ 条 $f\to f$ 的共表，前者编号零。$L_i$ 是第 $i$ 条实际时间除以 $m_s=s^3 b_s$ 的格点位置测度。取
$$
 A_i(g)=\frac{g(a_i)g(c_i)}{f(a_i)f(c_i)},\qquad
 d_g(y)=\frac{1}{2 b_s}\langle z_y^2\bar z_g^2\rangle_q ,
$$
$a_i,c_i$ 为实际端点，$0\le g\le C f$ 为固定光滑窗，零分母略去。$z_y$ 是未定标格点复腿，$z_g$ 含定标。给定 $I,J\Subset D$ 两座紧盒。对任意固定 $k$、一致有界的格点函数 $\psi_i(x,y)$、只看零号桥和 $x$ 的读数 $|H|\le C(1+L_0(D')^p)$，有
$$
 \begin{split}
 &\int d\Pi_k\int_I L_0(dx) H
             \prod_{i=1}^k A_i(g_i)\int_J\psi_i(x,y)L_i(dy)\\
 &\qquad =
   \int d\Pi_0\int_I L_0(dx) H
                 \prod_{i=1}^k\int_J\psi_i(x,y)d_{g_i}(y)d\ell(y)
         +o(1).
 \end{split}                                                       \tag{1}
$$
第一行的乘积逐编号包括其后的积分。$D'\Subset D$ 可取覆盖各测试的紧区。$\psi_i$ 可随 $s,q,W$ 改变，它在新桥上的依赖只有 $x,y$。$d_g$ 可按[分离角词](../frame/chamber.md#结论)一致换成 $\alpha p_g^2$，$p_g=G*g$，$\alpha=1/\sqrt2$。另加任意固定数目的无标记普通对或更换弱桥终窗至 $0\le l\le C f$ 也可以，终窗比放在 $H$ 内。

## 让弱端只占一小份

对任意当前图，设
$$
  D_y(u,v)=\frac{\langle z_y^2\bar z_u\bar z_v\rangle_q}{2b_s},
               \qquad d_g(y)=D_y(g,g).
$$
给定 $M\ge1$，先将 $I,J$ 都限在 $D_y(W,f)\le M$ 的位置。记留下的格点为 $I_M,J_M$。先取 $g\ge c f$，$c>0$ 固定。$d_g$ 有统一正底。由[一访 (7)](../traceaxis/active.md#只需二荷探针的相对方向)，
$$
  D_y(W,W)\le D_y(W,f)^2/d_f(y),\qquad
            d_{g+\tau W}(y)\le(1+C_{M,c,g}\tau)d_g(y)
                       \qquad(0\le\tau\le1).
$$
对任意固定 $n\ge1$ 及 $x\in I_M,\ y_i\in J_M$，有逐点测度上界
$$
 \boxed{\quad
     \int L_0(dx)\prod_{i=1}^n A_i(g)L_i(dy_i)\,d\Pi_n
         \le C_{M,c,g}\, n\ d\ell(x)\prod_{i=1}^n d_g(y_i)d\ell(y_i).
        \quad}                                                      \tag{2}
$$

确实，在 $y_0=x,y_1,\ldots,y_n$ 都插入正二荷，所有负端都用 $v=g+\tau W$。真时间切口给
$$
 \frac{\left\langle\big(\prod_{i=0}^n z_{y_i}^2\big)
                                   \bar z_v^{\,2n+2}\right\rangle_q}
                   {(2n+2)!\, b_s^{n+1}}
    =\int\prod_{i=0}^n \frac{T^i_{y_i}}{b_s}\,
                     d\Pi_{(v,v)^{n+1}}
    \le\prod_{i=0}^n d_v(y_i).
$$
每枚标记对应一根桥，负腿全同，消掉全部排列数后恰为指定编号，重位置也照标号使用。上界是固定一侧荷源的[同号 Rayleigh](../tensor/field.md#有限图的单边式)，每两枚同号腿为一组。展开中只留第零根的第一端取 $\tau W$、余端全取 $g$ 的项，再以 $g\ge c f$ 支付第零根的第二端。取 $\tau=1/n$ 即得 (2)，因为 $(1+C_{M,c,g}/n)^{n+1}$ 一致有界。此处不会出现随阶数指数增长的配对常数。

## 按标记选择经验平均

以 $0\le\psi(x,y)\le1$ 为例，先只在 $J_M$ 上读取。记
$$
     Y_i(x)=A_i(g)\int_{J_M}\psi(x,y)L_i(dy),\qquad
     d(x)=\int_{J_M}\psi(x,y)d_g(y)d\ell(y),\qquad
               \bar Y_a(x)=a^{-1}\sum_{i=1}^a Y_i(x).
$$
在 $L_0(dx)\mathbf1_{I_M}d\Pi_a$ 下，先送格距、后 $a\to\infty$，则
$$
              \bar Y_a(x)-d(x)\longrightarrow0
                     \quad\text{于任意固定次均值}.                  \tag{3}
$$
说明上偏。给定 $\eta>0$，对任意整数 $n$ 展开 $(\bar Y_a/(d+\eta/2))^n$。有重复编号的项总费用在格距上极限下至多 $C_{n,\eta}/a$。这里及下文使用[共表的一致性与时间高矩](../frame/restart.md#多添普通桥)，可把保留零号及任意固定批编号的边缘换成原来只取这些编号的测度。对每个固定 $a$ 其总变差误差趋零，带有限次数总时间可用相应高矩撤截；换回去后所用上极限界与 $a$ 无关。无重复项用 (2) 至多为
$$
              C_M n\int_{I_M}
                       \left(\frac{d(x)}{d(x)+\eta/2}\right)^n d\ell(x).
$$
$d$ 一致有界。先令 $a\to\infty$，再令 $n\to\infty$，得 $\bar Y_a>d+\eta$ 的质量趋零。

为取下偏，先将 $\psi$ 换成 $1-\psi$。只须再知 $\psi=1$ 时的集中。此时位置窗 $\mathbf1_{J_M}$ 与 $x$ 无关，虽可随格距变，仍有
$$
 \lim_{a\to\infty}\limsup_s
                    \int |\bar Y_a-d|^2\,d\Pi_a=0 .
$$
确实，任意固定的一、两个普通编号可先去掉弱桥。单编号一次、双编号各一次分别在 $q$ 上由同号的二、四负腿公式给出，与 $d$ 和 $d^2$ 的差趋零。对第一坐标有正间隙的两枚标记用分离角词的统一收敛，对近等高部分用上节同号 Rayleigh 乘积上界。相同编号的项只须二阶有界。由更高次矩及 Cauchy 可乘 $L_0(I)$，于是得到 (3) 的下偏。全部固定次均值的提升仍由单编号高矩及 Jensen。

由[一访的绝对误差](../frame/restart.md#结论)，随 $M\to\infty$，$I\setminus I_M$ 上的零号桥时间一次均值趋零。$J\setminus J_M$ 的体积也趋零，普通桥在其上一次时间按去弱桥后的 $d_g$ 支付即可。两处的误差都可再乘固定次总时间，先格距后编号上极限下用上述一致高矩。故 (3) 可去掉两处限制。一般非负 $g\le C f$ 可用 $g+\epsilon f$，统一误差由 $O(\epsilon)$ 乘普通总时间支付。带符号 $\psi$ 拆开使用。

最后将 (1) 左边换到 $a$ 个普通编号，在其中等权取互异的 $k$ 个。换为有放回平均的误差为 $O_k(1/a)$，由固定编号的高矩控制。用 (3) 逐项得到 (1)，再把边缘换回。若另有无标记对，可如[原经验比较](../saturation/weak/extra.md#只需两次同号试验)最后读取，末态的磁矩误差同样只乘固定次总时间。

这里对观察位置仍有限制。把 $x$ 换成依赖零号桥整条步列的报告，(2) 所用的一次切口不会自动给出同样的成本。
