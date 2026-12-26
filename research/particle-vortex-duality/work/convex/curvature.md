# 仅用局部曲率的折叠作用强凸性

**研究推导，待复核。** 取[大正质量的选数](action.md#任意固定的质量增量与锐窗)，$a=d5^{-h}$，$g=e\sqrt a$，$\ell=-\log g$，$s=5^{N-h}$，$t=2Be^2/a$。先定任意充分大的 $B$，再取足够大的 $K'$，最后取充分大的 $h$。下面处理任意大的容许环面。证明直接在 GG 的逐站折叠密度上做，不需共同实小规范，允许非零周期和带孔内区。

## 结论

在粗环面 $\mathbb T$ 上令 $U$ 为任意圆周键，$Z$ 为实际粗复标量。按正向键起点和正向面起点记位置，用周期最大范数距离。记
$$
 D_U u(x,i)=U_{x,i}u_{x+e_i}-u_x,\qquad
 X_p=g^{-1}\arg U(\partial p),\qquad |X_x|^2=\sum_{p^-=x}|X_p|^2 .
$$
这里用面主值，与从细层线性平均得到的真粗面分开。求和用计数测度。令 $R=\lfloor\mathrm{rh}(h)/4\rfloor\asymp K'\ell$。内区 $\Lambda$ 是不交立方块 $D$ 的并，块边在 $[m,2m]$ 内，$m=\lceil\ell^b\rceil$，$b>0$ 固定。取密度中心集 $\mathcal Q\supseteq\{q:d(q,\Lambda)\le R\}$，可取全环面。以 $\Omega=\bigcup_{q\in\mathcal Q}B_R(q)$ 为读数区，$B_R(q)$ 是以 $q$ 为中心的格立方。只在 $\Lambda$ 改变标量，变分 $u$ 外延零。取固定正数 $p,C_0,S_X,S_Z$，在 $\Omega$ 要求
$$
       |Z_x|\le C_0\ell^p,\qquad |X_x|\le C_0\ell^p,\qquad
       \frac{1}{|D|}\sum_{x\in D}|X_x|^2\le S_X
                    \quad(D\subset\Lambda\ \text{为划分块}).          \tag{1}
$$
$x$ 在外区时可只读属于某个 $B_R(q)$ 内部的面，未读分量置零。若连同边带都按块控制面平方平均，则面点界自动成立，取 $p\ge3b/2$ 即可。取 $p\ge3$、$C_0\ge1$ 时，标量可以取逐站半径 $\ell^3$ 的圆盘。所有这些常数在选 $B$ 前固定。

记[GG 折叠密度](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L200-L203)的和为
$$
    V^{\rm f}(Z,U)=\sum_{q\in\mathcal Q} V_q^{\rm f}(Z,U),\qquad
    V_q^{\rm f}=\mathrm{eLh}(h,(Z,U),q)+\mathrm{wLh}(h,(Z,U),q).
$$
设 $s_D=|D|^{-1}\sum_{x\in D}|Z_x|^2$。每块 $s_D\le S_Z$ 时，
$$
    \boxed{\quad D^2_{ZZ}V^{\rm f}[u,u]
          \ge c\|D_Uu\|_2^2+c B g^2\|u\|_2^2 .\quad}                 \tag{2}
$$
加入[块软惩罚](action.md#块平均与软惩罚) $P=g^2\sum_D |D| F(s_D)$，阈值 $S_Z$、斜率常数充分大，则 $V^{\rm f}+P$ 在 (1) 内的全部圆盘积上满足 (2)，不用标量块界。原标量 Hessian 的逐站指数尾和加惩罚后的加权二阶矩界都保持。常数 $c$ 与区域、环面、$B$ 无关。$\Lambda$ 无须连通。保留中心的条件保证凡能直接读到变动标量的折叠站项都已计入。取最小的 $\mathcal Q$ 时，只须在 $\Lambda$ 的 $2R$ 邻域上作点控制。

[角响应](response.md)另在此作用上积分标量。这里和该页均未把真实带移除区的密度误差当成可微函数。

## 折叠、路径与加权求和

给路径 $\gamma:x\to y$，$U(\gamma)$ 是沿路径的键积，乘在 $u_y$ 上将它输运到 $x$。预先为每对站点选一条最短坐标路，反向取逆，记输运为 $T_{xy}$。在边长小于半周期的任一坐标立方内，两端位于盒内时路径也在盒内。另按 [GG 的径向路径与折叠](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L21-L80)，以 $P_{qx}$ 表从 $q$ 到 $x$ 按固定次序的径向路径输运，$\phi_q$ 表折到 $B_R(q)$ 的映射。它在该球上为恒等，$d(q,\phi_q x)\le d(q,x)$，相邻点折成相邻点或同一点。取
$$
       Z^q_x=P_{q,\phi_q x} Z_{\phi_q x},\quad
       u^q_x=P_{q,\phi_q x} u_{\phi_q x},\quad
       A^q=\operatorname{foldA}\big(P_{q,\cdot}\, U\, P_{q,\cdot}^{-1}\big) .
$$
最后一式在键的起点乘相位、终点乘逆相位，按折后方向读主角，坍缩键取零。于是 $V_q^{\rm f}=V_q(Z^q,A^q)$，右侧正是[未折叠站项](action.md#尺度与结论)。最细单位的标量和键角是 $g Z^q/s$ 和 $A^q/s$，且 $g_N^2=g^2/s$。半径 $l$ 内的径向键角由该盒内至多 $C(1+l)^2$ 个面主角相加得到，因 $g\ell^p(1+R)^2=o(1)$ 不跨支。特别所有折叠数据在统一小球内。

以下写 $[f]_q=\sum_x e^{-c d(q,x)}|f_x|$，用到时可把 $c>0$ 减小固定倍数，外部未读的 $Z,X$ 置零。令
$$
      \mathcal T_f(u)=\sum_x [|f|^2]_x |u_x|^2,\qquad
      G(u)=\|D_Uu\|_2 .
$$
在指数求和中，折叠不会引入体积因子。例如
$$
 \begin{aligned}
 \sum_x e^{-c d(q,x)} |u_x^q|^2 &\le C[|u|^2]_q,\\
 \sum_v e^{-c d(q,v)} |A_v^q|^2 &\le Cg^2[|X|^2]_q,\\
 \sum_{x,y} e^{-c(d(q,x)+d(q,y))}|u^q_y-u^q_x|^2
                        &\le C[|D_Uu|^2]_q .
 \end{aligned}                                                     \tag{3}
$$
第三式沿两条径向路径分别与 $u_q$ 相减。三式均可按最远距离 $l$ 求和，路径、面片和指标数只带 $1+l$ 的固定多项式。半径 $l+C$ 内某项 $|f_z|^2$ 至多 $e^{c'(l+C)}[|f|^2]_q$，取 $c'$ 小于左边速率即可。这也适用于 $Z$ 和对标量的偏导，因 $\partial_Z Z^q$ 在折后站点只给一个旋转。由[逐站指数界 (8)](action.md#局部导数与纯角项)得
$$
      \|(D^2_{ZZ} V_q^{\rm f})_{xy}\|
                    \le C e^{-c(d(q,x)+d(q,y))} .                 \tag{4}
$$

说明后面如何更换输运路径。两条从 $x$ 到 $y$ 的路径 $\gamma,\gamma'$ 均在半径 $l$ 的局部立方 $B_l(q)$ 内，长度至多 $C(1+l)$。两输运的比为 $e^{i\theta}$，其中 $|\theta|\le Cg(1+l)^2\sup_{B_l(q)}|X|$。确实可将两条路径都化为同一条坐标路。逐轴把所选方向的步移至开头，保持本轴各步的原次序。交换相邻的不同轴步只添一枚盒内面，因为各轴坐标仍是原路径经过的值。再消去同轴往返段。由 $\bar u_x u_x$ 实，
$$
 \left|\operatorname{Re}\bar u_x
        \big(U(\gamma)-U(\gamma')\big)u_y\right|
 \le |\theta|\,|u_x|\sum_{v\in\gamma'} |D_Uu(v)|
                      +\tfrac12\theta^2 |u_x|^2 .                 \tag{5}
$$
这里先把 $U(\gamma')u_y$ 写成与 $u_x$ 的差加 $u_x$。给每项乘实系数，若对每一中心、每个 $l$，系数绝对和至多 $Ce^{-c l}$，则全部换路的代价至多
$$
        Cg\,\mathcal T_X(u)^{1/2}G(u)+Cg^2\mathcal T_X(u).           \tag{6}
$$
所用路径的盒须在已控制的面内。按 (3) 后的求和法，第一项先得 $Cg\sum_q([|X|^2]_q[|u|^2]_q[|D_Uu|^2]_q)^{1/2}$，再作 Cauchy–Schwarz，两个指数核的卷积可缩成一个较慢的指数核。第二项同样。这里用到实部的相消，直接以相位差的模乘 $|u_xu_y|$ 会留下大于所需质量项的误差。

## 自由核的协变下界

令 $A_s$ 为[零质量软钉标量核](../gauge/green.md#粗协方差和插值)，先取无限格，再用相同字母表示它在环面上的周期化。对实对称标量矩阵 $K$ 记 $K^U_{xy}=K_{xy}T_{xy}$，对键矩阵用两键起点间的 $T_{xy}$。以下证明
$$
 \begin{aligned}
   (u,A_s^Uu)_{\mathbb R}\ge c_1 G(u)^2
       -Cg\,\mathcal T_X(u)^{1/2}G(u)
       -Cg^2\mathcal T_X(u)-C e^{-cR}\|u\|_2^2 .
 \end{aligned}                                                     \tag{7}
$$
标量积取实部。不能从 $A_s$ 的平坦下界直接断言逐项加相位后仍有同一下界。先构造一个在键空间**所有方向**均正定的中间核。

令 $D(p)$ 为三个 $e^{ip_i}-1$ 组成的列向量，$A_s(z)$ 为 $y-x=z$ 的核。对每个 $z\in\mathbb Z^3$ 沿最短坐标路径取差，得实系数的 Laurent 多项式行 $l_z(p)$，满足
$$
     l_z(p)D(p)=e^{ip\cdot z}-1 .
$$
其系数绝对和不超过 $|z|_1$，支撑在 $|z|_1$ 内。由零行和及实对称，
$$
      B_0(p)=-\tfrac12\sum_z A_s(z) l_z(p)^*l_z(p),
         \qquad \widehat A_s(p)=D(p)^*B_0(p)D(p).
$$
$B_0$ 的核有与 $s$ 无关的指数界，故乘子及其一阶导数一致有界。由 $\widehat A_s\ge c|D|^2$，沿 $p=\tau v$ 趋零得 $v^\mathsf T B_0(0)v\ge c|v|^2$。$B_0(0)$ 为实对称矩阵，故在固定零邻域内 $B_0(p)\ge cI/2$。取
$$
     \widehat{\mathcal B}(p)=B_0(p)+L_0\big(|D(p)|^2I-D(p)D(p)^*\big) .
$$
邻域外 $|D|$ 有正下界，$B_0$ 在 $D$ 方向至少为 $c$，交叉块范数有固定界。把交叉项用一半纵向下界吸收，取 $L_0$ 充分大即得 $\widehat{\mathcal B}\ge c'I$ 全频成立。$\mathcal B$ 仍是实指数核，且 $A_s=D^*\mathcal BD$，$D$ 是普通前向差分。周期化后两结论都保持。

现对起点距 $\Lambda$ 至多一格的键表 $v$ 证明
$$
                        (v,\mathcal B^U v)_{\mathbb R}\ge c''\|v\|_2^2 .
$$
先把左右两项都限制到边长 $J$ 的所有平移盒，按起点限制，按 $J^{-3}$ 求和。两起点同盒的覆盖比例与一相差至多 $C d(x,y)/J$，故左侧总误差至多 $C J^{-1}\|v\|_2^2$。先固定 $J$ 使其小于 $c'\|v\|_2^2/4$。每个触及支撑的盒位于已控制的面区，因 $R\gg J$。在盒内选径向规范，对键表按起点乘相位，则 $T_{xy}$ 与一相差至多 $C_J g\ell^p$。每盒与平坦核的主子阵相比，二次型代价至多 $C_Jg\ell^p$ 乘盒内平方和。取 $h$ 充分大即得所需界。盒间从未粘合规范。

取 $v=D_Uu$，展开 $(v,\mathcal B^U v)_{\mathbb R}$。每项在端点 $x',y'$ 上配对，其中 $x'$ 是第一条键的起点 $x$ 或终点，$y'$ 同理。输运经过 $x',x,y,y'$，中段用 $T_{xy}$。当 $d(x,y)\le R/10$ 且配对不为零时，换成 $T_{x'y'}$ 的两条路径均在 $x'$ 的 $R$ 球内，更精确地所需半径至多 $d(x,y)+2$。故用 (6) 即可。其余项在换路前后按 $\mathcal B$ 的指数尾付 $Ce^{-cR}\|u\|_2^2$。全部换路后系数正是平坦的 $D^*\mathcal BD$，因每个端点对都乘同一个 $T_{x'y'}$。这就证明了 (7)。

## 逐站 Hessian 的比较

记 $K_q=D^2_{ZZ} V_q(0,0)$，这里用**未折叠**的站项。记 $H_0=\sum_{q\in\mathbb T}K_q$，包括全部平坦中心。每个 $K_q$ 均为实对称标量核乘两分量的单位阵。令 $\mathcal T=\mathcal T_X+\mathcal T_Z$，则
$$
 \left|D^2_{ZZ}V^{\rm f}[u,u]-(u,H_0^U u)_{\mathbb R}\right|
       \le Cg\mathcal T(u)^{1/2}G(u)+Cg^2\mathcal T(u)
                               +Ce^{-cR}\|u\|_2^2 .                \tag{8}
$$

先与 $\sum_{q\in\mathcal Q}(u^q,K_q u^q)_{\mathbb R}$ 比较。在 $V_q$ 中取两次实际标量导数后是 $\mathcal E_q+g^2W_q$ 对 $Y$ 的两次导数，求值在 $(gZ^q,A^q)$。由[局部导数 (7)](action.md#局部导数与纯角项)和 $(1+B)g^2\le1$，需要的各阶核估计都与 $B$ 无关。标量反号消去其一次项，角的一次导数由[常相位和电荷共轭](action.md#小角与非零标量)给纯虚 Hermite 矩阵。代入 $u^q$，只需估计 $\operatorname{Im}(\overline{u^q_x}(u^q_y-u^q_x))$。由 (3)，角一次项每站至多 $Cg([|X|^2]_q[|u|^2]_q[|D_Uu|^2]_q)^{1/2}$。固定角时先对标量展开，再对零标量下的角展开，其余项每站至多 $Cg^2([|Z|^2]_q+[|X|^2]_q)[|u|^2]_q$。求和得到 (8) 右端前两项。

再把每站 $(u^q,K_q u^q)_{\mathbb R}$ 中距 $q$ 超过 $R/4$ 的任一坐标舍去。由 (3) 和逐站指数尾，总代价至多 $C e^{-cR}\|u\|_2^2$。留下的点均未经折叠，输运经过 $x,q,y$，用 (6) 换成直接的 $T_{xy}$。补回未折叠核的尾部及 $q\notin\mathcal Q$ 的平坦核时仍只付 $Ce^{-cR}\|u\|_2^2$，后者因 $d(q,\Lambda)>R$。所得正是 $(u,H_0^U u)_{\mathbb R}$，证明 (8)。

在[平坦标量二次型](action.md#平坦数据的标量二次型)中，$H_0=A_s+E_s+g^2 W''$，其中 $E_s$ 的逐行绝对和至多 $Ca^2$，由[软钉的小质量核差](../gauge/green.md#粗协方差和插值)。$W''$ 表总相互作用按归一标量的 Hessian，行和为 $2M_{N-h}\ge3B/2-C$，核的指数界为 $C(1+B)e^{-c d(x,y)}$。因此
$$
 (u,(W'')^Uu)_{\mathbb R}
      =2M_{N-h}\|u\|_2^2
          -\tfrac12\sum_{x,y}W''(x,y)|u_x-T_{xy}u_y|^2
      \ge (3B/2-C)\|u\|_2^2-C(1+B)G(u)^2 .
$$
最后一步沿坐标路取协变差。对固定距离 $l$，每条键至多落入 $C(1+l)^6$ 个相关端点对的路径，指数足以求和。$E_s^U$ 保留绝对行和界。预取 $K'$ 足够大使 $e^{-cR}\le g^2$。由 (7)–(8) 用小份梯度吸收交叉项，得
$$
 D^2_{ZZ} V^{\rm f}[u,u]\ge c_2 G(u)^2+
         (3B/2-C)g^2\|u\|_2^2-Cg^2\mathcal T(u).                    \tag{9}
$$
所有距离速率在选 $K'$ 前已固定。

最后按[块平均与软惩罚](action.md#块平均与软惩罚)对 $|u_x|$ 做普通 Poincaré，因 $\big||u_{x+e_i}|-|u_x|\big|\le |D_Uu(x,i)|$，仍可用 $G(u)$ 控制。具体地
$$
   \mathcal T(u)\le C\sum_D (S_X+s_D)\|u\|_{2,D}^2
                      + C\ell^{2p}m^2 G(u)^2 .
$$
卷积移到原点时也先对 $|u_x|$ 做差，因此边带不需额外块界。$g^2\ell^{2p}m^2=o(1)$，代入 (9) 即得 (2) 和加惩罚版本。惩罚核的加权二阶矩直接用[原估计 (12)](action.md#块平均与软惩罚)。

## 真实面与主值面的坏块

在任意上述真实 GG 周期增广律中，记 $\mathfrak f$ 为最细格动能归一的真面，$X_j^{\rm lin}=5^{-(N-j)/2}\mathcal Q_{N-j}\mathfrak f$ 为高度 $j$ 的真实线性平均。取任意一组 $k$ 个不交格立方 $D$，边长在 $[m,2m]$。称 $D$ 坏，若有一面起点在 $D$ 且 $X_p\ne X_h^{\rm lin}(p)$，或 (1) 的块均方超过充分大的常数 $S_X$。则
$$
       \boxed{\qquad
          \mathbb P(\text{指定的 }k\text{ 块全坏})
                             \le \exp(-c k m^3).
                  \qquad}                                         \tag{10}
$$
允许把受检区域改成各块的固定倍扩大，常数相应改变。该式只处理曲率障碍，没有断言真实标量的同一联合概率界。

按[真粗面收缩和实面提升](../guard/half.md#实面提升与角字符)，任何最细实面线性表的次高斯参数至多其二阶范数。每层从细到粗的归一线性算子均为收缩。在某一块 $D$ 上，若 $j=h,\ldots,N$ 时该块及其两格邻域的所有后代面满足 $g_j|X_j^{\rm lin}|\le1/100$，则真实粗键的主值面与线性平均一致。这里取后代面时包含该邻域下方各站起始的全部面，可直接用[逐步主值等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtAvg.lean#L24-L68)，从最细开始应用于四角都在邻域内的面。因此坏块至少满足以下一项。

* $\sum_{p^- \in D}|X_h^{\rm lin}(p)|^2>S_X |D|$。
* 某一级 $j$ 的某个所列后代面上 $|X_j^{\rm lin}|>1/(100g_j)$。

先选出至少 $c'k$ 个块，使扩大的后代在最细层有不交支撑。确实每个所列面读数的最细支撑只需在原高度 $h$ 的固定格步邻域下，由[五进偏移公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtForm.lean#L123-L134)可取再扩大两格。由于原块不交且大小可比，扩大的相交图度数有界，逐个取块并排除其邻居即可。

在子族的每块上指定第一类整表，或指定第二类的一层一面。把相应线性读数拼成向量 $Y$。最细系数映射的算子范数不超过一，因为不同块支撑不交，每块只取一层的部分行。于是对 $0<\theta<1/2$，用独立标准高斯向量线性化平方，得 $\mathbb E e^{\theta\|Y\|_2^2}\le(1-2\theta)^{-\dim(Y)/2}$。固定 $\theta=1/4$，第一类每块至多 $3|D|$ 个坐标，取 $S_X$ 足够大，其指数代价给因子 $e^{-c m^3}$。第二类给 $C e^{-c/g_j^2}$。对各第二类块求并，每块的和上界为
$$
          C m^3\sum_{j=h}^N 5^{3(j-h)}
                            \exp(-c5^{j-h}/g^2)
                       \le \exp(-c'/g^2) .
$$
它也小于 $e^{-c m^3}$。指定类别的求和逐块进行，故得 (10)。这只使用原模型的线性次高斯上界，不要求各块独立。

特别，在规则铺分的块邻接图上，任一固定邻接半径下，指定块属于大小至少 $k$ 的坏连通分量的概率至多 $e^{-c'' k m^3}$。因为从它出发的 $k$ 点连通集可用至多 $2k$ 步的树遍历编码，个数仅为 $C^k$。这个推论仍允许任意大的环面。
