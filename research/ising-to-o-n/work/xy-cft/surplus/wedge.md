# 同号外积同时受二荷与单态控制

**有限图恒等和逐不动场推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取任一伸缩不动磁聚点。在[纯磁径向空间](../oddgain/fixed.md#有限带在真球上的矩)以 $L_k,M_k$ 表内部角荷 $k\ge1$ 的第一、第二能量，计重数。令 $d_\varepsilon$ 为内部 $O(2)$ 不变部分除去真空的最低能量。则
$$
 \boxed{\qquad
            2(L_k+M_k)\ge L_{2k}+d_\varepsilon,\qquad
           M_1\ge\tfrac12(\Delta_2+d_\varepsilon)-\Delta .
       \qquad}                                                      \tag{1}
$$
这里 $L_1=\Delta$、$L_2=\Delta_2$。方法是把[差荷行列式](../surface/determinant.md)放入[半和差的 Gram 展开](../report/wire.md#两种频率在同一实内积表中)。第二个自配对留下真正的中性单态，而未换成一般偶部谐波。

## 有限图的三个内积

在任一零场铁磁 XY 的有限图，$T,H$ 是净荷 $k$ 的两张互离标签表，$Q,J$ 是另两张。记 $Z(P)=\exp(iP\theta)$，$C(P)=E Z(P)$，$W(P)=\cos(P\theta)$，$P\theta$ 表按各点整数系数求和。则
$$
 \begin{aligned}
 &\left|C(T-Q) C(H-J)-C(T-J) C(H-Q)\right|^2\\
 &\quad\le 2 C(T+H-Q-J)\operatorname{Cov}(W(T-H),W(Q-J)).
 \end{aligned}                                                       \tag{2}
$$
只要角荷为整数，这里也允许表内或表间位置重合。净荷相同只用于下文解释右侧能带。

取独立两份自旋，写 $\theta=\alpha+\eta,\ \theta'=\alpha-\eta$，给 $\alpha,\eta$ 各取乘积 Haar 先验。共同作用为
$$
                  \exp\left(2\sum_e J_e
                         \cos(\nabla_e\alpha)\cos(\nabla_e\eta)\right).
$$
所以 $B(f,g)=E[f(\alpha)\overline{g(\eta)}]$ 是半正定内积，逐边展开即得非负权的平方和。取
$$
        f(\alpha)=e^{i(T+H-Q-J)\alpha},\qquad
        g(\eta)=\sin((T-H)\eta)\sin((Q-J)\eta).
$$
有
$$
 \begin{aligned}
      B(f,f)&=C(T+H-Q-J),\\
      B(g,g)&=\tfrac12\operatorname{Cov}(W(T-H),W(Q-J)),\\
      B(f,g)&=\tfrac12[C(T-Q) C(H-J)-C(T-J) C(H-Q)] .
 \end{aligned}
$$
第二行用 $2\sin(P\alpha)\sin(P\eta)=W(P)(\theta')-W(P)(\theta)$。第三行按第一组指标的恒等式
$$
    2i\, e^{i(T+H)\alpha}\sin((T-H)\eta)
                       =Z(T)Z'(H)-Z(H)Z'(T)
$$
及第二组的相应共轭式计算。Cauchy 即得 (2)。

## 在径向内积中取幂

各标签只取 $\pm1$，全部位置互离，先在零场自由穷竭，再在所选磁聚点的实现列上送格距。式 (2) 两侧每个位置都出现两枚真实磁腿，故乘上相应单位仍成立。按[分离磁点极限](../../ward/flux/chart.md)取得同式，$Z(P)$ 现在为复磁点词，$W(P)$ 为其实部。对 $T,H$ 取单位球内非零位置，$Q,J$ 取相应球面反演位置，净荷符号照旧。在反演以前将内侧点表共同缩放 $\sqrt s$，外侧为缩放后的反演。所有权重同样逐点匹配。对径向向量记
$$
        (P,Q)_s=\langle[P],s^D[Q]\rangle,\qquad
                      \|P\|_s^2=(P,P)_s .
$$
则
$$
 \boxed{\begin{aligned}
  &\left(\|T\|_s^2\|H\|_s^2-|(T,H)_s|^2\right)^2\\
  &\qquad\le
      2\|T+H\|_s^2
                 \|W(T-H)-E W(T-H)\|_s^2
        \le C_{T,H}s^{L_{2k}+d_\varepsilon}.
 \end{aligned}}                                                      \tag{3}
$$
式中 $T+H$ 表两张同号表的拼接。第二份读数确为 $O(2)$ 不变，因 $T-H$ 净荷零且取实部。这里不用对复中性词的内部反射奇部给出单态界。

因[径向热迹](../copy/purity.md#结论)，低能带有限维。磁点词稠密，可选 $T,H$ 使二者的外积在前两份本征向量的外积上非零。确实取该二维空间上的两个独立投影，位置小扰动可避开彼此并保留非零性。左侧括号等于两向量各作用 $s^{D/2}$ 后的外积范数平方，故至少为 $c_{T,H}s^{L_k+M_k}$。令 $s\downarrow0$ 得 (1)。

特别有 $M_1\le\Delta+1$，见[首态的一级后裔](../surface/determinant.md#谱底与第二个能量)，故同样得到 $d_\varepsilon+\Delta_2\le4\Delta+2$。由[全部偶部的下界](../operator/mirror.md)有 $d_\varepsilon\ge\Delta_2$。若此处为严格隙，(1) 就比 $M_1\ge \Delta_2-\Delta$ 多保留该隙的一半。

## 与观测的门槛

在[分层抽稀](../clock/thin.md)中，所需能量门槛为 $A_*=\Delta_2(1-\Delta)/(2-\Delta_2)$，且 $A_*<\Delta_2$。因此若
$$
     d_\varepsilon>\Delta_2+
        \frac{2(\Delta_2-1)(\Delta_2-2\Delta)}{2-\Delta_2},
                                                                    \tag{4}
$$
则 $M_1>A_*$。这只是 (1) 的代数推论，并未给 (4)。若有其它办法直接检测等时线性磁迹上方的盲态，则不必对全部荷一第二态使用 (4)。

## 小于双倍增量时排除等号

进一步写 $h=\Delta,\ y=\Delta_2,\ d=d_\varepsilon,\ a=M_1$。有
$$
      \boxed{\qquad a<2y-3h
            \quad\Longrightarrow\quad 2(h+a)>y+d .\qquad}           \tag{5}
$$
这个区间包含 $a\le A_*$，因为
$$
       2y-3h-A_*=\frac{(3-2y)(y-2h)}{2-y}>0.
$$
所以 (4) 的严格大于也可改成大于等于。

反设 $a<2y-3h$ 且 $2(h+a)=y+d$。于是 $a<h+1$，因 $y<3/2,\ h>1/2$。用一荷磁态 $Z$、[二荷底态](../surface/curvature.md) $Y$ 和[最低非真空单态](../oddgain/simple.md) $\varepsilon$，均为单重标量初级。这里 $Z,Z^-$ 也表示相应的一荷点场。二荷最低层同两枚同号单腿的配对不为零，见[各荷的相邻磁转移](../surface/atom.md)及[逐不动场的两通量](../oddgain/fixed.md)。按 (3) 的证明选 $T,H$ 使前两个能级的外积非零。以 $B=Z\wedge A$ 表其在最低外积能带中的归一方向，$A$ 为单位能量 $a$ 态。它是标量初级，因为此带在首个一级后裔以下，见[酉界](../stress/radial.md#截能生成元)。用 $U\wedge V=(U\otimes V-V\otimes U)/\sqrt2$。在 (2) 的两个自配对上，最低投影必然非零，否则 (3) 的幂次提高。三个归一化方向分别是
$$
        X_f=\Omega\otimes Y,\qquad
       X_g=\Omega\wedge\varepsilon,\qquad B=Z\wedge A
$$
（允许无关的常相位）。

### 在长环内加入共同读数

给定两枚互离点的实中性词 $W=\Re(Z^+(x)Z^-(v))$，$x,v$ 非零。则
$$
        2\langle B;W\otimes W;B\rangle
         = \langle X_f;W\otimes W;X_f\rangle
                         +\langle X_g;W\otimes W;X_g\rangle .       \tag{6}
$$
分号两端按无穷远、原点的径向配对书写。

说明等号怎样传给中间的矩阵元。先以任意实光滑权在两只互离小窗内平均，记
$$
         g_0(\alpha)=\int k(x,v)\cos(2\alpha_x-2\alpha_v)\,dx\,dv .
$$
原格每个点各用两枚磁单位。(2) 的三份乘积在中间同时放
$$
                   K_t=(1+t g_0(\alpha))(1+t g_0(\eta)),
                       \qquad t\in\mathbb R ,
$$
仍为 Gram 内积，因两槽的测试各乘同一个函数。可以改成 $K_t$ 和径向镜像两项的平均，后者的窗权及共形因子一并反演。取平均仍是半正定内积。不同环带内可独立作这样的平均。原格先用真实格胞求和，再传磁场极限。此步的重叠读数和矩收敛按[半和差正核](../oddgain/neutral.md#以角度半和差作正核)。明确地，$\cos(2\alpha_x-2\alpha_v)$ 是两副本同向的两枚偶极之积的实部，$\eta$ 对应第二副本反向。重叠点在相互分离的小窗中积分，二次项的每个近对用两副本的 Wick 得局部幂 $4h<3$。不同带之间有正距，故每次有限项可在极限中取值。一次导为 $2W\otimes W$ 的同步平均。这里是两层使用**同一对**位置。

每一份 $K_t$ 保持两层各自的内部旋转、反射及层交换。分别反射一层会交换 $\alpha,\eta$，至多再一起换号。因而三项可各在以下空间内传播。
* $f,f$ 对应第一层零荷、第二层二荷，底能 $y$，底向量 $X_f$。
* $g,g$ 对应两层各自内部不变的外积，底能 $d$，底向量 $X_g$。
* $f,g$ 对应两层各荷一的外积，底能 $h+a$，底空间可能多维。

放入 $2n$ 份相同的镜像对称读数，每两份间和两端都留长径向间隔。将各项每个间隔按各自底能除去传播的标量。这保持 Gram 不等式，因 $2(h+a)=y+d$。各间隔依次趋于无穷，留下相应底投影。每次只需其两侧的固定端有径向二阶范数，已有有限带态可在端点用[真球代表 (2)](../oddgain/fixed.md#有限带在真球上的矩)。其余有限次重叠窗有各固定矩，亦可先把点端放在一段固定正传播以后。这样不用把无缓冲的点插入当作有界算子。

记镜像对称读数在三份底投影上的矩阵分别为 $m_f(t),m_g(t),M_B(t)$，前两者为标量。它们自伴，零点均为恒等。因此
$$
        |\langle B,M_B(t)^{2n}B\rangle|^2
                    \le C\,m_f(t)^{2n}m_g(t)^{2n}.
$$
$C$ 仅来自两端固定投影。取 $2n$ 次根，按谱定理或 Jensen，有
$|\langle B,M_B(t)B\rangle|^2\le m_f(t)m_g(t)$ 于零的邻域。零点取等，比较有号的导数即得 (6) 的窗平均。镜像平均留下实部，这几份矩阵元本来就实，因为 $B$ 由实系数的复磁点词及实径向谱投影取得，所有此类磁矩均实。换去窗平均用分离核连续性。

### 一枚磁腿靠到原点

令 $v=e_1,\ x=r n$，$n$ 固定单位方向，$r\downarrow0$。用 $W_{UV}=\langle U;W;V\rangle$，$m=E W=1+O(r)$，(6) 写成
$$
     2\{W_{ZZ}W_{AA}-W_{ZA}W_{AZ}\}
       =m W_{YY}+m W_{\varepsilon\varepsilon}
                            -W_{\varepsilon\Omega}W_{\Omega\varepsilon}.
                                                                    \tag{7}
$$
以 $x$ 处磁腿和原点作径向展开。若原点是 $A$，中间荷为零或二，真空因 $A\perp Z$ 不出现。由[所有偶层](../operator/mirror.md#内部反号的全部偶层)，
$$
    W_{AA},W_{ZA}=O(r^{y-h-a}),\qquad
                           W_{ZZ},W_{AZ}=O(r^{-2h}).
$$
左侧至多 $O(r^{y-3h-a})=o(r^{-y})$。而在 $Y$ 端，反号腿先把二荷送到 $Z$，另一种取号到三荷，故
$$
                   W_{YY}=\tfrac12 |C_{ZZ\bar Y}|^2 r^{-y}
                                                  +o(r^{-y}).
$$
最后两项相减时首个单腿恰好消去。若 $c=C_{Z\bar Z\varepsilon}$，则
$$
   W_{\varepsilon\varepsilon}
      =c^2 r^{-d}+O(r^{-d+a-h}),\quad
   W_{\varepsilon\Omega}=c+O(r),\quad
   W_{\Omega\varepsilon}=c\, r^{-d}(1+O(r)).
$$
首式的余项因为净荷 $\pm1$ 只有磁底态在 $a$ 以下。后二式是标量三点，也可在相同的径向展开中取真空端。由 $a-h<1$，相减后得 $O(r^{-d+a-h})$。假定的等号给 $-d+a-h=y-3h-a$，仍是 $o(r^{-y})$。上述展开的余项只用固定正隙上的磁腿和有限带态，按[有限能端的分离配对](../stress/radial.md)在任一固定中间球面截能即可。乘 (7) 以 $r^y$ 后两端极限矛盾，得 (5)。

## 两槽取相反剂量

实际上有无附加条件的严格界
$$
        \boxed{\qquad
                  2(h+M_1)>y+d .
              \qquad}                                               \tag{8}
$$
以下只借用 (5) 在 $d=y$ 时的结论。假定取等。仍有上述 $X_f,X_g,B$ 三份方向。此时 $a$ 允许等于 $h+1$，$A$ 也可含一级后裔。下文不再用 $A$ 的标量性。

在 $B(f,g)$ 的第一槽 $f(\alpha)$ 仍乘 $1+t g_0(\alpha)$，第二槽 $g(\eta)$ 改乘 $1-t g_0(\eta)$。两个自配对仍各自使用相同号，因而上节给它们选取的两个传播空间不变。跨项用
$$
              K^\times_t=(1+t g_0(\alpha))(1-t g_0(\eta)).
$$
它不再保持各层分别反射，但仍保持**两层各自的荷**，因为 $g_0$ 用的是中性偶极。它也保持交换两层，因为这只将 $\eta$ 换成 $-\eta$。故跨项仍在两层各荷一的外积内传播。可如前取镜像对称平均，在每一处都把三项按同一份两项概率表平均，这仍是 Gram 表的非负组合。

记 $S=\Im(Z^+(x)Z^-(v))$。导数在三个槽中依次为 $2W\otimes W,\ -2W\otimes W,\ -2S\otimes S$ 的同步积分。最后一项由 $\cos(2p\alpha)-\cos(2p\eta)=-2\sin(p\theta)\sin(p\theta')$。仍在每个间隔取底投影，再对偶数份同一插入作谱比较。零点取等，故有
$$
    -2\langle B;S\otimes S;B\rangle
         =m W_{YY}-m W_{\varepsilon\varepsilon}
                          +W_{\varepsilon\Omega}W_{\Omega\varepsilon}.
                                                                    \tag{9}
$$
如 (6)，可在最后取点，镜像平均不改这些实矩阵元。

### 三次项的二次球谐

取 $x=e_1+\rho n,\ v=e_1-\rho n$，$|n|=1$。在 (9) 中乘 $(2\rho)^{4h}$，即将每份 $S,W$ 都乘 $(2\rho)^{2h}$。从短偶极的径向展开取关于 $n$ 的二次球谐。

* $S$ 在换两点时变号。归一后的展开始于能量至少二，因为非零自旋初级能量至少二，标量的奇后裔除零向量外由[偶部下界 (2)](../operator/mirror.md#内部反号的全部偶层)在 $1+y>2$ 以上。故左侧整体 $O(\rho^4)$，包括可能有一级后裔的 $B$。
* $m$ 的归一值恰为一。$W_{\varepsilon\Omega}$ 及 $W_{\Omega\varepsilon}$ 的归一化展开均始于 $\rho^d$ 的标量项，对称两腿下方向依赖至早在 $\rho^{d+2}$。可直接用标量三点。故末项的二次谐波为 $O(\rho^{2d+2})=o(\rho^3)$。
* 归一 $W$ 在三次及以下的二次球谐只有维三的应力。标量二级后裔由 $1<y\le d$ 已超过三。自旋一经一级后裔虽可到三，守恒自旋一与这份对称单态双腿的配对为零，见[两个守恒通量的低层](../oddgain/conserved.md)。自旋二达到三即守恒，此处仅一份真应力。采用[逐不动场的真应力及正定标 (1)](../oddgain/fixed.md#真应力)，磁偶极的应力系数非零。按[伸缩通量](../stress/diagonal.md#非零性与-ward)，在单位标量初级 $U$ 的两个端点之间，$T_{ij}(e_1)$ 的期望是同一非零常数乘 $D_U(e_{1i} e_{1j}-\delta_{ij}/3)$。确实旋转和无迹只留这个张量，球面法向缩放积分给能量 $D_U$。这对 $Y$ 与 $\varepsilon$ 取同一单位。

这些展开只用固定正缓冲的球上外向量；按[有限带的真球代表](../oddgain/fixed.md#有限带在真球上的矩)和径向谱截断，投影的余项也可按方向积分。因此 (9) 的三次二次球谐强迫 $y=d$。原等号遂给 $a=y-h$，严格小于 $2y-3h$，违反 (5)。得证 (8)。
