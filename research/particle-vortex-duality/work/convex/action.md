# 大正质量下的粗标量强凸性

**研究推导，待复核。** 固定 GG 的 $\kappa,d,e$ 与[原中心](../diagonal/period.md#结论)。下面只对**无移除数据的作用**求导。真实律仅用于最后一项带守卫的期望。真实活动密度和此作用的比较、守卫概率及条件积分另计。

## 尺度与结论

令 $N>h$，$a=d5^{-h}$，$g=e\sqrt a$，$\ell=-\log g$，$s=5^{N-h}$，$\epsilon=a/s$。物理质量平方增量及其在最细输入中的改动为
$$
            t=2Be^2/a,\qquad
            \mu_t-\mu_*=\frac{t\epsilon}{2e^2}=\frac Bs .
$$
$B$ 为任意固定的充分大数。环面粗边长 $5^hM$，$M$ 在每个 $N$ 取充分大的容许倍数。以 $Z$ 表示实际粗复标量，$A$ 表示**未经电荷重标的实键角**。在[键角变分](../gauge/probe.md#局部平移恒等式)的记号中应把 $gA$ 换成本页的 $A$。小球解 $F_h(Y,A)$ 的最细单位数据是 $(Y,\bar Y,A)/s$。令
$$
 \mathcal E_q(Y,A)=s\,\mathrm{mE}(h,F_h(Y,A),q),\qquad
 W_q(Y,A)=\mathrm{WW}(\mu_t,h)(q,F_h(Y,A)),
 \qquad V=\sum_q V_q,\quad V_q=g^{-2}\mathcal E_q(gZ,A)+W_q(gZ,A).
$$
$\mathrm{WW}$ 使用下节另选的锐窗。范数用计数测度，标量二阶导数取两个实分量。键的距离按起点计，$d(x,y)$ 表示粗格周期距离。

取内盒 $\Lambda$ 为不交立方块 $D$ 的并，块边长在 $[m,2m]$，$m=\lceil\ell^b\rceil$，$b>0$ 固定。允许在固定物理大盒上用同一小规范，盒外延零。只变动 $\Lambda$ 内的标量，变分 $u$ 向外延零。固定与 $B$ 无关的常数 $p,C_0,C_A,S>0$，要求
$$
 \|Z\|_\infty+g^{-1}\|A\|_\infty\le C_0\ell^p,\qquad
 \frac1{|D|}\sum_{x\in D}\sum_i |A_{x,i}/g|^2\le C_A .
 \tag{1}
$$
特别可取 $p\ge3$，在内盒限制逐站 $|Z|\le\ell^3$。写 $s_D=|D|^{-1}\sum_{x\in D}|Z_x|^2$。则有以下结论。

* 当每块 $s_D\le S$ 时，
    $$
          D^2_{ZZ}V[u,u]\ge
                c\|\nabla u\|_2^2+c B g^2\|u\|_2^2 .                 \tag{2}
    $$
    这里 $\nabla$ 为普通最近邻差分，含跨出内盒的键。对任意 $s_D$，同一下界适用于
    $$
         V^+=V+g^2\sum_{D}|D|\,F(s_D),                               \tag{3}
    $$
    其中 $F$ 为光滑凸函数，在 $[0,S]$ 上为零，$F'(v)\ge L(v-S-1)_+$，$0\le F''\le L$，取 $L$ 足够大即可。
* $V$ 的标量 Hessian 有逐站一致的指数尾。$V^+$ 新增部分局限同块，在距离尺度 $(\sqrt B g)^{-1}$ 上仍有一致的加权行和与二阶矩，见下文 (12)。
* 以 $H_s$ 为[纯 Maxwell 键 Hessian](../gauge/probe.md#读数与结论)。设真实平移不变的增广律在事件 $G$ 上给 (1) 及上述标量块界，$\ell^{2p}\mathbb P(G^c)\le1$。对任意确定实键方向 $w$，允许支撑和位置随格变化，有
    $$
        \mathbb E\!\left[\mathbf1_G
            \left|D^2_{AA}V[w,w]-g^{-2}(w,H_sw)\right|\right]
                \le C\|w\|_2^2 .                                    \tag{4}
    $$
    导数保持标量及小规范固定，角度沿 $A+\lambda w$ 变化。惩罚不改变 (4)。

这里 $c,C$ 及 $L$ 可独立于 $B$。先固定 $B$ 再选锐窗常数 $K'$，最后令 $h$ 足够大。在充分大数构成的半轴上，任意固定紧段内的 $B$ 可共用 $K'$ 与高度门槛。没有要求 $e$ 随 $B$ 变小。

## 任意固定的质量增量与锐窗

用[高度平移](../gauge/restriction.md#无去除区的递推逐步相同)在原环面保留 $h,\ldots,N$，$x_0=\epsilon$，终点格距为 $a$。先以该环面的原 $\mu_*=\mu_*(N,5^NM)$ 为基准。按[质量递推](../diagonal/stability.md#变量和局部界)由细到粗编号 $j=0,\ldots,N-h$，$s_j=5^j$，将 $\mathrm{mm}$ 除以 $s_j^2$ 后记作 $M_j$。$W_j$ 在本节指整套该层相互作用。局部类的域、正速率在选择 $B$ 以前固定。把 $K'$ 视作任意给定且不小于原锐窗常数的数，步前电荷、窗口和小量是
$$
  r_j=g\sqrt{s_{j-1}/s},\qquad P_j=(K')^2(-\log r_j)^8,\qquad
  \lambda_j=r_jP_j,\quad
  \sum_{j=1}^{N-h}\lambda_j\le C(K')^2g(1+\ell)^8=:\lambda_* .
$$

先在**中心**使用[重选锐窗](../gauge/window.md#同输入的总作用比较)。相同中心的新旧 $M_j$ 之差小于一，取 $h$ 足够大即可。于是新中心的局部类与 $|M_j|$ 都有独立于 $K'$ 的上界 $C_*$。具体地，原轨道的提取系数已有固定界，改窗后的系数只多一。只要 $r_j(P_j^3+C_1P_j)$ 足够小，[一步定理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L63-L80)给步密度独立于预留界 $C_1$ 和窗口的局部界。[二次重排](../diagonal/stability.md#线性部分和余项的传递)中的余项按 $(3/5)^k$ 求和，所以重选锐窗证明中的归纳上界可在选 $K'$ 前定好。

现在同用新锐窗，比较该中心与输入相差 $\beta/s$ 的轨道，$|\beta-B|\le1$。在前面各步局部界不超过 $C_1$ 的条件下，[一步微分](../diagonal/stability.md#一步对相互作用的微分)及[线性传递 (5)](../diagonal/stability.md#线性部分和余项的传递)给
$$
 \begin{aligned}
 U_j&:=\|\Delta W_j\|_j+|\Delta M_j|\le C|\beta|s_j/s,\\
 \left|\Delta M_j-\frac{\beta s_j}{sD_j^2}\right|
       &\le C\lambda_*|\beta|s_j/s,\qquad
 D_j=1-\frac{4\kappa\epsilon^2s_j^2}{\mathrm{pin}(j)}\ (j\ge1),\quad D_0=1 .
 \end{aligned}                                                     \tag{5}
$$
为说明常数次序，步密度差的局部界为 $C\lambda_j U_{j-1}$。在从一个端点到另一个端点的线段上，归一局部方向的复扰动可取半径 $c/\lambda_j$，因为 $r_j(P_j^3+(C_1+c/\lambda_j)P_j)=r_j(P_j^3+C_1P_j)+c$。所以导数界中的 $C$ 与 $C_1,K'$ 无关。由传递式得 $\max_{k\le j}U_k/s_k\le C(|\beta|/s+\lambda_*\max_{k\le j}U_k/s_k)$，吸收后得 (5)，仅用到第 $j$ 步以前的界。先取 $C_1=C'(1+B)$ 大于 $C_*+C(B+1)$，也覆盖最细 $|\mu_t|$。再按 [GG 的参数次序与 Good 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L24-L96)在基底中使用此上界，取足够大的 $K'$、相应的 $c_R,\eta$，最后令 $h$ 大到满足上面全部小量条件。这样从 $j=0$ 逐步闭合。新几何和其余条件按[标记盒重建](../gauge/window.md#标记盒的重新构造)取得，只需高处各步的 Good。特别在终点
$$
        \|W_{N-h}\|_{N-h}\le C(1+B),\qquad
                  M_{N-h}\ge \tfrac34 B-C .                       \tag{6}
$$
这里使用 $9/10\le D_j\le1$。此处只在中心应用原有的改窗比较，质量增量由 (5) 另行推进。

此处 $\mu_t$ 也允许下列误差。若最细输入取每层冻结的 $\mu_{*,N}$ 再加 $B/s$，按[层中心的热力学极限](../diagonal/period.md#结论)，先在每个 $N$ 取环面充分大即有 $s|\mu_{*,N}-\mu_*|\le1$，仍在 (5) 的范围。若还加趋零的物理质量误差 $\delta t$，对 $\beta$ 的影响为 $a\,\delta t/(2e^2)$，可把上述余量各留一半。以此方式保留原中心，无须在 $h$ 处重新配平。

## 局部导数与纯角项

对任一固定的正阶 $k$，在 $(Y,A)$ 的固定小球内，有
$$
 \big|\partial_{i_1}\cdots\partial_{i_k}\mathcal E_q\big|
 +\frac{\big|\partial_{i_1}\cdots\partial_{i_k}W_q\big|}{1+B}
 \le C_k \exp\!\left(-c_k\sum_{\nu=1}^k d(q,i_\nu)\right).           \tag{7}
$$
标量及其共轭先独立复化。用[单开关与能量的局部性](../diagonal/fluctuation.md#内部的-hessian-比较)及 (6)，在距 $q$ 最远的一个坐标做开关，缩小复盘取各导数，再将最大距离换为距离和除以 $k$。所取域和速率均与 $B$ 无关。

在 $Y=0$、只对 $A$ 求导时，(7) 中 $W_q$ 的分母可以删去。这里给出直接的逐站证明。令 $S_{j,x}$ 为由高度 $j+1$ 到 $j$ 的步密度 $\mathrm{SS}$，恢复原高度编号。$F=F_h(0,A)$ 的细标量解恒为零。这从小球解的唯一性及整体标量反号得到，对复化角也成立。各级标量数据也为零，见[逐级临界方程](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMini.lean#L77-L87)。所以按[逐站递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L108-L124)，在 $A$ 与零之间取差时，最细初值、所有提取项及真空常数均消失，留下
$$
       W_q(0,A)-W_q(0,0)=
          \sum_{j=h}^{N-1}\sum_{x\prec q}
                          (\mathrm{irr}_j S_j)(x,F) .
$$
$x\prec q$ 表示高度 $j$ 在 $q$ 下的子站，$\mathrm{irr}_j S_j$ 在此构形恰是 $S_j(F)-S_j(0)$。每步 $S_j$ 有独立于 $B,K'$ 的界。按 [GG 的 IrrDecay](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperLoci.lean#L90-L106)，在高度 $h$ 的单开关系统上每项的界为 $C5^{-4(j-h)}$。系统位置取 $x$ 下的任一细点，到 $q$ 下其它细点只差一个高度 $h$ 块的直径。共有 $5^{3(j-h)}$ 项，故全体系统界可和。对这个差如 (7) 取导数即可。

记 $[f]_q=\sum_x e^{-c d(q,x)}|f_x|$，键表按起点合并，以下 $c>0$ 可统一减小。记 $H_{s,q}=\partial_A^2\mathcal E_q(0,0)$。零标量的临界角解线性，纯角部分除常数外严格二次，$\sum_qH_{s,q}=H_s$。确实在最细单位的数据为 $A/s$，将其驻定角放大 $\sqrt s$ 后平均为 $A/\sqrt s$，恰给[纯角能量 (1)](../gauge/probe.md#读数与结论)。对 $V_q$ 用实际坐标求导，令 $E_q(x,y)=e^{-c(d(q,x)+d(q,y))}$，则
$$
 \begin{aligned}
  |(D^2_{ZZ}V_q)_{xy}|&\le C E_q(x,y),\\
  |(D^2_{ZA}V_q)_{xv}|&\le C E_q(x,v)[Z]_q,\\
  |(D^2_{AA}V_q-g^{-2}H_{s,q})_{vv'}|
       &\le C E_q(v,v')\big(1+[|Z|^2]_q\big).
 \end{aligned}                                                     \tag{8}
$$
事实上 $Z$ 导数各带因子 $g$。经典项及相互作用均在 $Y\mapsto-Y$ 下不变，故混合导数在零标量消失，纯角导数减去零标量值后至少有两枚标量。用积分余项与 (7)，把 $[Z]_q^2$ 估成 $C[|Z|^2]_q$ 即可。涉及标量的相互作用项另有 $(1+B)g^2\le1$，零标量的纯角项用上一段。式 (8) 第一行还给 $\sup_x\sum_{q,y}e^{c' d(x,y)}|(D^2_{ZZ}V_q)_{xy}|\le C$，取 $0<c'<c$。其余两行的加权行和右端分别可取 $C[Z]_x$ 与 $C(1+[|Z|^2]_v)$，允许再减小卷积的指数率。

## 平坦数据的标量二次型

记 $H_0=D^2_{ZZ}V(0,0)$。由[软钉消元与小质量界](../gauge/green.md#粗协方差和插值)，经典部分等于自由粗核在两个实分量的直和，另有算子范数 $O(a^2)$ 的改动。这里细格负质量为 $-4\kappa\epsilon^2$，在该页记号中 $\theta=4\kappa a^2$。在零数据没有角标量的交叉二次项。自由核的下界为 $c_0\|\nabla u\|_2^2$，周期格可直接在合并的软钉能量上用相邻块平均差估计。

对相互作用取 $R=\sum_q D^2_{YY}W_q(0,0)$。由[临界解的平移协变性](../diagonal/period.md#线性核与复制)和逐站局部类的对称性，它是平移不变的实对称核。常相位及电荷共轭使两个分量具有相同的核且无交叉项。其行和为 $2M_{N-h}$。事实上在常量实数据 $Y=z$、$A=0$ 上，每站总和平均的 $z^2$ 系数为 $s^{-2}\mathrm{mm}(\mu_t,h)$，见[常模提取的识别](../diagonal/range.md#闭合局部界)。对平移不变核这就是行和的一半。由 (7) 和 (6) 得
$$
 \begin{aligned}
 (u,Ru)&=2M_{N-h}\|u\|_2^2-
       \tfrac12\sum_{x,y} R(x,y)|u_x-u_y|^2\\
      &\ge 2M_{N-h}\|u\|_2^2-C(1+B)\|\nabla u\|_2^2 .
 \end{aligned}
$$
这里 $R(x,y)$ 写一实分量的核。最后一步沿最短坐标路取差，对每个周期位移 $z$ 用 $\sum_x|u_{x+z}-u_x|^2\le C d(0,z)^2\|\nabla u\|_2^2$。乘 $g^2$ 后梯度损失随 $h$ 消失。因 $a^2=o(g^2)$，有
$$
           (u,H_0u)\ge \tfrac{c_0}2\|\nabla u\|_2^2+
                          (3B/2-C)g^2\|u\|_2^2 .                  \tag{9}
$$
这一步只需常模的正增量。与[全频率下界](../gauge/coercivity.md#平坦角时严格正的全局标量核)相比，这里对非常模付出的梯度代价可直接交给经典核。

## 小角与非零标量

写 $f_x=|Z_x|^2+g^{-2}\sum_i|A_{x,i}|^2$，$T(u)=\sum_x [f]_x |u_x|^2$。相互作用对 $H_0$ 的变化，按 (7) 至多为 $C(1+B)g^3\ell^p\|u\|_2^2=o(g^2)\|u\|_2^2$。对经典部分，先在固定 $A$ 时把 $Y=gZ$ 换成零，再将 $A$ 在零处展开到一次。标量反号消去第一步的一次项。两份二次余项总计至多 $Cg^2T(u)$。确实 (7) 的四阶导数给每站上界
$$
            C [u]_q^2\big(g^2[Z]_q^2+[A]_q^2\big)
               \le Cg^2[|u|^2]_q [f]_q ,
$$
对 $q$ 求和并减小卷积的指数率即可。

剩下经典项中两标量一角的导数。常相位使 $D^2_{YY}\mathcal E_q(0,A)$ 对应一个复 Hermite 矩阵，电荷共轭把 $A$ 改为 $-A$ 时共轭矩阵元。因此在零处对任一实角的一阶导数为纯虚矩阵。其配对只读 $\operatorname{Im}(\bar u_x u_y)=\operatorname{Im}(\bar u_x(u_y-u_x))$。用 (7) 对 $q$ 求和，绝对值至多
$$
   C\sum_{x,y,v}e^{-c(d(x,y)+d(x,v))}
                 |A_v|\,|u_x|\,|u_y-u_x|
     \le Cg\,T(u)^{1/2}\|\nabla u\|_2 .
$$
最后用加权 Cauchy–Schwarz 及 (9) 前的位移估计。以小份梯度吸收，得到
$$
       D^2_{ZZ}V[u,u]\ge
        \tfrac{c_0}4\|\nabla u\|_2^2+
           (3B/2-C)g^2\|u\|_2^2-Cg^2T(u).                         \tag{10}
$$
$T(u)$ 的系数独立于 $B$。

## 块平均与软惩罚

先将变分从 $x$ 换到权所在的 $y$。用 $|u_x|^2\le2|u_y|^2+2|u_x-u_y|^2$ 及 $\|f\|_\infty\le C\ell^{2p}$，
$$
            T(u)\le C\sum_{y\in\Lambda}f_y|u_y|^2
                         +C\ell^{2p}\|\nabla u\|_2^2 .
$$
因此固定盒外的数值只需要点截断。各块上将 $u$ 分为块均值和余项，分别用 (1) 及块上 Poincaré 不等式，得
$$
   \sum_{y\in D} f_y|u_y|^2
       \le 2(s_D+C_A)\|u\|_{2,D}^2+
              C\ell^{2p}m^2\sum_{v\subset D}|\nabla_v u|^2 .
$$
$\|u\|_{2,D}$ 取块内计数范数，$v\subset D$ 仅含两端都在块内的键。因 $g^2\ell^{2p}m^2\to0$，由 (10) 得
$$
     D^2_{ZZ}V[u,u]\ge c_1\|\nabla u\|_2^2+
       (3B/2-C_2)g^2\|u\|_2^2-
                     C_3g^2\sum_D s_D\|u\|_{2,D}^2 .               \tag{11}
$$

取 $2L\ge C_3$，可令 $F''$ 在 $S$ 到 $S+1$ 间光滑地从零升至 $L$ 并保持，$F(S)=F'(S)=0$。单块惩罚的二阶型为
$$
    g^2\left(2F'(s_D)\|u\|_{2,D}^2+
        \frac{4F''(s_D)}{|D|}
                 \left(\operatorname{Re}\sum_{x\in D}\bar Z_x u_x\right)^2\right).
$$
于是 (11) 中末项和惩罚二阶型之和至少为 $-C_3g^2(S+1)\|u\|_2^2$。取 $B$ 大到 $C_2+C_3(S+1)\le B$，即可同时得到两项强凸性。若不加惩罚，只在原块界和点截断的交内取值，同样成立。这些集合及逐站圆盘积均为凸集。

令 $P=D^2_{ZZ}(V^+-V)$，按同块内的实分量矩阵元取范数。非对角项至多 $C g^2\ell^{2p}/|D|$，对角项至多 $C g^2\ell^{2p}$，不同块之间为零。故任意固定 $\tau>0$ 有
$$
  \sup_x\sum_y (1+d(x,y)^2)
       e^{\tau\sqrt B g\,d(x,y)} |P_{xy}|
        \ \le\ C g^2\ell^{2p}m^2=o(1),                             \tag{12}
$$
因为 $\sqrt B g\,m\to0$。原 Hessian 用 (8) 给同一左侧的一致常数界。惩罚的尾界只用了块尺度，未把它当成固定格步速率下的一致指数尾。

## 真实律的角方向期望

设 $z_x$ 是全环面真实增广标量。其模长在粗格平移下同分布，因为细格平移 $s$ 个格步保持分块、标量核和辅助噪声的律。记 $U_x=\min(|z_x|^2,C_0^2\ell^{2p})$。任选守卫中的一个完整块 $D$，有
$$
       \mathbb E U_x=\frac{1}{|D|}\sum_{y\in D}\mathbb E U_y
                 \le S+C_0^2\ell^{2p}\mathbb P(G^c)\le S+C_0^2 .
$$
对延零小表上的每个位置有 $\mathbf1_G |Z_x|^2\le U_x$，规范变化不影响此界。这里用原律的平移，事件 $G$ 本身不必平移不变。用 (8) 第三行，先对每个矩阵元取带 $\mathbf1_G$ 的绝对期望，再求和，得
$$
 \sum_q\mathbb E\!\left[\mathbf1_G
       |(D^2_{AA}V_q-g^{-2}H_{s,q})_{vv'}|\right]
                      \le C e^{-c' d(v,v')} .
$$
由 $2|w_v w_{v'}|\le |w_v|^2+|w_{v'}|^2$ 即得 (4)。同理，用 (8) 第二行及 $[Z]_q^2\le C[|Z|^2]_q$ 得 $\sum_q\|\mathbf1_G(D^2_{ZA}V_q)_{xv}\|_{L^2}\le C e^{-c'd(x,v)}$。没有对稀有事件外未截断的标量作任何矩假设。
