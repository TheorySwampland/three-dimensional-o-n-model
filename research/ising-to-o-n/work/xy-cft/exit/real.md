# 首出变分的实频率分类

**条件定理，待复核。** 在[单个齐次变分](frequency.md)中取非高斯共形基场 $P$ 及[有限径向谱带](response.md)的前提。以 $P$ 的磁二点系数为一，选 $p$ 使第一分量的方差为一。$1/2<\Delta<1$。额外需要两条输入。

* [相对误差 (2)](tangent.md)的有限检测表 $B_\alpha$ 只用[互离磁词](response.md) $\mathcal P$。一个单项式内各窗的支撑两两互离，不同单项式间任意。
* 在 $\mathcal P_*$ 上，每份实际的归一化割线极限 $w$ 有局部响应表示。具体地，给定任一有限批 $F\in\mathcal P_*$，有 $\epsilon\downarrow0$ 及一列共同的单位球内中心化、不变读数 $H^\epsilon$，使
$$
          w(F)=\lim_{\epsilon\to0}
                \epsilon^{-3}\int
                    \langle H^\epsilon_{\epsilon,x} F\rangle_P dx,
          \qquad
          \epsilon^\eta\|H^\epsilon\|_p\longrightarrow0 .            \tag{1}
$$
  $p,\eta$ 取[局部响应 (2)](response.md)的常数，$\mathcal P_*$ 只要求磁腿次数加权的期望 $N(F)$ 及所有 $0<d\le3/2$ 不变径向分量为零。此项可以只要求下述局部响应所张成的有限维线性约束，不需要一份确定尺度步的 Banach 递推。

这两条输入尚未在格点 XY 建立。以下结论直接处理不收敛所迫出的非零变分，不需先排除后向轨道。

## 分类

若全格距不收敛至 $P$，则[频率提取](frequency.md)中出现的 $z$ **一定为实数**。在互离磁词上有以下穷尽情形。

* $z=0$。$v$ 是某个维数三不变初级态的[参照二点扣除响应](../isolation/insertion.md)，按 $p$ 方差修正单位。
* $z>0$。从 $v$ 去掉单位项后记作 $V$，即[该文 (4)](frequency.md)的齐次变分。它必有
$$
           \boxed{\qquad
                  V=I_A+J_C,\quad A\in E_{3-z},\quad C\in E_z.
                   \qquad}                                         \tag{2}
$$
  约定 $A$ 只可在 $1<3-z<3$ 且 $3-z\ne3/2$ 时非零，$C$ 只可在 $0<z\le3/2$ 时非零。$E_d$ 只取基场不变径向态。$J_C$ 是置于无穷远的单次插入，$I_A$ 是全空间一次积分，远端若不收敛取下面规定的有限部分。特别地 $0<z\le\max(3-2\Delta,3/2)$。在 $z=3/2$ 只允许 $J_C$，积分项不能留下。

结论只用互离磁词。即使提取的变分还可能在高阶碰撞处有额外分布，有限检测表也保证以上分类中的变分在所述词上非零。

## 把积分延拓到所有互离词

对 $A\in E_d$，$1<d<3$，近一条磁腿的积分直接收敛，由[局部响应 (5)](response.md)。令 $F\in\mathcal P$，定义
$$
  I_A(F)=\lim_{L\to\infty}\left\{
       \int_{|x|<L}\langle A(x)F\rangle\,dx
                      -4\pi\,c_d(L)J_A(F)\right\},
$$
其中
$$
     c_d(L)=
       \begin{cases}
             L^{3-2d}/(3-2d),&d<3/2,\\
             \log L,&d=3/2,\\
             0,&d>3/2 .
       \end{cases}
$$
[远区的一阶余项 (3)](response.md)因 $d>1$ 绝对可积，因此定义与截断球心无关。缩放给
$$
  I_A(D_t F)= e^{(3-d)t}
         \left(I_A(F)-\mathbf1_{\{d=3/2\}}4\pi t\, J_A(F)\right).    \tag{3}
$$
$d=3$ 时约定 $I_A$ 为[维数三的参照扣除 (1)](../isolation/insertion.md)，与本文的 $I_A$ 在 $\mathcal P_*$ 上相同，且
$$
        I_A(D_t F)= I_A(F)+4\pi\lambda_A t\,N(F),
$$
$\lambda_A$ 为标量与两磁腿的三点数。这里 $D_t$ 使长度乘 $e^t$，孔径变为原来的 $e^{-t}$ 倍。若固定方差须再减去 $\frac12 I_A(\Phi^1(p)^2)N$，其中对二点的参照公式直接按对数核积分。对 $z\ne0$ 的齐次变分 $V$，还原 $v$ 也用同一扣除。

## 有限维限制逐项传递

由 (1) 和[局部响应展开 (2)](response.md)，每个 $w|_{\mathcal P_*}$ 都属于 $\{I_A:A\in\bigoplus_{0<d\le3}E_d\}$ 的线性像。理由是这个像有限维，故在逐测试收敛下闭，而且满足其全部有限线性关系就已在像内。不必让 $H^\epsilon$ 对不同的有限批选取相同。由[频率提取的零读数性质](frequency.md)，相同的线性限制同时传给 $v$。从 $v$ 换为 $V$ 时只多 $N$ 项，故也如此。

设 $z\ne0$。若 $V$ 在 $\mathcal P_*$ 上非零，由 (3) 及 $d=3$ 的式子，限制到该子空间的各 $I_A$ 是实伸缩权 $3-d$ 的特征泛函。比较关于 $t$ 的有限个不同指数知 $z=3-d$ 为实数，并可只留同一能量 $d$ 上的一枚 $A$。若限制为零，就令 $A=0$。两种情形中都可在全部 $\mathcal P$ 上写成
$$
                 V=I_A+\sum_{0<e\le3/2}J_{C_e}+\gamma N .
$$
因为 $\mathcal P_*$ 正是后面这些有限线性读数的共同核。$J_{C_e}$ 的伸缩权为 $e$，$N$ 的伸缩权为零。当 $d=3/2$ 时，由 (3) 有 $t e^{3t/2}$ 项，其它项都是普通指数，故必须有 $J_A=0$。互离词的稠密性给 $A=0$。比较全部指数后得 (2)。

$V$ 在 $\mathcal P$ 上不会为零。否则[二点的局部可积性 (6)](frequency.md)排除二点接触，故 $V_2=0$ 在所有窗上成立。由 $v_2(p,p)=0$，单位修正也为零。于是全体 $B_\alpha v=0$，与频率提取矛盾。特别是前一段即使 $A=0$，也必须有某个 $e=z$、$C_e\ne0$。

若 $z=0$，则在 $\mathcal P_*$ 上 $v$ 本身齐次不变，[一次对数项 (5)](frequency.md)已经被 $N(F)=0$ 消去。因此只留 $d=3$ 的积分项。延拓时正能量的 $J_{C_e}$ 仍被排除，$\gamma N$ 按二点单位决定，由此得第一种情形。

## 正频率的两磁腿检验

对 $d\ne3/2$ 且 $1<d<3$，设三点数 $\lambda_A$ 取
$$
     \langle A(y)\phi^i(x)\phi^j(x')\rangle
         =\lambda_A\delta_{ij}
               \frac{|x-x'|^{d-2\Delta}}{|y-x|^d |y-x'|^d}.
$$
则 (2) 在二点上给出
$$
 \begin{aligned}
       V^{ij}_2(x,x')&=\delta_{ij}|x-x'|^{z-2\Delta}
                         \big(\mathcal S(3-z)\lambda_A+\lambda_C\big),\\
       \mathcal S(d)&=\pi^{3/2}
          \frac{\Gamma((3-d)/2)^2\Gamma(d-3/2)}
                       {\Gamma(d/2)^2\Gamma(3-d)} .                 \tag{4}
 \end{aligned}
$$
不存在的项略去，特别 $z=3/2$ 时只留 $\lambda_C$。为核对常数，先取 $3/2<d<3$，令 $|x-x'|=1$，对每个幂核用
$$
         |y|^{-d}=\Gamma(d/2)^{-1}
                     \int_0^\infty u^{d/2-1}e^{-u|y|^2}\,du .
$$
先积 $y$，再将两参数写为 $s t,s(1-t)$，得 $\pi^{3/2}/\Gamma(d/2)^2$ 乘 $\Gamma(d-3/2)$ 和 $\mathrm B((3-d)/2,(3-d)/2)$。把远区减去 $|y|^{-2d}\mathbf1_{\{|y|>1\}}$，剩余积分在 $1<\Re d<3$ 全纯，减项的延拓是 $4\pi/(2d-3)$。这恰是 (3) 前的有限部分，故 (4) 也在 $1<d<3/2$ 成立。$\mathcal S(d)$ 在上述实区间中均不为零。

特别地，若[全列二点正规变化](../axis/prediction.md)成立，则 $v_2=0$，因此 $\mathcal S(3-z)\lambda_A+\lambda_C=0$。这里在方差归一时先由 (1) 的群律，即[齐次变分 (1)](frequency.md)，得 $b(t)=0$，故 $V_2=0$。若在 $0<d<3$ 的每个非空 $E_d$ 上 $\lambda$ 单射，且不存在两个不同的非空能级和为三，就排除了全部 $z>0$。一个更强而简明的充分条件是 $0<d<3$ 只有一枚这样的实态且它能与两磁腿耦合。这些谱条件均未从 XY 证明。若有两个互补能级，单用二点不能在 (4) 的一阶响应中把它们分开。
