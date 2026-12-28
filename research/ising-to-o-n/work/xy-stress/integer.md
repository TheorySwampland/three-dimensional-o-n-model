# 两种一圈系数的接缝整数荷公式

**研究推导，待复核。** 有限图恒等式取任意 $\beta>0$。极限式取三维最近邻零场 XY 在 $\beta_\chi$ 的全格自由态及[常数定标](unit.md)所用的 W。把[整面公式](plane.md)的远端改成与接缝两侧等距，两边使用**同一份**半图的角 Fourier 系数。$D$ 只须每横行多求和一个整数，$F$ 是单个整数荷表的一格移动。

## 接缝和两个标量

沿用法向 $\nu$、切向 $w$、接缝起点 $x$ 和过面读数 $C_x$。下面 $\Lambda=(\mathbb Z/L\mathbb Z)^2$，横点 $(i,j)$ 代表 $i w+j e_3$，加 $w$ 即 $i$ 加一。以 $\nu\cdot x$ 为层号，取 $-T,\ldots,T+1$ 层，端层自由，横向周期，所有格边照常。$\nu$ 过零的垂直平分镜记作 $\theta$。从下半图到上半图的同构是 $x\mapsto b+\theta x$，上侧接缝点按此同构编号。

| 型 | $\nu$ | $w$ | $b$ | $C_x$ |
| --- | --- | --- | --- | --- |
| $F$ | $e_2$ | $e_1$ | $e_2$ | $s^-_x\cdot s^+_{x+w}-s^-_{x+w}\cdot s^+_x$ |
| $D$ | $e_1+e_2$ | $e_1-e_2$ | $e_1$ | $s^-_x\cdot(s^+_x-s^+_{x-w})$ |

这里 $s^-_x=s_x$，$s^+_x=s_{b+x}$。令 $u_i=-R\nu+i,\ v_i=R\nu+b+i$，其中 $i$ 在下式用作横点。$R$ 为正整数，$T\ge R|\nu|^2$。取
$$
 (d,d_0,d_1)=
 \begin{cases}
   (w,0,2w),& F,\\
   (0,0,w),& D .
 \end{cases}
$$
记全图按乘积 Haar 概率的配分为 $Z$。定义
$$
 \begin{aligned}
  N&=Z\sum_{x,i\in\Lambda} E[C_x\,s_{u_i}\cdot s_{v_{i+d}}],\\
  H&=Z\sum_{i\in\Lambda} E[s_{u_i}\cdot(s_{v_{i+d_0}}-s_{v_{i+d_1}})] .
 \end{aligned}
$$
则 $X=F_{12}$ 或 $J$ 对应有
$$
    \boxed{\qquad
            \lim_{R\to\infty}\lim_{\substack{L\to\infty\\T\ge L+2R}}
                    N/H=L_X/2 .
          \qquad}                                                    \tag{1}
$$
若 $L_X=0$，内极限为 $O(R^{-\eta})$，某个 $\eta>0$。

先固定 $R$，以 $Z|\Lambda|$ 除两式。内极限可取全格整面和及二点差。确实由[零场续接](../xy-cft/screen/period.md)和[固定单态预测](../xy-cft/temperature/template.md#结论)，每个固定内部单态词扣掉全格均值后，在围住它的嵌入盒不断扩大时对这些续接的均值趋零。对 $C_x$ 有[固定模板一阶差分给出的预测界](plane.md#先居中再求和) $m_r(C_x)\le C r^{-2-\epsilon}$。故在 $|x|\gg R$，同一续接界给出可和上盖 $C(1+|x|)^{-2-\epsilon}$，取横点的最短代表及半径 $c|x|$ 的盒。斜切面也有这些局部嵌入盒。

下文把两式再同除 $G(-R\nu,R\nu+w)$。$F$ 型的分子与[原整面公式 (1)](plane.md)只差远端多走 $\nu$ 的效应。整面反射使切向错位为零时两份分子各自为零，故差可在上端同时取 $\nu,w$ 两次差分。用[逐腿差分 (4)](../xy-cft/stress/shortleg.md#先对每腿作差分)，同原整面公式 (3) 的三盒分离，误差至多
$$
       C R^{-2}\sum_{x\in\Pi}(R+|x|)^{-2-\epsilon}
                \le C' R^{-2-\epsilon}.
$$
$D$ 型中 $e_1=(\nu+w)/2$。记原始远端 $R\nu$ 处整面相关作为上点的函数为 $K(0)$，上端平移 $z$ 后记作 $K(z)$。反射给 $K(e_1)=-K(e_2)$，$K(0)=0$。所以
$$
       2K(e_1)-K(w)=(K(e_1)-K(e_2))-(K(w)-K(0))
$$
同样是 $e_2,w$ 的二阶差分，有刚才的误差界。于是乘 $R^2$ 后两型分子分别趋于 $\Delta L_{F_{12}}/2,\Delta L_J/4$。若系数为零则有余幂。[二点差商](../ward/flux/chart.md)及切向反射给乘 $R^2$ 的分母分别趋于 $\Delta,\Delta/2$，因为两型切向距离平方差按 $|w|^2$ 作单位分别为 $4,2$，且 $|\nu|=|w|$。这就得到 (1)。

## 公共半图

以 $\alpha_x$ 记下接缝的格点角，$\theta_{u_i}$ 记远端角。在下半图内边取未归一 Gibbs 权 $d\mu_-$，令
$$
      A_q(i)=\int \exp\!\left(i_{\rm c}\sum_x q_x\alpha_x
                                 -i_{\rm c}\theta_{u_i}\right)d\mu_- ,
     \qquad q\in\mathbb Z^\Lambda,\qquad i_{\rm c}=\sqrt{-1}.
$$
只有总荷 $\sum_xq_x=1$ 可能非零，且 $A_q(i)$ 为实数非负。后者由每一条内边的正 Fourier 展开即得。取 $U a(i)=a(i+w)$，实内积用横点求和，令
$$
              B(a,b)=\langle a,(U-U^{-1})b\rangle .
$$
用 $I_n=I_n(\beta)$ 表示 $e^{\beta\cos t}$ 在 $e^{i_{\rm c}nt}$ 上的 Fourier 系数，$D_q=\prod_x I_{q_x}$。记 $\delta_x$ 为单点整数荷。以下所有级数在固定图上绝对收敛，因为每个 $A_q(i)$ 至多为下半图配分，$\sum I_n=e^\beta$，对固定实 $\beta$ 一次微分也绝对可和。

## 轴向接缝

$F$ 型有
$$
 \boxed{\begin{aligned}
 H&=\tfrac12\sum_q D_q\|(U-U^{-1})A_q\|^2,\\
 N&=\sum_q N_q,\qquad
 N_q=\tfrac14\sum_{x,\sigma=\pm1}
      (D_{q-\sigma\delta_x}-D_{q+\sigma\delta_y})
           B(A_q,A_{q-\sigma\delta_x+\sigma\delta_y}),
                  \qquad y=x+w .
 \end{aligned}}                                                       \tag{2}
$$
对 $q$ 的和一律限总荷一。为证此式，在下端带角 $-\theta_{u_i}$，上端带 $+\theta_{v_{i+d}}$，取实部。过面原键各取整数 $m_x$，下侧为正，上侧为负。未插入时相对横移 $d$ 的读数为 $\sum_q D_q\langle A_q,U^{d_1'} A_q\rangle$，$d=d_1'w$，即得第一行。插入 $C_x$ 时两条斜边的余弦分别加上各自的两个定向 $\sigma$。合并两条斜边并对 $i$ 求和后得
$$
       \tfrac12\sum_{x,\sigma,m} D_m
                     B(A_{m+\sigma\delta_x},A_{m+\sigma\delta_y}).
$$
令 $q=m+\sigma\delta_x$，再与代换 $(q,\sigma)\mapsto(q-\sigma\delta_x+\sigma\delta_y,-\sigma)$ 的结果平均，得 (2)。[等耦合负项](orientation.md)说明即使已在 $x$ 和两个定向上求和，$N_q$ 仍能为负。

## 斜向接缝

$D$ 型从 $x$ 到 $x,x-w$ 的两条过面键，分别记净荷 $m_x,k_x$。给定上下两表 $q,r$ 后，所有可能正好满足
$$
   m_x=q_x-k_x,\qquad k_{x+w}-k_x=r_x-q_x .
$$
故每行必须有相同的两侧行和，给定行首的一个整数后整行确定。令
$$
  V_{qr}(\lambda)=
     \sum_{\{k:\,k_{x+w}-k_x=r_x-q_x\}}
       \prod_x I_{q_x-k_x}(\beta+\lambda)\, I_{k_x}(\beta-\lambda).
$$
在两表总荷均为一时取和，有
$$
  \boxed{\begin{aligned}
      H&=\sum_{q,r} V_{qr}(0)
                \langle A_q,(1-U) A_r\rangle ,\\
      N&=\sum_{q,r} V'_{qr}(0)\langle A_q,A_r\rangle .
  \end{aligned}}                                                     \tag{3}
$$
确实这里两组过面键的耦合分别加减 $\lambda$，未归一权的导数直接插入 $\sum_x C_x$。两远端的相对切向位置已由上层编号包含半格，故 $N$ 不再作用横移。每个乘积的对数导数只需逐点相加 $I'_{m_x}/I_{m_x}-I'_{k_x}/I_{k_x}$。两式只使用普通有限图实非负系数和其一阶导数。单个乘积的导数与所需的全和正号之间仍有缺口。
