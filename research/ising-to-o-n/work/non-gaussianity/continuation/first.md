# 真首达点前方的近场上界与 Yukawa 谱总质量

**研究推导，待复核。** 使用[原近场问题](../replica/earlyrow.md#结论)的三维最近邻、零场、固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的选态，先热力学后格距。假定 W，沿[宽二荷纪录](../tensor/apply.md#结论)的共同子列。这里去掉原上界中的 $r^{-\epsilon}$。特别是即使短距的增长只比牛顿核快任意慢的因子，首达以后在前方的局部时间占比仍须消失。本文没有证明相反方向的下界。

## 结论

令 $z=s^1+\mathrm i s^2$，$g_R=\langle z_0\bar z_{Re_1}\rangle$，
$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$，空间、实际时间分别除以 $R,m_R=R^3b_R$，光滑磁窗的格点系数为 $f(i/R)/(R^3\sqrt{g_R})$。
设 $G$ 是普通二点除以 $g_R$ 的极限核，$\alpha>0$ 为磁链系数。用[参考过程](../replica/hazardwall.md#结论)的记号
$$
   \alpha\widehat G(\xi)=1/\psi(|\xi|^2),\qquad
   \Phi(a)=1/\psi(a^{-2}),\qquad q_0(a)=a/\sqrt{\Phi(a)} .
$$
从开负半空间内的非负非零光滑紧支磁窗 $w$ 发出普通桥，首次到达格面 $x_1=0$ 时停在入步，尚未扣该次停留。$y$ 是定标后的到达点，$K$ 为该面上的固定紧集，$d\nu$ 为仅保留到达且 $y\in K$ 的[裸前缀测度](../replica/faceprobe.md#两个窗之间的比较)。$q$ 为已用时间从单位平方半径扣去后的余表。记
$$
   M(k)=\int V_q(Ry,k_y)\,d\nu,\qquad
   f_{r,y}(x)=\mathbf1_{x_1>0}\eta((x-y)/r),\qquad
   A(r)=\limsup_R M(f_r)/\Phi(r).
$$
这里 $V_q$ 是余图的普通磁响应，$0\le\eta\le1$ 光滑，在单位球为一，支在两倍球内。上极限含同一热力学次序。则
$$
   \boxed{\quad A(r)\le C q_0(r)\qquad (0<r\le1).\quad}              \tag{1}
$$
固定非负非零光滑紧支的开正侧磁窗 $g$，按 $w\to g$ 普通桥归一到概率。$L$ 表定标时间测度，$\pi_{r,y}$ 为支在 $B_r(y)\cap\{x_1>0\}$、密度至多 $C/r^3$ 的概率窗，则
$$
 \limsup_R\mathbb E_{w,g}
 \left[\mathbf1_{\{y\in K\}}
   \left(\frac{L(f_{r,y})}{\Phi(r)}
        +\frac{V_q(Ry,\pi_{r,y})}{V_q(Ry,g)}\frac{r^3}{\Phi(r)}\right)
 \right]\le C' q_0(r).                                               \tag{2}
$$
后一个比值直接用裸前缀及逐点支配。时间项用[首达筛选后的一访换窗](../replica/witness.md#设置和结论)，在紧区以常数上控 $p_g=G*g$。若用 Stieltjes 谱
$$
   \alpha\widehat G(\xi)=\int_{[0,\infty)}
                 \frac{\sigma(du)}{|\xi|^2+u},
   \qquad q_0(r)^{-2}=\int_{[0,\infty)}
                 \frac{\sigma(du)}{1+r^2 u},
$$
则由单调收敛，$\sigma([0,\infty))=\infty$ 时 (2) 右端趋零。反之，(2) 左端若在某列 $r\downarrow0$ 有正下限，谱总质量必有限，且 $\Phi(r)\sim r^2\sigma([0,\infty))$。这里没有把谱总质量有限加强为谱只含一枚原子。

## 依赖距离的单侧杀死率

以下只用换时布朗运动。约定 $\Phi(0)=0$，由 $\psi(\infty)=\infty$ 保证。记去除常数死亡率 $\kappa=\psi(0+)$ 的过程为 $Z_s$，从零出发。选固定 $b_0>0$ 使 $T_0=\Phi(b_0)$ 满足 $\kappa T_0\le1/4$。取 $0<d<b_0/8$，令 $a=\Phi(d)$。在镜面上给定中心 $c$。假定非负势 $v_c$ 在下列区域满足
$$
     v_c(x)\ \ge\
       \frac{c_*}{a^{1/4}\Phi(|x-c|)^{3/4}}
       \qquad(x_1\ge d,\ |x-c|\le 2b_0),                           \tag{3}
$$
$c_*>0$ 固定。则对任意非负光滑紧支 $w$ 有
$$
    \boxed{\quad (G_{v_c}w)(x)\le C_w\sqrt a
                              \qquad(|x-c|\le d/2).\quad}            \tag{4}
$$
常数允许依赖 $c_*,b_0,\psi,\alpha$。在这个断言中 $c$ 可以平移，(3) 以外不需要杀死。这里 $\alpha G_{v_c}$ 是含原死亡率及附加势的参考过程势核。

### 固定速率与硬墙

用 $X_s=x+Z_s$。下列三项估计所需的事实与[原单段估计](../replica/hazardwall.md#位移和单段生存)相同。首先
$$
 \Pr\{\sup_{u\le s}|Z_u|\ge b\}\le C s/\Phi(b)
                                                    \quad (b>0).     \tag{5}
$$
这是条件于布朗时钟 $S_s$ 后用最大不等式，再用 $1-e^{-S_s/b^2}$ 得到。其次，从 $x_1\ge d$ 出发，$\lambda>0$ 时
$$
     \mathbb E_x\exp\left[-\lambda\int_0^s
                    \mathbf1_{X_u^1\ge d}\,du\right]
                       \le C\min(1,(\lambda s)^{-1/2}).              \tag{6}
$$
确实取独立速率 $\lambda$ 的泊松钟。除指数小的概率外已有 $\lfloor\lambda s/2\rfloor$ 枚观测。只要求头这么多枚的第一坐标都低于 $d$，放开钟数限制；各步第一坐标的增量独立同分布、对称、无原子，故由[最大位置分解](../replica/floor.md#参考过程确有这个增量)得到 (6)。

最后，从任意 $x$ 出发，$0<s\le T_0$ 时
$$
    \Pr_x\{ X_u^1\le d\ (0\le u\le s)\}
        \le C\min\left(1,\sqrt{\Phi(d+|x-c|)/s}\right).             \tag{7}
$$
只需 $b=d+|x-c|<b_0$。用均值 $\Phi(b)$ 的独立指数间隔观测，在这串增量前另放同律一步。该步第一坐标低于 $-b$ 有一致正概率，因为指数间隔 $E$ 给
$\mathbb E e^{-S_E/b^2}=1/(2-\kappa\Phi(b))\le4/7$。加上这一步后仍用最大位置分解。右连续性使硬墙条件也可按开侧 $X_u^1>d$ 的占用为零理解，末时刻的差别为零概率。

### 先保留硬墙，再从早到晚逐段放松

置 $U_s=\int_0^s v_c(X_u)\,du$，$P(s)=\mathbb E_x e^{-U_s}$，初值满足 $|x-c|\le d/2$。写
$$
    s_j=2^j a,\qquad H_j=\max_{0\le i\le j}\sqrt{s_i/a}\,P(s_i)
           \ \vee\ 1.
$$
只用 $s_j\le T_0$ 的指标。先证带前段权的远行界，对 $s=s_j$ 有
$$
   \mathbb E_x[e^{-U_s};\sup_{u\le 2s}|Z_u|\ge b]
       \le C H_j\sqrt{as}/\Phi(b).                                 \tag{8}
$$
把 $(0,2s]$ 拆成 $(2^{-k}s,2^{1-k}s]$，$k\ge0$。若有上述远行，某一段中相对该段起点的最大位移至少为 $c'2^{-k/8} b$，取 $c'>0$ 使这些门槛之和小于 $b$。将权只留至该段开始，用独立增量、(5) 及 $\Phi(l)/\Phi(b)\ge(l/b)^2$（$l\le b$），第 $k$ 段至多付
$$
    C H_j\sqrt{a/(2^{-k}s)}\,2^{-k}s\,2^{k/4}/\Phi(b).
$$
起时小于 $a$ 时仍可这样估计。求和即得 (8)。

取 $n\ge1$ 且 $s_n\le T_0$。对 $t\in[s_n/2,s_n]$，先在 $[0,a]$ 不加势，$[a,t]$ 用硬墙。该质量由在 $a$ 处用 (7) 得到，至多 $C\sqrt{a/s_n}$。这里 $n=1$ 用常数即可，$n\ge2$ 用 (5) 的尾积分给 $\mathbb E\sqrt{\Phi(|Z_a|)\wedge T_0}\lesssim\sqrt a$，以及 $\Phi(2b)\le4\Phi(b)$。把 $[0,a]$ 改为真实势只使该量减少。

依次把每段 $[s,2s]\cap[a,t]$，$s=s_j$，$j=0,\ldots,n-1$，从硬墙改成真实势。在更晚各段仍用硬墙。增加量只须计本段有过开侧位置的路径，带入段以前的权 $e^{-U_s}$。取 $\eta_0=1/6$，定义
$$
    B_j=\min(T_0,s 2^{j\eta_0}),\qquad \Phi(b_j)=B_j .
$$
在 $\sup_{u\le 2s}|Z_u|<b_j$ 上，本段的开侧杀死率至少为
$\lambda_j=c''a^{-1/4}B_j^{-3/4}$，且 $\lambda_j s\gtrsim2^{j/8}$。从 $s$ 起的首次开侧到达时刻 $\tau$ 可以取开集进入时间，届时第一坐标至少为 $d$。从 $\tau$ 至 $t$，本段余下部分有该杀死率，更晚部分保留硬墙。因此去掉位移限制后可由 (6) 和强 Markov 性上控，增加量至多为
$$
   C\mathbb E_x\left[e^{-U_s}
         \frac{\mathbf1_{\{\tau<2s\wedge t\}}}{\sqrt{\lambda_j(t-\tau)}}\right],
$$
其中指示为零时整个分式定义为零。对 $t\in[s_n/2,s_n]$ 取均匀平均。对每个固定 $\tau$ 积分 $(t-\tau)^{-1/2}\mathbf1_{t>\tau}$，平均值至多 $C/\sqrt{s_n}$。所以这项至多
$$
     C P(s)(\lambda_j s_n)^{-1/2}
         \le C H_j\sqrt{a/s_n}\,2^{-j/16}.                          \tag{9}
$$
取终时平均使最后一段也有这一收益。

再看 $D_s=\sup_{u\le2s}|Z_u|\ge b_j$ 的部分。按 $\Phi(D_s)\wedge T_0$ 分档，阈值从 $B_j$ 起翻倍至 $T_0$，在 $T_0$ 另留一档。对下端 $B<T_0$ 的一档，$\Phi(D_s)\le 2B$，而 $\Phi(d+|X_{2s}-c|)\le C B$。若 $t\ge4s$，在 $2s$ 处用 (7)。若 $t<4s$，则 $s_n<8s\le 8B$，直接放开硬墙即可，在 $t<2s$ 时把过程续到 $2s$ 以判断这一档。在 $B=T_0$ 的一档始终放开硬墙。由 (8)，每档的上界为
$$
       C H_j\frac{\sqrt{as}}{B}
               \min\big(1,\sqrt{B/s_n}\big).
$$
各档总和至多
$$
   C H_j\sqrt{a/s_n}\sqrt{s/B_j}
     \le C H_j\sqrt{a/s_n}\big(2^{-j/12}+\sqrt{s/T_0}\big).         \tag{10}
$$

用 $P(s_n)$ 不超过时间平均，将各段相加得到
$$
 H_n\le C+C\sum_{j<n}(2^{-j/16}+\sqrt{s_j/T_0})H_j .
$$
括号在 $s_j\le T_0$ 的总和有一致界。对右侧从小到大迭代，所得乘积至多为相应系数和的指数，故 $H_n$ 有一致界。这就证明 $P(s)\lesssim\min(1,\sqrt{a/s})$ 于 $s\le T_0$。到 $T_0$ 以前对 $w$ 用上确界积分，此后余下的势至多为 $\alpha\|G*w\|_\infty$ 乘 $P(T_0)$，得到 (4)。

## 在真首达点处使用

令 $d=Br$，$B\ge32$ 为稍后固定的大二进数，先取 $d<b_0/8$。用边长 $r$ 的网格把 $K$ 分片，在每一片取其格胞中心 $c$，于是 $|y-c|\le r$；每个格胞只用一份势 $v_c$。用光滑截断使势满足 (3)，且
$$
   0\le v_c(x)\le
     \frac{C\mathbf1_{\{x_1>d/2,\ |x-c|<4b_0\}}}
          {\Phi(d)^{1/4}\Phi(|x-c|)^{3/4}} .                         \tag{11}
$$
常数与 $B,r,c$ 无关。以 $v$ 记这样按 $y$ 选取的势。和[一访之前的屏蔽](../replica/earlyrow.md#一访之前的屏蔽)一样，先按一访换窗把 $\alpha M(f_r)$ 写成 $w\to g$ 未归一桥在首达筛选下的 $f_{r,y}/p_g$ 时间积分，误差为 $o(1)$。在时间标记 $t$ 处分成
$$
     1\le e^{-U_t(v)}+U_t(v),\qquad
              U_t(v)=\int_0^t v(I_u)\,du ,
$$
其中 $I_u$ 为定标位置，积分用定标时间。所用两枚时间标记都在正侧。固定 $r,d$ 时，按格胞再细分使随 $y$ 变化的 $f_{r,y}$ 可固定为平移母窗；贴面截断和撤去截断仍用原文同节的普通端及时间矩界。误差在固定细分后先送格距，再细化。

* 指数项在每片上放开首达筛选，用支在 $B_{4r}(c)$ 的有界光滑大窗控制 $f_{r,y}/p_g$。由[无筛选的衰减时间切口](../saturation/zero.md#宽纪录)及 (4)，每片至多付 $C r^3\sqrt{\Phi(d)}$ 的上极限。因只有 $O_K(r^{-2})$ 片，总计至多 $C r\sqrt{\Phi(d)}$。这一项只在分片之后放开筛选。
* 线性项保留筛选，按[两次有序换窗](../replica/witness.md#设置和结论)得到
  $\alpha^2 M(v p_{f_r})+o(1)$，其中 $(v p_{f_r})_y(x)=v_c(x)(G*f_{r,y})(x)$。对 $D=d/2,d,2d,\ldots$ 至固定上界，按 $D\le|x-c|<2D$ 分环。由 $|x-y|\ge D-r$、$G(D)\lesssim\Phi(D)/D^3$ 及 (11)，环上有
  $$
       v_c(x)p_{f_{r,y}}(x)\le
           C\frac{r^3}{D^3}\left(\frac{\Phi(D)}{\Phi(d)}\right)^{1/4}
                    f_{4D,y}(x).
  $$
  这里所有格胞共用同一个 $M(f_{4D})$，不再乘格胞数。

于是
$$
 A(r)\le C\frac{r\sqrt{\Phi(d)}}{\Phi(r)}
          +C\sum_D \frac{r^3\Phi(D)}{D^3\Phi(r)}
                     \left(\frac{\Phi(D)}{\Phi(d)}\right)^{1/4} A(4D).
$$
令 $H(r)=A(r)/q_0(r)$。首项除以 $q_0(r)$ 至多为 $CB$。用 $q_0(4D)\le4q_0(D)$，以及 $\Phi(D)/\Phi(r)\le (D/r)^2$，得到
$$
      H(r)\le CB+
               C\sum_{D=d/2,d,2d,\ldots}^{D\le 8b_0}
                   \frac rD\left(\frac Dd\right)^{1/2} H(4D).
$$
和式系数之和至多 $C'/B$。选定 $B$ 使其小于 $1/2$；在余下半径 $b_0/(8B)\le r\le\max(1,32b_0)$，放开筛选并以固定大窗上控终端即可。由大向小递推证明 (1)。

## 尚需的输入

(2) 限制的是**真实**首达点邻近的时间和换端质量。若能在同一归一化下证明这两项之一有一致正下限，便可排除无限谱总质量这一支。现有[两个终窗的比较](../replica/faceprobe.md#两个窗之间的比较)只在未乘 $r^3/\Phi(r)$ 时给出正底。尚未排除真实步列首次触面以后在附近只花去可忽略的时间，随后在远处才有定标时间的可能性。有限谱总质量时，(1) 和 (2) 也无法单独排除 W。

## 连续对照保留换时以前的布朗曲线

下面构造一个连续对照，说明即使把未动侧的末标记换窗推广到**任意阶**，同时要求首达两侧的反射正性和连续实走曲线，仍推不出上述正下限。这里只检验这些性质。对照没有单位球面自旋或逐步扣去格点半径的余图。

令 $B_t$ 是生成元 $\Delta$ 的三维布朗运动，$S_u$ 是独立的、允许死亡的从属过程，Laplace 指数为上面的 $\psi$。死亡后置 $S_u=\infty$，相应的项均不计。定义
$$
    U(t)=\int e^{-\lambda t}\,\sigma(d\lambda)\qquad(t>0).
$$
由 Laplace 变换唯一性，$\int_0^\infty\Pr(S_u\in dt)\,du=U(t)\,dt$ 在有限时间轴成立。$U$ 递减，$0<U(t)\lesssim 1+1/t$，因为 $\int(1+\lambda)^{-1}\sigma(d\lambda)<\infty$。记 $p_t^{\rm heat}$ 为布朗热核，于是
$$
     \alpha G(z)=\int_0^\infty U(t)p_t^{\rm heat}(z)\,dt .
$$
对任意起终窗 $w,h$，桥的未归一积分为
$$
   \mathcal M_{w,h}(F)=
   \frac1\alpha\int w(x)\,dx\int_0^\infty
          \mathbb E_x\left[h(B_{S_u}) F\,;\ S_u<\infty\right]du .     \tag{12}
$$
保留 $[0,S_u]$ 上的**整条** $B$ 和物理时间轴上的测度
$\ell=\int_0^u\delta_{S_v}\,dv$。计时位置是 $B_{S_v}$，$L(k)=\int k(B_t)\,\ell(dt)$，故全部按钟读出的无筛选律就是原参考过程。$S$ 在死亡前几乎处处样本严格递增，因为任一固定正长度区间上零增量概率由 $\psi(\infty)=\infty$ 得零，再取有理端点。特别 $\ell$ 无原子。

### 首达与换端

在完整布朗曲线上从负侧取第一次到面的时刻 $\tau$ 及位置 $y=B_\tau$，前缀测试 $J$ 可读 $\tau$、到此为止的全部布朗曲线及 $\ell|_{[0,\tau]}$，没有到面时置零。对任意 $m\ge1$，用 $I_m$ 表 (12) 中带 $J$ 及有序时间标记 $0<v_1<\cdots<v_m<u$ 的积分，每枚给出 $\phi_i(B_{S_{v_i}})\,dv_i$。若 $\phi_m$ 支在开正侧，则
$$
    I_m(J;\phi_1,\ldots,\phi_m;h)
       =\alpha I_{m-1}(J;\phi_1,\ldots,\phi_{m-1};\phi_m p_h).    \tag{13}
$$
确实在末枚标记非零时已经到面，$J$ 完全由 $v_m$ 以前和当时的资料决定。独立增量使剩下的 $u-v_m$ 积分给 $\alpha p_h(B_{S_{v_m}})$。$v_m$ 现在作终时，得到 (13)。类似地，起终窗同在一侧时，整条布朗曲线触面的质量恰为 $G(w,\theta h)$，因为在固定物理时长用布朗反射原理，再以 $U(t)/\alpha$ 积分。这里 $\theta$ 是关于真面的镜像。

### 两侧都可保留首达资料

对负侧实起窗 $w_i$ 和各自有界实前缀测试 $J_i$，矩阵
$$
    \left(\mathcal M_{w_i,\theta w_j}
                        (J_i^{\rm left} J_j^{\rm right})\right)_{ij}
                   \succeq 0                                        \tag{14}
$$
成立。右端测试将路径倒读再镜射，时钟测度也按物理时间倒读。这是[两侧首达前缀拼接](../slow/march.md#前缀和内积)在此对照里的反射正性。

先取 $J_i$ 为只读布朗前缀的有界函数乘有限个前缀时钟积分 $\int a(t)\,\ell(dt)$，各 $a$ 有界，支在固定 $[0,T]$ 内，积分限于 $t\le\tau$。将每侧的这些标记分别排序。在 (12) 中对于合计 $k$ 枚物理时刻 $0<t_1<\cdots<t_k<t_{k+1}=t$，其测度连同终时 $dt$，在布朗路径以外给出
$$
          \prod_{l=1}^{k+1}U(t_l-t_{l-1})\,dt_l,\qquad t_0=0 .        \tag{15}
$$
这由对应 $k+1$ 段钟长逐段独立积分得到。特别是倒读时仍为同一测度。

将布朗桥按从两端首次到面分成两份首达前缀和中段。两份前缀各用普通布朗首达律，给定到达位置 $y,y'$ 及首达时长 $\tau,\tau'$ 后，中段时长 $b=t-\tau-\tau'$ 给
$p_b^{\rm heat}(y-y')\,db$。这是由左端强 Markov 性、剩余热核的时间反演和右端强 Markov 性依次得到，整条桥按热核质量计。中段时长严格正几乎处处，因为由面出发的布朗运动会立即再触面。若左侧最后一枚标记距首达还差 $a$，右侧倒读的最后一枚距首达还差 $a'$，则 (15) 仅有一个因子横跨中段。无标记的侧用其全部首达时长作为该差。横跨因子连同中段热核是
$$
   U(a+b+a')p_b^{\rm heat}(y-y')
     =\int e^{-\lambda b}\,\sigma(d\lambda)\int_{\mathbb R^3}
         e^{-\lambda a}p_{b/2}^{\rm heat}(y-z)
         e^{-\lambda a'}p_{b/2}^{\rm heat}(y'-z)\,dz .
$$
其余因子分别只用各侧资料。故各自排序求和后仍为 Gram 矩阵。

为放开测试，先用非负大窗盖住起终窗的模。两端的前缀时钟在任意 $[0,T]$ 上的质量各有全部指数矩。例如从左读第 $k$ 阶矩，放开到面限制，按 (15) 对最后一枚以后用 $\alpha\|G*|h|\|_\infty$，此前各段总物理时间至多 $T$。插入 $e^{\lambda T-\lambda t_k}$，即得至多
$C k!e^{\lambda T}\psi(\lambda)^{-k}$。任意选大的 $\lambda$ 即可。右侧同理。故在有限个时钟积分上，多项式在二阶范数稠密，可先逼近特征函数再用 Fourier 唯一性。乘上布朗前缀的有界测试并对可数生成的时间窗扩大，即在各自的前缀边缘测度下二阶逼近任意有界测试。取共同大窗后由 Cauchy 传递 (14)。

### 前方近场的精确量级

令 $M^{\rm cont}(f_r)$ 为 (12) 中的终窗改成 $f_{r,y}$、要求首达且 $y\in K$ 的质量。取 $K$ 有正面积。因为 $w$ 的支撑与面有正距，$\tau$ 在起窗混合下有有限的任意负矩。直接对终时用 $U(t)\,dt$，在 $\tau$ 处用布朗强 Markov 性，再作布朗缩放，得
$$
  \frac{M^{\rm cont}(f_r)}{r^2}
    =\frac1\alpha\int w(x)\,dx\;
        \mathbb E_x\left[\mathbf1_{\{y\in K\}}
          \int_0^\infty U(\tau+r^2 v)
              \int_{z_1>0}\eta(z)p_v^{\rm heat}(z)\,dz\,dv\right].
$$
当 $r\downarrow0$，极限为将 $U(\tau+r^2v)$ 换成 $U(\tau)$ 的严格正常数。事实上内层空间积分至多为 $C\min(1,v^{-3/2})$，且 $U(\tau)\lesssim 1+1/\tau$。所以
$$
       \frac{M^{\rm cont}(f_r)}{\Phi(r)}
            \asymp q_0(r)^2 .
$$
在正侧远窗 $g$ 的桥上，首达前方的期望时间除以 $\Phi(r)$ 也有同一量级，只须用 (13) 取一次标记，且 $p_g$ 在所需紧区有正的上下界。例如 $\psi(u)=c u^s$，$1/2<s<1$，该比值为 $r^{2-2s}$ 量级。可按 $G(e_1)=1$ 选常数。由此，(13)、(14) 及连续的空间连路能与近场消失同时成立。若要用近场下界排除 W，仍需加入能够约束真实步列和时钟关系的格点信息。
