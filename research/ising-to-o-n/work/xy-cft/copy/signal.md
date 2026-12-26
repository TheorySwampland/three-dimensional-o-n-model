# 两份正平移上一排试验所需的一次磁信号

**条件定理，研究推导待复核。** 采用[两份正平移](remainder.md)的三维自由 XY、$\beta_\chi$ 及附加条件。令
$$
 d=\Delta-\tfrac12\in(0,1/4),\qquad H=P_u=H_\infty+H_{\rm r},\,
    p=P_v,\quad k=P_y,\quad \mathcal M=M(W),\quad W=\{u>0,v<0\}.
$$
$J$ 为 $\mathcal M$ 的模共轭，$\delta_W$ 为模算子。将 $x$ 轴反射，$u,v$ 对换，[光面测度](../action/moment.md)在另一张光面上给出
$$
    \widetilde P_f=\int f(y)d\widetilde\mu(y),\qquad
       \widetilde P_1=H,\qquad\widetilde Q=\widetilde P_{y^2}.
$$
对非负有界连续 $f$，$e^{-i\widetilde P_f}$ 给反楔内移，故 $e^{i\widetilde P_f}$ 给右楔内移。以下并不把 $\widetilde P_f$ 拆成两份，也不认为它与 $Z_t$ 交换。

## 一步的下界

若全阶磁共形不成立，则存在常数 $c,K>0$ 使以下结论成立。给定充分小的 $\epsilon>0$，置 $w=K\epsilon^{-d}$。有自伴 $X\in\mathcal M$，令 $Y=JXJ\in\mathcal M'$，则
$$
         \|X\|=\|Y\|\le C\sqrt{\log(1/\epsilon)},\qquad
         \|X\Omega\|=\|Y\Omega\|\le C .
$$
取 $1\le a\le2$，
$$
 \begin{aligned}
   D&=\exp(i p-i a H_\infty-i\epsilon H_{\rm r}),\\
   C(g)&=\langle e^{i\epsilon\widetilde P_g} X\Omega, D Y\Omega\rangle .
 \end{aligned}
$$
对任意 $0\le g,f\le1$ 连续有界且在 $|y|\le w$ 分别等于零和一，有
$$
 \boxed{\qquad
           \Re C(g)-\int_1^\infty\Re C(g+s f)\,\frac{ds}{s^2}
                          \ \ge\ c\,\epsilon^d .\qquad}              \tag{1}
$$
$C(g)$ 也等于真空下右楔内经剖面内移的 $X$ 和另一侧 $DYD^*$ 的乘积期望，因为 $D$ 将反楔共轭入反楔。这个判据的应用只用一份测试，之后才沿横向移动。

## 取高而有宽度的动量

在第一实分量的[一次表示](../coboundary/parabola.md#结论)中记
$$
           q=H=\frac{k^2+m^2}{4p},\qquad
           d\nu=\frac{dp}p\,dk\,m^{2d-1}dm .
$$
常数吸收在磁向量中。取实非负非零紧支光滑 Gevrey 函数 $F,G,h$，分别支在 $(1,2),(-1,1),(-1/4,1/4)$，令 $\int h=1$。取 $L=\epsilon^{-1/2}$，
$$
         G_L(y)=L^{-1/2}G(y/L),\qquad
             \zeta_L(q,p,k)=
                  \widehat h(q+p)\widehat F(q-p)\widehat G_L(k),
                              \quad\widehat h(z)=\int e^{itz}h(t)dt .
$$
$\zeta_L$ 为时空窗 $h(t)F(x)G_L(y)$ 的一次磁向量，省略同一个非零归一常数。用将 $(u,v,y)$ 送到 $(e^{2r}u,v,e^r y)$ 的物理酉 $G_r^{\rm geom}$，取
$$
             r=\tfrac12\log\epsilon,\qquad
                   \xi=G_r^{\rm geom}\zeta_L .
$$
它仍是右楔中的实向量，$H_\infty,H_{\rm r}$ 在该变化下的能量同乘 $\epsilon^{-1}$，而 $p$ 不变，$\widetilde Q$ 也不变。前两份缩放用[物理伸缩与极限平移](remainder.md#两份正平移)，末项用另一张光面上的坐标和总量缩放。

有一致上界
$$
                  \|\xi\|\le C,\qquad
                  \widetilde Q[\xi]\le C L^2=C/\epsilon .            \tag{2}
$$
第一式也见下节。对第二式按[两份半径的序](../atlas/causal.md#三种半径)及[一次二次矩](../coboundary/parabola.md#结论)，对换 $u,v$ 后有
$$
       \widetilde Q[\zeta_L]\le
             C\int dq\,dk\,m^{2d-1}dm
                    \big(|\partial_k\zeta_L|^2+
                                   |\partial_m\zeta_L|^2\big).
$$
此时固定 $q$，$p=(m^2+k^2)/(4q)$。不落在 $\widehat G_L$ 上的导数只多 $k/(2q),m/(2q)$。两者平方和为 $p/q$。所以积分在每个固定 $k$ 处至多
$$
 C_N\big(|\widehat G_L(k)|^2+|\widehat G'_L(k)|^2\big)
       \int_0^\infty\int_0^\infty
               m^{2d-1}(1+p/q)(1+q+p)^{-N}\,dm\,dq .
$$
用 $m=\sqrt q\,z$ 后，$p\ge z^2/4$，吸收一幂 $1+p$，余下的 $q^d(1+1/q)$ 在零可积，故最后积分一致有界。Plancherel 给 (2)。

## 只在等时窗上截断

$\xi$ 可用自伴 $X\in\mathcal M$ 使
$$
         \|X\Omega-\xi\|\le \epsilon,\qquad
                        \|X\|\le C\sqrt{\log(1/\epsilon)}.            \tag{3}
$$
事实上令 $B_L$ 为[真实等时磁积分](../action/plane.md#自由态的等时群)，用窗 $F G_L$。在真空下二阶矩一致有界。横向两位置差在 $[-1,1]$ 时，核 $((x-x')^2+(y-y')^2)^{-\Delta}$ 在二维局部可积。差在其外时由 $|y-y'|^{-2\Delta}$ 上盖，在一维可积。于是先对 $x,x'$ 及横向差积分，再用 $\|G_L\|_2=\|G\|_2$ 可得。所选窗非负，[分量配对上界](../../os/cluster.md)给所有偶矩至多 $(2n-1)!!C^n$。因此把 $B_L$ 的谱截在绝对值 $M$ 内，得到 $B_L^{(M)}$，作用真空的误差至多 $C e^{-c M^2}$。

这里 $B_L$ 的谱投影在任何含其等时支撑的有界开邻域磁代数中。为说明这一点，在欧氏正时间留白的平滑多项式准备上，[等时插入 (1)–(2)](../action/plane.md#一端能量控制)给实时间近似恒等核涂抹的磁场强趋于 $B_L$。这些准备是 $B_L$ 的算子核心。确实它们稠密，且各自为 $B_L$ 的解析向量，把 $\|B_L^n v\|^2$ 展开后用同一配对上盖，固定准备的有限个点只多常数及固定次多项式。故实时间涂抹的自伴算子强预解收敛，从而有上述隶属关系。所取涂抹可用紧支 Gevrey 窗。对 $B_L^{(M)}$ 的实时间平移按 $h$ 作平均，仍在右楔内；这里用 $|t|<1/4$ 和 $x>1$。先在真空向量上比较，再作 $G_r^{\rm geom}$ 共轭，取 $M=C'\sqrt{\log(1/\epsilon)}$，得到 (3)。

## 模条带中点和余项质量

先以 $\xi,J\xi$ 代替 $X\Omega,Y\Omega$。对常数剖面 $s\ge0$，有
$$
 \begin{aligned}
  c_s&=\langle e^{is\epsilon H}\xi, D J\xi\rangle\\
     &=\big\langle\delta_W^{1/4}\xi,\,
        e^{-p-aH_\infty-\epsilon H_{\rm r}-s\epsilon H}
                                  \delta_W^{1/4}\xi\big\rangle .
                                                                    \tag{4}
 \end{aligned}
$$
$J\xi=\delta_W^{1/2}\xi$ 由实楔空间给出。三份平移强交换，$V(t)=\delta_W^{-it/(2\pi)}$ 共轭分别使 $p,H_\infty,H_{\rm r}$ 乘 $e^{-t},e^t,e^t$。故实参数的酉 $D e^{-is\epsilon H}$ 经此共轭后，在 $-\pi\le\Im t\le0$ 有有界延拓。取 $t=-i\pi/2$ 即给 (4)。具体地可先在 $\log\delta_W$ 的紧谱测试间搬动指数，再用 $\xi\in\operatorname{Dom}\delta_W^{1/2}$ 的图逼近。此处不需 $H_\infty$ 或 $H_{\rm r}$ 单独保持一次空间。

撤去 $G_r^{\rm geom}$ 后，(4) 的输入是 $\delta_W^{1/4}\zeta_L$，所读算子是
$$
             e^{-p-a H_\infty/\epsilon-H_{\rm r}-sH}.
$$
在一次坐标上，输入为
$$
   \widehat h(i(q-p))\,\widehat F(i(q+p))\,\widehat G_L(k).          \tag{5}
$$
确实对实推进，时空指数中的 $q,p$ 分别被乘 $e^t,e^{-t}$。代入 $t=i\pi/2$ 即得，因 $x>|t_{\rm phys}|$，延拓至此角在一次范数中成立。可在开条带内先用紧动量测试作解析唯一性，端点用模谱截断和 (5) 的可积性。两个 Laplace 因子在任意固定正紧 $q,p$ 矩形上有严格正下界。

令
$$
          X_{\rm r}=\frac{4pH_{\rm r}}{\mathsf M^2}
                 \qquad(\mathsf M>0).
$$
它与 $p,k,\mathsf M$ 强交换。对一次向量读联合谱时，在每个 $p,k,m$ 给 $X_{\rm r}$ 同一概率分布，即[余项质量的 Beta 混合 (2)](../weakform/beta.md#结论)，取第一实磁分量的点标签。具体地，[分裂的质量表示](../weakform/active.md#质量空间的两份伸缩)去掉 $p,k$，任一比值的有界函数在一次质量上的压缩与质量及伸缩交换，故为常数。这一常数可用经热算子作用过的点标签读取。若不共形，混合在 $0<g<d$ 内有正权。因此存在 $c>0$，
$$
               \Pr(X_{\rm r}\ge1-\epsilon)\ge c\,\epsilon^d .
                                                                    \tag{6}
$$
取一段 $[g_0,g_1]\Subset(0,d)$ 有正权，积分 $x^{g-1}(1-x)^{d-g-1}/\operatorname B(g,d-g)$ 从 $1-\epsilon$ 到一即可。

在 $1\le p,m\le2,\ |k|\le \sqrt\epsilon,\ X_{\rm r}\ge1-\epsilon$ 内，$H=q$ 在固定正紧段上，$H_\infty=(k^2+(1-X_{\rm r})m^2)/(4p)\le C\epsilon$。又 $\int_{|k|\le\sqrt\epsilon}|\widehat G_L(k)|^2dk$ 是固定正常数。故 (4)–(6) 得
$$
           c_0-c_s\ge c'\epsilon^d\qquad(s\ge1)
$$
一致于 $1\le a\le2$，因为其余谱上的差也非负。

## 窗外位移

由 (2) 及 $|e^{iz}-1|^2\le2|z|$，有
$$
 \begin{aligned}
   \|(e^{i\epsilon\widetilde P_{g+sf}}
                        -e^{is\epsilon H})\xi\|^2
        &\le 2\epsilon(1+s)w^{-2}\widetilde Q[\xi]\\
        &\le C(1+s)w^{-2}.
 \end{aligned}
$$
因为 $g+s f-s$ 在中心段消失，段外用 $y^2/w^2$ 上盖其绝对值除 $1+s$ 后的结果。$s=0$ 可用，$s\ge1$ 的范数上界对 $ds/s^2$ 可积。恢复平均与常数剖面的差、初始期望与 $c_0$ 的差，合计至多 $C/w$。使用 (3) 只多 $C\epsilon$。取 $K$ 足够大再取 $\epsilon$ 充分小，得 (1)。注意二次矩估计只用在未截断的一次向量上。
