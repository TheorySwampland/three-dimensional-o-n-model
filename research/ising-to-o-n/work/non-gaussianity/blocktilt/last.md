# 留一根轴的条件实根与整核饱和的排除

**研究推导，待复核。** 三维最近邻、零场、固定有限整数 $N\ge3$ 的单位球面模型，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取该温度的周期热力学极限。设 W，即磁场自身方差定标的全部标度极限满足四点 Wick 式。沿 $3/2<\rho<2$ 的二荷纪录取[混色磁链](../duplicate/mixed.md#混色的分离极限)的共同子列。下面只用真实分面附近的二阶范数。对 $N=4$ 得到
$$
       \boxed{\qquad K\not\equiv 4\alpha^2G^2 .\qquad}                \tag{1}
$$
所以[内端可积时的真桥小盒矩 (1)](../frame/saturation.md#小盒的结论)在四分量也可只要求该文的宽纪录，无需内端的额外可积纪录。这里 $G$ 为磁核，$K$ 为二荷核，$\alpha$ 为一访系数。没有假设 $b_R/g_R$ 有正下界。

## 只需一侧的一阶响应

固定格点坐标零面，$\Pi$ 表给定面上真实自旋的条件期望。正负侧均为开侧。设 $T$ 是非零实对角无迹阵，取非负非零光滑紧支窗 $v$ 支在负侧。令
$$
     V_R=\sum_i \frac{v(i/R)}{R^3 b_R}\,s_i^\top T s_i .
$$
以下是任意上述分量数的充分条件。设 $t>0$ 任意充分小，在负侧有非负均值一的权 $W_R(t)$，对每根坐标轴 $e$，给定负侧一座固定紧盒中 $e^\perp$ 的全部真实坐标即可读出此权。若
$$
      \limsup_R\|\Pi W_R(t)-1-t\Pi V_R\|_2\le r(t),\qquad
                             r(t)=o(t) ,                            \tag{2}
$$
则 (1) 成立。也可只沿一列 $t\downarrow0$ 使用。权可以是真实指数除以自己的均值，因为在球面上 $s_e^2=1-\sum_{k\ne e}s_k^2$。这里没有要求原指数在体积内有一致矩。

对四分量取 $T=\operatorname{diag}(1,1,-1,-1)$ 和这个真实指数。由[真面一阶展开 (1)](../frame/dose.md#两处分离的响应)，有 $r(t)\le Ct^{3/2}$。这就足以推出 (1)。无需负剂量，也不需要真面似然的全阶展开。

## 正侧的条件四次式

反设 $K=4\alpha^2G^2$ 在穿孔空间成立。任取两根不同坐标轴 $e,j$，置
$$
       Z=s^e+\mathrm i s^j,\qquad
       P=Z/\sqrt{g_R},\qquad B=Z^2/b_R,\qquad
       D_{ej}=\operatorname{Re}B=((s^e)^2-(s^j)^2)/b_R .
$$
$g_R=\langle Z_0\bar Z_{Re_1}\rangle,\ b_R^2=\langle Z_0^2\bar Z_{Re_1}^2\rangle$。位置下标用宏观坐标，对应实际格点。取正侧互异 $x,y$，$a=G(x-y)$。定义
$$
   F_{ej,R}=\operatorname{Re}\left\{
       \frac{B(x)\bar B(y)-4\alpha^2 a^2}{a}
                     -8\alpha^2[P(x)\bar P(y)-a]\right\}
                      -2\alpha[D_{ej}(x)+D_{ej}(y)] .             \tag{3}
$$
末项来自条件化以后不再消失的单点二荷。将 $e,j$ 调换，前面实部不变，末项反号。

给定负侧指定紧盒中 $e^\perp$ 的全部坐标，条件期望记作 $\nu$。固定 $t$，记按 $W_R(t)$ 改权的均值为 $\langle\cdot\rangle_t$。该权不改 $\nu$。对任意正侧读数 $U$，
$$
    \langle|\nu U|\rangle_t
        \le \mathbb E[\Pi W_R(t)\,|\Pi U|]\le C\|\Pi U\|_2,        \tag{4}
$$
由[整面条件独立](../../ising-ii/plane.md#整层-markov-性)及 (2)。$\|\Pi V_R\|_2$ 一致有界，因反射二点有正间隙。以下上界均按充分大 $R$ 或上极限使用。

对每个 $d\ge2$，在 $x,y$ 周围距中心各恰 $\epsilon$ 处各放 $d$ 枚互异卫星 $x_l,y_l$，均在严格正侧，令
$$
    Q_R(u)=
      \nu\left[
         B(x)\bar B(y)
         \prod_{l=1}^d\left(1+\frac{\mathrm i u\bar P(x_l)}{dG(\epsilon)}\right)
                       \left(1+\frac{\mathrm i u P(y_l)}{dG(\epsilon)}\right)
                \right] .
$$
这个实多项式只有实根，允许恒零。确实指定的横向坐标可在有限图上用 $-M|s^\perp-c|^2$ 钉住后送 $M\to\infty$。在[实锥 Lee–Yang 定理 (1)](../../continuity/cone-source.md#实铁磁图)里以 $e$ 为纵轴。钉住时的线性场是任意横向**实**场，二次项为横向负平方。故对 $Z,\bar Z$ 两种变量仍有右半平面稳定逼近，因为 $\Re(p+q)>|\Re(p-q)|$ 在 $\Re p,\Re q>0$ 成立。在 $x,y$ 各取两次固定偏导，其余卫星作[一次截取](../tensor/coarse.md#平面标签的根式交换)，再以 $\mathrm i u$ 乘正数作共同变量。实性来自纵轴整体反号把 $Z$ 变为 $-\bar Z$，横向实场不动。这里不要求两荷数目平衡，也不要求偶性。固定有限负侧资料时可传热力学极限，条件密度的转回同[单轴条件极限](reverse.md#正侧的一份条件资料)，或先在足够大的周期上作全部条件计算再用反射估计。

用[卫星的局部磁平移](satellite.md#两组近点)的同一反射计算，令 $c_d=1-1/d$。按先格距后 $\epsilon\downarrow0$，$Q_R$ 与
$$
     \nu\left[
       (B(x)+2\mathrm i\alpha uP(x)-\alpha c_d u^2)
       (\bar B(y)+2\mathrm i\alpha u\bar P(y)-\alpha c_d u^2)
           \right]                                                  \tag{5}
$$
逐系数的差在倾斜下一次范数趋零。这次须保留两组枚数不同的项。具体每组的卫星磁腿彼此同号，不能内配。反射平方只涉及分离点，两枚真二荷在含磁腿的连通式中可用相应的 $\alpha$ 倍磁平方。每枚卫星的 $1/G(\epsilon)$ 只能由接向本组中心的磁腿抵消，故各组只能保留零、一或两枚，各自系数正给 (5)，不分另一组的枚数。在两侧同时作这一代换，差的真面平方范数趋零，再用 (4) 即可。

固定 $x,y$，对 (5) 中各个条件量在倾斜律下取共同分布聚点，紧性由 (4) 及固定间距的反射矩给出。可先固定 $d$，依次让 $\epsilon\downarrow0$ 再令 $d\to\infty$，因为 (5) 用到的条件量不依赖卫星。由实根性的封闭，在任一聚点上，$c_d$ 改为一后的 (5) 几乎处处为实根四次式。最高项为 $\alpha^2>0$。下文在聚点上仍用 $\nu$ 表示给出的这些条件量。

## 只用根的平方和

置
$$
 \begin{aligned}
    k&=\nu[B(x)\bar B(y)],\qquad h=\nu[P(x)\bar P(y)],\\
    b&=\nu[B(x)+\bar B(y)],\qquad
    m=\nu[P(x)+\bar P(y)] .
 \end{aligned}
$$
前三项实，末项纯虚，由纵轴反号。四次式的常数、二次、三次系数分别是 $k,-4\alpha^2 h-\alpha b,-2\mathrm i\alpha^2m$。四根为 $r_i$ 时，
$$
          \sum r_i^2=4|m|^2+8h+2b/\alpha .
$$
用四个平方的算术几何平均，
$$
  |k|\le\alpha^2\left(2h+\frac b{2\alpha}+|m|^2\right)^2 .
$$
不需要一次系数的值。由此在每个聚点上，
$$
     \nu F_{ej,R}
        \ \le\ 4\alpha^2|m|^2
           +\frac{\alpha^2}{a}
                 \left(2(h-a)+\frac b{2\alpha}+|m|^2\right)^2 .      \tag{6}
$$
左边指 (3) 形成的相同聚点。

在正侧固定紧盒内 $y\to x$ 时，$h-a,b$ 一致紧，$m\to0$ 依概率。前两项由 (4) 及分离的二点、四点反射矩，磁对中心化后只留跨面配对。对最后一项，$\nu s^e=0$，故 $m$ 只读第 $j$ 轴的两点**差**。此差的真面平方范数在取格距极限后随 $y\to x$ 消失，因为所有反射距有正底。由 (4) 得所述结论。因 $a\to\infty$，(6) 给
$$
     \lim_{y\to x}\limsup_R
        \Pr_t\{\nu F_{ej,R}>\eta\}=0\qquad(\eta>0).                \tag{7}
$$
从聚点返回概率可先用闭事件 $\{\nu F_{ej,R}\ge\eta\}$。

## 在小剂量误差内传递正部

有与 $x,y$ 靠近无关的
$$
             \limsup_R\|\Pi F_{ej,R}\|_2\le C.                    \tag{8}
$$
如[真面融合 (5)](../frame/compress.md#用一阶奇性作单位)，在中心化二荷对的反射平方中减掉 $16\alpha^4a^4$，其余由[饱和四点的上界 (1)](../duplicate/square.md#逐阶比较)至多 $C(1+a^2)$。另加的两个单点项只用跨面二点。还可用
$\limsup_R\|\Pi V_R\|_4<\infty$。这是[相向读数 (1)](../flux/bridge.md#结论)对单枚二荷的应用，隔面留正间隙，近侧取四阶的对偶，远侧常数一。对角无迹矩阵是有限个平方差的线性组合。此处只要 $\Pi V_R$ 的平方一致可积。

取 $E_R=\{\nu F_{ej,R}>\eta\}$。由 (4) 的条件独立，$\mathbb E[W_R(t)F_{ej,R}\mathbf1_{E_R}]$ 的绝对值至多
$\mathbb E[W_R(t)|\Pi F_{ej,R}|\mathbf1_{E_R}]$。
只计 $|\Pi F_{ej,R}|\le M$ 的部分至多 $M\Pr_t(E_R)$，其余由 (2)、(8) 上控为
$$
                C/M + Ct/\sqrt M+C r(t)+o_R(1).
$$
第二项用了 $\Pi V_R$ 四阶和 $\Pr\{|\Pi F_{ej,R}|>M\}\lesssim M^{-2}$。按 (7) 先送格距、再合点、再送 $M\to\infty$ 及 $\eta\downarrow0$，得到
$$
           \limsup_{y\to x}\limsup_R
                         \langle F_{ej,R}\rangle_t\le C r(t).
$$
零剂量下 (3) 的均值对固定 $x,y$ 趋零。故再用 (2)、(8)，除以 $t$ 并送 $t\downarrow0$，
$$
     \boxed{\qquad
        \limsup_{y\to x}\limsup_R
                         \langle F_{ej,R} V_R\rangle\le0 .
       \qquad}                                                      \tag{9}
$$

## 换轴消去全部未知三点

将 (9) 对全部有序不同轴对求和。对每个固定 $R,x,y$，$\sum_{e\ne j} F_{ej,R}$ 在坐标轴的全部置换下不变，而 $V_R$ 的置换平均为零。因此左侧取极限前的总和严格为零。有限项上界 (9) 迫使每对在相同的迭代极限中都趋零。另一方面，逐格有
$$
         F_{ej,R}-F_{je,R}
                       =-4\alpha[D_{ej}(x)+D_{ej}(y)] .
$$
由于无迹二次型的二点为两矩阵迹内积乘 $K/4$，若 $\lambda_e=T_{ee}$，则
$$
  \lim_{y\to x}\lim_R
       \langle (F_{ej,R}-F_{je,R}) V_R\rangle
           = -2\alpha(\lambda_e-\lambda_j)
                            \int K(x-z)v(z)\,dz .
$$
迹系数可取同一对平方差核对，其二点是复二荷二点的一半。选 $\lambda_e\ne\lambda_j$，右端因饱和和磁核严格正而非零，矛盾。这证明了充分条件和四分量的 (1)。

上述最后一步没有求单圈三点的值。对三分量若取 $T=\operatorname{diag}(1,1,-2)$，仍待取得 (2) 或另一份可同时由各留轴资料读取、且能给出非平凡一阶响应的权。
