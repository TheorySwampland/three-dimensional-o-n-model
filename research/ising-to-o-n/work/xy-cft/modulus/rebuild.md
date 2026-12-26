# 在参照质量上重建一次嵌入

**条件定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。沿用[磁高斯二次误差](perturbation.md)的
$$
        d=\Delta-1/2\in(0,1/4),\quad H=\mathsf M^2/4,\quad
        Q=R^2,\quad E=\operatorname{Dom}\sqrt H,\quad
        V=E\cap\operatorname{Dom}R .
$$
$\gamma\in E^*$ 为[一次质量的磁点标签](../copy/oscillator.md)，$S_t$ 为物理伸缩。以下去掉[短时刻检验](perturbation.md#一个短时刻)的短时限制。关键是给参照能量重建其自身的一次空间和半径谱序。只在质量重数空间工作，不更换实际磁网。

## 参照能量判据

设 $A$ 为与 $H$ 一致可比的非负闭形式，亦记其算子为 $A$。要求
$$
 \begin{gathered}
       \operatorname{Dom}\sqrt A=E,\qquad cH\le A\le CH
                                        \quad(0<c\le C<\infty),\\
       A[S_t v]=e^{-2t}A[v]\qquad(t\in\mathbb R),\\
       D(e^{-isQ}v,e^{-isQ}w)=D(v,w),\qquad D=A-H,                  \tag{1}
 \end{gathered}
$$
末式对任意实 $s$ 及有界半径支撑的 $E$ 向量要求。并不假设两份质量算子交换，也不假设 $A$ 是实际的光向平移。

令 $K_A=A+Q$ 为形式和。只要
$$
               \boxed{\quad \mathbf1_{[0,d)}(K_A)\gamma=0,\quad}     \tag{2}
$$
即有全阶磁共形。更具体地，(2) 迫使
$$
       e^{-tA}\gamma=e^{-tH}\gamma,\qquad
              D(v,e^{-tH}\gamma)=0\qquad(t>0,\ v\in E),
$$
且外楔交半径在实际一次空间取满一次半径。

以下两个条件分别足以给 (2)。

* [反向曲率](../copy/harmonic.md#结论) $\Im L(Av,v)\ge d A[v]$ 在有界半径支撑的 $\operatorname{Dom}A^2$ 上成立，$L=i[Q,H]$ 按形式使用。
* 有强连续等距半群 $U_s$，$s\ge0$，保持 $E$，且在 $V$ 上有[径向一次项的弱导数](../weakform/velocity.md#先用等距性再对能量取一侧导数)
$$
    \partial_s\langle w,U_s v\rangle\big|_{s=0+}=iL(w,v).
$$
同时 $A[U_s v]\le e^{-2ds}A[v]$。

确实由 (1)，$A$ 的半径相位一次项、二次项及切开公式与实际能量相同。半径光滑乘子的搬移和热核到余弦的推导见[参照能量的热算子](../copy/equivalent.md#参照能量的热算子)，使用 (1) 即可。特别 $\cos(t\sqrt A)$ 相对 $R$ 的速度至多 $1/2$，故 $v$ 和 $Av$ 具有所需共同半径支撑。等距条件取 $w=Av$ 于弱导数，再用 $A[U_s v]-A[v]\ge2\Re\langle Av,(U_s-1)v\rangle$，即给前一项曲率界。由[低谱零能及磁迹插值](perturbation.md#参照振子的低谱也是实际低谱的一部分)，该界给 (2)，那一步只用 $A,H$ 一致可比。

## 同一枚标签的质量谱

由[磁迹及其伸缩](../weakform/beta.md#标签的两个范数)有 $S_t\gamma=e^{dt}\gamma$，这由实际一次质量谱直接取出，不用该文的分裂条件。并且 $\gamma$ 消去 $\ker A=\ker H$，只支在 $R=0$。后者指它在 $E$ 中对支撑离零的向量取值为零，允许没有半径零的 Hilbert 向量。事实上 $e^{-\epsilon H}\gamma\to\gamma$ 于 $E^*$，同时 $\|R e^{-\epsilon H}\gamma\|\le C\epsilon^{(1-d)/2}$，由[一次高斯和同阈值比较](../copy/oscillator.md#高斯向量和半径误差)即得。

令 $\mathsf M_A=2\sqrt A$。因两图范数等价，$\gamma$ 作为 $\operatorname{Dom}\sqrt A$ 的对偶读数有局部有限的 $\mathsf M_A$ 谱测度。用 (1) 的齐性，正半轴上的谱测度为
$$
                  c_A^2 m^{2d-1}dm,\qquad c_A>0 .
$$
具体地有界谱集 $J$ 上的测度用 $\|\mathbf1_J(\mathsf M_A)\gamma\|^2$ 定义，伸缩 $J\mapsto e^t J$ 使它乘 $e^{2dt}$，在对数轴去掉该权即为平移不变测度。无零原子而标签非零，故常数严格正。取
$$
 \begin{gathered}
       \mathcal K_1=L^2(m^{2d-1}dm),\qquad
       I_A f=c_A^{-1} f(\mathsf M_A)\gamma,\qquad
       J_A=I_A\mathcal H_{2d} .
 \end{gathered}                                                      \tag{3}
$$
先对有界紧谱窗定义，再按等距延拓。这里 $\mathcal H_{2d}$ 是[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标)，$J_A$ 的输入用 $r^{2d-1}dr$，$R_1$ 在这份表示中乘 $r$。$I_A$ 交织质量和物理伸缩。

## 有限传播给整个一次半径谱序

对任意 $B>0$ 有
$$
       \boxed{\quad
            J_A\mathbf1_{R_1\le B}\mathcal K_1
                      \subset\mathbf1_{R\le B}\mathcal K .
       \quad}                                                       \tag{4}
$$
在 (4) 的左侧 $\mathcal K_1$ 用一次半径表示。取 $w\in C_c^\infty(0,B)$，令 $f=\mathcal H_{2d}w$。由[低维 Hankel 核的逐项计算 (3)](potential.md#相位速度和半径的谱序)，$f$ 是偶 Schwartz 函数，普通 Fourier 变换支在 $[-B,B]$。那里的计算对 $0<d<1/2$ 保留了核中的一阶导数项，不使用幂势。于是 $f(\mathsf M_A)$ 是这些时刻的余弦积分。它把支在 $R>B+\epsilon$ 的 $E$ 向量送进支在 $R\ge\epsilon$ 的 $E$ 向量，由于 $\cos(s\mathsf M_A)$ 的传播宽度至多 $|s|$。故与 $\gamma$ 的配对为零。由 (3) 得 $J_A w$ 支在 $R\le B$，其中离 $B$ 有正隙的 $E$ 测试在相应外段稠密，可先用光滑半径截断。对 $w$ 用稠密性即得 (4)。

## 参照高斯必须取等

以 $\|g_1\|=1$ 的[磁高斯](../copy/oscillator.md#高斯向量和半径误差) $g_t$ 记
$$
              \delta_A=\|R_1 g_1\|^2-\|R J_A g_1\|^2\ge0 .
$$
由 (2) 推出
$$
                            \delta_A=0.                             \tag{5}
$$
为明确引用范围，[正振子磁点证明](../copy/oscillator.md)的定量部分从 $\delta>0$ 和磁谱在 $[0,d)$ 为零这两条出发取得矛盾。这里各步都可用于 $A$，逐项所需条件如下。

* $J_A g_t$ 是 $e^{-tA}\gamma$ 乘同一非零常数，$A J_A g_t=-J_A g_t'$；$R_1^2g_t=t^2 g_t'+dt g_t$ 为一次高斯的恒等式。
* (4) 给所有半径矩的上盖。$J_A$ 与对数半径伸缩交织，故[有方向解析嵌入](../atlas/causal.md#有方向的嵌入)及高度一范数差的公式成立，包括可能的零半径投影。由 Schwarz–Pick，若 $\delta_A>0$，该差 $b_A(s)$ 严格正且 $|b_A'|\le b_A$。这给出[单温度导数估计](../copy/oscillator.md#对一枚温度导数的控制)的同一常数。即便不另设实结构，二阶矩上盖在正负两半轴分别用单调的 $e^{-s} b_A(\pm s)$，$s\ge0$，再按两边质量加权即可。
* 取 $P_A=\mathbf1_{[0,d)}(K_A)$。初值 $P_A J_A g_t\to0$ 由 (2) 与 $E^*$ 图收敛给出。故[沿低谱积分](../copy/oscillator.md#沿低谱积分)逐式适用，得
$$
             \delta_A\le d\|P_A J_Ag_1\|^2
               \le \frac{d\,(2.21)^2}{(1+d/2)^2}\delta_A .
$$
因 $d<1/4$，末系数小于一，证 (5)。这一步没有把参照能量的磁网性质当作前提。

(4) 给
$$
     \|\mathbf1_{R\le B}J_A g_1\|^2
                  \ge\|\mathbf1_{R_1\le B}g_1\|^2 .
$$
由 (5) 将差对 $2B\,dB$ 积分为零，右连续给每个 $B$ 上取等。因 (4)，左侧减去右侧正是 $\|\mathbf1_{R\le B}J_A\mathbf1_{R_1>B}g_1\|^2$。所以
$\mathbf1_{R\le B}J_A g_1=J_A\mathbf1_{R_1\le B}g_1$。这些区间投影的乘积仍是同类投影，且 $g_1$ 处处正，故上述交织延至整个一次半径空间。因此 $R J_A=J_A R_1$，按完整谱演算成立。

## 将精确轨道送回真实质量

令 $w_t=e^{-tA}\gamma$。由 $J_A$ 的交织及一次高斯，
$$
               w_s=(t/s)^d e^{-(1/s-1/t)Q}w_t
                                     \qquad(0<s<t).
$$
采用[参照形式差的消去](../copy/equivalent.md#真实质量形式与参照形式的差)。对每个 $v\in E$，固定 $s$，由 (1) 和 $A,H$ 可比，
$$
 \begin{aligned}
     |D(v,w_s)|&=(t/s)^d |D(e^{-(1/s-1/t)Q}v,w_t)|\\
                &\le C_{s,v}\,t^d\sqrt{A[w_t]}
                   \le C'_{s,v} t^{(d-1)/2}\longrightarrow0 .
 \end{aligned}
$$
乘子图界用[半径相位](../modular/pencil.md#局部相位的精确系数)，最后一步用 $\|w_t\|^2=c'_A t^{-d}$ 的导数。故 $D(\cdot,w_s)=0$。于是 $w_s\in\operatorname{Dom}H$ 且 $H w_s=A w_s$。在实际 $H$ 的每个有界谱段上解热方程，初值由 $w_s\to\gamma$ 于 $E^*$ 得到，故 $w_s=e^{-sH}\gamma$。实际的整条高斯轨道也满足同样的两时刻式。可由两份磁谱的归一常数相同及质量高斯的全备性得到 $I_A=I$，这里 $I$ 是实际一次嵌入。因此 $R$ 在实际一次空间同样取满一次半径，按[外楔交与内截锥的谱序](../atlas/causal.md#质量差与零半径)和[整锥严格角差](../coboundary/mellin.md#结论)得全阶磁共形。

## 任一正时刻的增长率

若有[参照形式所用的角群](perturbation.md) $Z_t$，取 $U_t=S_t Z_t$，记 $\lambda=2(1-d)$。若在某个 $l>0$ 有
$$
            \boxed{\quad H[Z_l v]\le e^{\lambda l} H[v]
                                 \qquad(v\in E),\quad}              \tag{6}
$$
则已得全阶磁共形。这里用 $H$ 半范数在紧时间段上有双向一致图界，例如[有限弱交换子界](../weakform/energy.md)足够。只给 $E$ 图范数界时，因与 $S_t$ 交换，可将 $H[v]$ 经物理伸缩放大后约去共同倍率，去掉低阶项。

证明取
$$
       A[v]=\frac{\int_0^l e^{-\lambda r} H[Z_rv]\,dr}
                           {\int_0^l e^{-\lambda r}dr}.
$$
它与 $H$ 一致可比，齐性成立。$Z_r$ 与 $Q,U_s$ 交换，故不改相位的一次和二次系数，见[参照形式的构造](../copy/uniform.md#参照形式的构造)。于是 (1) 成立。对每个 $v$，函数 $F_v(r)=e^{-\lambda r}H[Z_rv]$ 满足 $F_v(r+l)\le F_v(r)$，因 (6) 可用于 $Z_rv$。所以
$$
          A[Z_t v]\le e^{\lambda t} A[v]\qquad(t\ge0).
$$
用物理伸缩即给 $A[U_t v]\le e^{-2dt}A[v]$，按前文得证。特别，只要
$$
     \liminf_{t\to\infty}\frac1t\log
                 \sup_{H[v]>0}\frac{H[Z_t v]}{H[v]}
                                           <2(1-d)
$$
即有共形。没有把严格号换为等号；若只在有限时刻达到 (6) 的取等阈值，仍可直接用 (6)。

## 单向等距半群的严格版本

只设[单侧角向界](../weakform/semigroup.md#结论)给出正时等距半群 $Z_t$，并有
$$
             H[Z_t v]\le e^{K_0t}H[v]\qquad(t\ge0)
$$
对某个有限 $K_0$。如果某个 $l>0$ 满足
$$
             e^{-\lambda l} H[Z_l v]\le(1-\delta)H[v]
                          \qquad(v\in E,\ \delta>0),                \tag{7}
$$
则仍有共形。此处不预设满射或反向能量界。

将上一节的参照平均加上 $\epsilon H$ 再除以 $1+\epsilon$，记结果为 $A$。因 $\epsilon>0$，$A$ 与 $H$ 一致可比。由[单侧半群的弱导数和一次项保持](../weakform/velocity.md#先用等距性再对能量取一侧导数)，$Z_r$ 等距且保存 $Q$ 和 $L$ 的形式，故 (1) 仍成立。具体地 $U_r=S_r Z_r$ 保持 $L$，而 $S_r$ 的两种相反伸缩权使它也保持 $L$。对 $0\le z\le1$，有
$$
       F_v(z+l)-F_v(z)\le-\delta F_v(z),\qquad
       F_v(z+t)\le e^{(K_0-\lambda)t}F_v(z)
                                                \qquad(t\ge0).
$$
因此由积分平均的右导数，令 $N=\int_0^l e^{-\lambda r}dr$，得
$$
    \limsup_{t\downarrow0}\frac{F_v(t)-F_v(0)}{t}
                                         \le (K_0-\lambda)H[v],\qquad
    \limsup_{t\downarrow0}\frac{e^{-\lambda t} A[Z_t v]-A[v]}t
            \le\frac{-\delta/N+\epsilon(K_0-\lambda)}
                       {1+\epsilon} H[v].
$$
取 $\epsilon$ 充分小，最后一行非正。能量时间函数连续，因为从上盖在零处有图范数强连续，再用半群律和图有界性。将所证右导数不等式用于每个 $Z_s v$，即 $e^{-\lambda s} A[Z_s v]$ 的右上导数处处非正，故连续函数不增。这样又有 $A[U_t v]\le e^{-2dt} A[v]$，证 (7) 的推论。此处也可用上一节的严格渐近增长检验。

(6)、(7) 均未从 W 得出；它们无需压强、全局单向收缩，或任何特定的一阶曲率下界。
