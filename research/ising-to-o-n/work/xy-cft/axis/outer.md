# 时间半轴的模能量等于尺度漂移加相对熵

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 取[严格两端指数的非高斯复返场](../../non-gaussianity/recurrence/strict.md)。设 $q=3-p\in(1,2)$，$\alpha=q-1$。不假设精确伸缩律。对时间轴上的一次磁空间，可以把[试轨道下界](../recurrent/outer.md)在半轴上换成一条等式。它只用正能轴谱的一个密度，允许质量谱本身有奇异部分。

## 精确式

按[时间轴谱](../modular/axis.md#时间轴谱)记 $d\sigma(E)=w(E)dE$，$E>0$。三维标量壳积分给 $w$ 非负递增，正比于质量谱在 $[0,E]$ 的累计。取实偶光滑窗 $g$ 支于 $(-R,R)$，$\widehat g(E)=\int e^{itE}g(t)dt$ 处处正，$g_s(t)=e^{-s}g(e^{-s}t)$。写
$$
 \begin{aligned}
 \xi_s&=X_0(g_s),\qquad \mathcal E_s=\langle \xi_s,H\xi_s\rangle,\\
 F(s)&=\log N(s),\qquad N(s)=e^{qs}\|\xi_s\|^2,\\
 d\nu_s(u)&=N(s)^{-1}e^{\alpha s}|\widehat g(u)|^2w(e^{-s}u)du
                  \qquad (u>0).
 \end{aligned}
$$
$\nu_s$ 是概率。对任意 $b>e^sR$，以 $E^-_{\rm ax}(b)$ 表示支在时间半轴 $(-\infty,b)$ 的实一次窗真空向量的实闭包，[模形式](../recurrent/average.md#结论及所需输入)取 $k_E=-(2\pi)^{-1}\langle\,\cdot\,,\log\delta_E\,\cdot\,\rangle$。则
$$
\boxed{
 \begin{aligned}
 D(s)&=\frac{k_{E^-_{\rm ax}(b)}(\xi_s)-b\mathcal E_s}{\|\xi_s\|^2}\\
 &=\int_{\mathbb R}
  \left[F(s)-F(s-v)-vF'(s)+D_{\rm KL}(\nu_s\Vert\nu_{s-v})\right]\,d\kappa(v),\\
 d\kappa(v)&=\frac1{4\pi}\left(\frac1{\cosh v-1}+
                               \frac1{\cosh v+1}\right)dv .
 \end{aligned}}                                                       \tag{1}
$$
这里 $D_{\rm KL}(P\Vert Q)=\int\log(dP/dQ)dP$。漂移项绝对可积，熵项可为正无穷。差值与半轴端点 $b$ 无关。式 (1) 的两个方向分别由一条解析带上的模群和平坦半轴的稠密性保证，故没有遗漏轴内其它实测试。

## 把半轴送到平坦谱

两端指数给
$$
     w(E)=E^{\alpha+o(1)}\qquad(E\to0,\infty).                       \tag{2}
$$
上界由递增性和轴上 Laplace 积分给出。下界用[累计估计](../recurrent/outer.md#记号和结论) $\int_0^E w(u)du=E^{q+o(1)}$ 及递增性。特别 $w$ 在每个正紧段上有正下界。对 $\Im z<0$ 定义外因子
$$
 Q(z)=\exp\left\{\frac{i}{2\pi}\int_{\mathbb R}
       \left(\frac1{t-z}-\frac t{1+t^2}\right)\log w(|t|)dt\right\}.
$$
$Q(-\bar z)=\overline{Q(z)}$，$\log|Q|^2$ 为 $\log w(|t|)$ 的 Poisson 积分，故几乎处处有边值，$|Q(t)|^2=w(|t|)$。边值也可在单调函数 $\log w$ 的有限导数点直接减去常数后取主值。给定任意小的 $\eta>0$，
$$
       |2\log|Q(z)|-\alpha\log|z||\le C_\eta+\eta|\log|z||.           \tag{3}
$$
确实将 Poisson 积分的变量按 $|z|$ 缩放，$\big|\log|t|\big|$ 对整个下半单位圆弧对应的 Poisson 核有一致积分界，在 $|t|<1/2$ 及 $|t|>2$ 直接用 $C/(1+t^2)$ 上盖即可。

在正能量上乘 $Q(E)e^{-ibE}$ 是从原谱到 $L^2(\mathbb R_+,dE)$ 的酉映射。它把 $E^-_{\rm ax}(b)$ **满射**至实 $L^2$ 过去窗 Fourier 变换限制到正能量所得空间。先把半轴平移到 $b=0$。若实 $h$ 光滑紧支于负半轴，$Q(z)\widehat h(z)$ 在下半平面全纯，远离零时有任意多项式衰减并带 $e^{-d|\Im z|}$ 因子，$d>0$ 是窗离零的距离。由 (3) 和移线，其逆变换是实过去窗。反向，对这样的目标窗 $h$，取 $L(z)=\widehat h(z)/Q(z)$。$L(E-i\epsilon)$ 在实轴为 Schwartz，逆变换支于 $t\le-d$，均由移线及 (3) 得到。先在时间上平滑截尾，按 Schwartz 收敛即可在原谱逼近 $L(E-i\epsilon)$。再送 $\epsilon\downarrow0$，$Q(E)L(E-i\epsilon)\to\widehat h(E)$ 于 $L^2(dE)$。近零由 $C|E|^{-\eta}$ 支配，远端用任意多项式衰减。实紧支过去窗在全部实过去窗中稠密，故得满射。

## 平坦半轴的带导数

将平坦谱上向量 $f$ 写成 $x(t)=e^{t/2}f(e^t)$，以核 $e^{-i\lambda t}/\sqrt{2\pi}$ 作 Fourier 变换。平坦实过去空间恰由
$$
             \widehat x(\lambda)=-i e^{-\pi\lambda}
                              \overline{\widehat x(-\lambda)}
$$
描述。事实上对光滑紧支的实过去窗 $h$，$\widehat x$ 为
$$
 \Gamma(1/2-i\lambda)e^{-i\pi/4-\pi\lambda/2}
       \frac1{\sqrt{2\pi}}\int_0^\infty r^{-1/2+i\lambda}h(-r)dr .
$$
此式可在正能量积分加 $e^{-\epsilon E}$ 后取极限得到。末项是对数坐标上实 $L^2$ 函数的 Fourier 变换。由 $|\Gamma(1/2-i\lambda)|^2=\pi/\cosh(\pi\lambda)$，在 $\lambda,-\lambda$ 两点上前置因子的模方和恒为 $2\pi$，故上述刻画亦充分。右侧的反线性算子是 Tomita 算子，因为其闭定义域上平方为一且不动点恰为该实空间。于是 $\delta$ 为乘子 $e^{2\pi\lambda}$。

对本题的向量
$$
          x(t)=e^{t/2}Q(e^t)e^{-ib e^t}\widehat g(e^{s+t}),
$$
在 $-\pi<\Im t<0$ 全纯，两条边有 $L^2$ 极限。支撑余量与 (3) 给闭带内两端一致指数衰减，故移线合法。写 $M(\epsilon)=\int |x(t-i\epsilon)|^2dt$，则
$$
 k_{E^-_{\rm ax}(b)}(\xi_s)
       =\lim_{\epsilon\downarrow0}\frac{M(0)-M(\epsilon)}{2\epsilon}.
                                                                         \tag{4}
$$
因为 $M(\epsilon)=\int e^{2\epsilon\lambda}|\widehat x(\lambda)|^2d\lambda$，正频尾由模算子的平方根控制，负频部分可单调收敛。这也处理了无穷模能量。

## 两边的 Poisson 积分

记 $W(t)=w(e^t)$，$\ell=\log W$，$A(t)=e^t|\widehat g(e^{s+t})|^2$。由外因子的实部公式，按实轴两侧各自换元得
$$
 \begin{aligned}
 |Q(e^{t-i\epsilon})|^2&=\exp(P_\epsilon\ell(t)),\\
 P_\epsilon f(t)&=\int f(t+v)p_\epsilon(v)dv,\\
 p_\epsilon(v)&=\frac{\sin\epsilon}{2\pi}
          \left(\frac1{\cosh v-\cos\epsilon}
                 +\frac1{\cosh v+\cos\epsilon}\right).
 \end{aligned}
$$
这是概率核。将 (4) 中的其余因子对 $\epsilon$ 求导，$e^{-ib e^{t-i\epsilon}}$ 的模方贡献 $b\mathcal E_s$，偶实窗的 Fourier 值在实轴为实，模方的一阶导数为零。交换极限由 (3)、$b>e^s R$ 和分部积分得到。因而余量等于
$$
 \lim_{\epsilon\downarrow0}\int
       A(t)\frac{W(t)-\exp(P_\epsilon\ell(t))}{2\epsilon}dt.          \tag{5}
$$

先在 (5) 中减加 $P_\epsilon W$。线性部分中用对称性移核到 $A$，极限为
$$
         \int d\kappa(v)\int [A(t)-A(t-v)-v A'(t)]W(t)dt .           \tag{6}
$$
在 $|v|\le1$ 用二阶导数界，余处由 (2) 取 $\alpha+\eta<1$，与核的指数尾相容。对于非线性部分，置 $B(y)=e^y-1-y\ge0$，则
$$
 P_\epsilon W(t)-\exp(P_\epsilon\ell(t))
  =W(t)\left[\int B(\ell(t+v)-\ell(t))p_\epsilon(v)dv
                  -B(P_\epsilon\ell(t)-\ell(t))\right]\ge0.
$$
在 $\ell$ 有有限导数的点，$P_\epsilon\ell(t)-\ell(t)=O_t(\epsilon\log(1/\epsilon))$，故第二项除以 $\epsilon$ 趋零。第一项除以 $2\epsilon$ 可按核取极限，因 $p_\epsilon(v)dv/(2\epsilon)\le C d\kappa(v)$ 且逐点趋向 $d\kappa(v)$，无穷情形用 Fatou。上述有限导数点占满测度，故非线性项极限恰为
$$
             \int d\kappa(v)\int A(t)W(t)
                            B(\ell(t+v)-\ell(t))dt .                 \tag{7}
$$
若 (7) 有限，用被积第一项控制全差再支配收敛，若无限，再用 Fatou。

将 (6)、(7) 在对称截断 $|v|>\delta$ 上合并，消去 $W(t+v)-W(t)$ 及关于 $v$ 的奇项，剩余
$$
            \int_{|v|>\delta}d\kappa(v)\int A(t)W(t)
                                [\ell(t)-\ell(t+v)]dt .
$$
按 $u=e^{s+t}$ 换元并除以 $\|\xi_s\|^2$，内积变为
$F(s)-F(s-v)-\alpha v+D_{\rm KL}(\nu_s\Vert\nu_{s-v})$。把 $\alpha v$ 换为 $v F'(s)$ 不改截断积分。由 (2)，$F$ 光滑且 $F(s)=o(|s|)$，漂移绝对可积。送 $\delta\downarrow0$ 得 (1)。

## 后果与缺口

乘 $T^{-1}\chi(s/T)$ 积分，$\chi$ 为非负光滑紧支窗，(1) 的漂移趋零。可将对称二阶差移到 $\chi$，用 $F(s)=o(|s|)$ 及 $d\kappa$ 的有限二阶矩和指数尾即得。故有号平均上界等价于**归一化频带分布与其伸缩的相对熵平均消失**。这给[角平均](../recurrent/angular.md)中严格正差的精确表达。在正频复返下，若 $\nu_s$ 随 $s$ 改变，取一对能被有界连续频带函数区分的参数，在一个邻域用相对熵对总变差的下界，再按[频带的正差](../recurrent/angular.md#频带的正差)取返回，平均的下极限为正。固定纯幂二点时，所有相对熵逐点为零。

若质量谱在正质量处有原子，则对每个 $s$ 均有 $D(s)=+\infty$。确实 $\ell$ 在相应位置有正跳，在该点两侧各取短区间，(7) 对跨点的 $v$ 至少贡献常数乘 $\int_0^\epsilon v^{-1}dv$，因 $A,W$ 在该紧段有严格正下界。这个例子也表明，若只需检验纯幂，测定远离 $v=0$ 的一小段上的有界统计量有时比证明整项模能量可积更方便。

此处未证明原格上的熵上界，也没有把整个磁词空间替换为轴一次空间来断言共形性。
