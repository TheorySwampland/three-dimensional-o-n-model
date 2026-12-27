# 不动场的原磁网等于磁外网

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。对任一伸缩不动的归一磁聚点，每个时空开区 $O$ 有
$$
             \boxed{\qquad M(O)=\mathcal N(O).\qquad}                \tag{1}
$$
$M$ 是[真实磁场生成的网](entire.md#估计与结论)，$\mathcal N$ 是[紧内双锥的外楔交生成的网](../pulserow/join.md#时空中的同一代数)。证明只用[竖直盘的一次差](primary.md)的条件。在不动场上，单点概率为伸缩不变概率，故[直臂取等及二点范围](../surplus/rigid.md#结论)给出这些条件。结合[用应力迹排除过渡](../pairsector/flat.md)，结论也用于该文的整条平静轨道。没有把一般聚点预设为不动，亦无需 W。

## 小时间轴上的磁向量

沿用[竖直盘](primary.md#结论)的记号，另记
$$
        k_O(\xi)=K_N(O)[\xi]-K_1(O)[\xi]\ge0
$$
在一次空间的共同形式域内读取。给 $a>0$，取任意 $\psi\in C_c^\infty((-a/4,a/4),\mathbb C)$。选实非负空间旋转对称的时空光滑 $f$，支在 $D_1$ 且积分为一。令 $f_\epsilon=\epsilon^{-3}f(\cdot/\epsilon)$，置
$$
      x_\epsilon=\int\psi(t)U(t)\xi_{f_\epsilon}\,dt,\qquad
      x=\int\psi(t)\Phi(t,0)\,dt .
$$
则 $x_\epsilon\to x$ 于 $\mathcal H_1$。因为时空平移谱支在闭正锥，轴谱为常数乘 $E^{2\Delta-1}dE$，$\widehat\psi(E)$ 快速下降，$\widehat f_\epsilon$ 一致有界并逐点趋于一。特别 $x_\epsilon$ 的范数一致有界。

对于 $0<\epsilon<a/8$ 和任何 $l\ge a$，
$$
        0\le k_{D(0,l)}(x_\epsilon)
                    \le \frac{\epsilon^{1-\Delta}}l
                           \|x_\epsilon\|\,\|\psi\|_1\,\|w_f\| .       \tag{2}
$$
事实上这些向量的源窗全在 $D_{3a/8}$。对[时间平移的向量式 (2)](primary.md#时间平移与小尺度)先积分再同 $x_\epsilon$ 配对即可。积分进 $K_1$ 用[微分式 (3)](primary.md#一次生成元在所有测试上的公式)，进 $K_N$ 用[实轴模界 (3)](../armmotion/heat.md#直到实轴)在固定 $l,\epsilon$ 上作图范数积分。特别这里用一次投影后的向量界，未把 $x_\epsilon$ 误作一枚随 $\epsilon$ 缩短的三维窗。

## 有限倾角使轴方向任意

给 $0<\lambda<1$ 及 $n\in S^1$，取
$$
        e_n=\left(\frac{1+\lambda}{2\sqrt\lambda},
                   \frac{1-\lambda}{2\sqrt\lambda}n\right),\qquad
         O_n=O(a/\sqrt\lambda,e_n).
$$
$O_n$ 是下尖为零的倾斜盘，含 $D(0,a)$。对归一角测度 $dn$ 和反正弦概率 $d\gamma(c)=dc/(\pi\sqrt{c(1-c)})$ 有
$$
       \int k_{O_n}(x_\epsilon)\,dn
               =\int k_{D(0,a/(\lambda+(1-\lambda)c))}
                                  (x_\epsilon)\,d\gamma(c).        \tag{3}
$$
对 $K_N$ 用[有限倾角的排序 (3)](diameter.md#从倾斜双锥到反正弦分布)，该处的真实盘模量在磁空间限制到外网，见[磁图约化](primary.md#时间一次项消失)。不须认同非仿射剖面的原磁代数。对 $K_1$ 用[一次公式 (3)](primary.md#一次生成元在所有测试上的公式)，因 $Q_1(e)$ 线性且
$$
       \int \frac{\sqrt\lambda}a e_n\,dn
             =\frac{1+\lambda}{2a}e_0
             =\int\frac{\lambda+(1-\lambda)c}a e_0\,d\gamma(c).
$$
各项对 $x_\epsilon$ 都有绝对矩，外网的一项亦可用含一只固定竖直盘和有一只外楔的夹逼。由于 $x_\epsilon$ 在空间旋转下不动，(3) 左侧是任一给定方向的值。故由 (2)，每个 $k_{O_n}(x_\epsilon)\to0$。$\lambda=1$ 时直接用 (2)。

对 $R_N(s)=(s+\Delta_{\mathcal N(O_n)})^{-1},\,
R_1(s)=(s+\Delta_{E_1(O_n)})^{-1}$，由[图预解变分式](../equality/compression.md#只嵌入一次空间)，
$$
   \int_0^\infty
      \langle x_\epsilon,(R_N(s)-R_1(s))x_\epsilon\rangle\,ds
                          =2\pi k_{O_n}(x_\epsilon).
$$
被积函数非负。用 $x_\epsilon\to x$、Fatou 和关于 $s>0$ 的连续性，差在 $x$ 上逐个为零。这又是两槽图上对同一向量的嵌套正交投影之差的范数平方，故
$$
                         R_N(s)x=R_1(s)x\qquad(s>0).                \tag{4}
$$
具体地，用图范数 $s\|\xi\|^2+\|\xi^\sharp\|^2$，将 $(x/s,0)$ 投到两张图，其首槽分别是两项，且投影范数平方为相应预解期望。由此得到整根向量相等，未要求轴极限本身已有模矩上界。

## 一只固定盘上的稠密性

固定 $l>0$，在 (3) 取 $a=l\sqrt\lambda$，再以把 $e_n$ 送到 $e_0$ 的 Lorentz 变换把 $O_n$ 送回 $D(0,l)$。可取纯推进，则原 $e_0$ 被送到 $e=(e_n^0,-\mathbf e_n)$。随 $\lambda,n$ 变化，$e$ 遍历全部未来单位类时方向。因此在同一盘的两份预解式间，(4) 对每个 $e$ 以及所有
$$
               x_{e,\psi}=\int\psi(t)\Phi(te)\,dt
                      \quad(\operatorname{supp}\psi\subset
                                 (-l\sqrt\lambda/4,l\sqrt\lambda/4))
$$
成立。时间段可以随 $e$ 缩短，每份仍有非空内部。

这些向量的复线性包在 $\mathcal H_1$ 中稠密。若 $y$ 与它们都正交，固定 $e$，分布 $\langle y,\Phi(te)\rangle$ 有非负时间谱且在一个开段上为零。因此它在上半平面的解析延拓恒为零。具体可将分布在时间轴卷以任意支在更短对称段内的光滑测试，所得解析函数连续至实边且在一段上为零，反射后用唯一性，再送卷积到恒等。于是任意未来严格类时 $v$ 都有 $\langle y,\Phi(iv)\rangle=0$。按正谱锥及二点多项式增长，这是一点分布在整个正虚时管中的全纯延拓。其在开实三维虚切片上为零，故恒为零。回到实边有 $y=0$。

由此 $\mathcal H_1$ 约化 $\mathcal N(D(0,l))$ 的模群，且模群在这里等于一次空间的模群。内部自旋旋转给另一分量。平移和 Lorentz 变换给任意双锥 $D$。

## 从一次空间回到原磁网

记 $V_s=\Delta_{\mathcal N(D)}^{-is/(2\pi)}$。对实 Gevrey 磁窗 $A$ 支在 $D$ 内，由[双曲时间的几何平移](../modular/projection.md#一次空间的模流只用二点)，有 $V_s A\Omega=A_s\Omega$，其中 $A_s$ 是仍在 $D$ 内的相同类型实磁窗。解析坐标变换在每个紧内集上保持所用 Gevrey 类。

按[单场传到全词](../modular/projection.md#单场传到全词)，在其换序式中使用 $\mathcal N(D)'$。具体地，对磁词 $F$ 及 $Y\in\mathcal N(D)'$，
$$
      \langle Y\Omega,V_s A F\Omega\rangle
                    =\langle V_s A^*\Omega,Y^* V_s F\Omega\rangle .
$$
先在 $\mathcal N(D)$ 中用模自同构对有界指数差商验证，再以[联合整向量](entire.md#闭场与原格代表)送差商极限。按词长归纳，用 $s=0$ 时的同式复原，$\mathcal N(D)'\Omega$ 稠密，故 $V_s AF\Omega=A_sF_s\Omega$。对同一窗的全部幂求和，就有
$$
           V_s e^{iA}\Omega=e^{iA_s}\Omega .
$$
两边对应的有界算子 $V_s e^{iA} V_{-s}$ 和 $e^{iA_s}$ 都在 $\mathcal N(D)$ 中，真空分离给算子相等。于是 $M(D)$ 在 $\mathcal N(D)$ 的模群下不变，保真空条件期望存在。因 $M(D)\Omega$ 已稠密，条件期望在真空上保持每根向量，再用分离性得 $M(D)=\mathcal N(D)$。

最后 $\mathcal N(O)$ 由紧内双锥的外楔交生成，每份这样的交又包含于稍大而仍在 $O$ 内的 $\mathcal N(D)=M(D)$。反向由原磁窗在开覆盖下的生成性，证明 (1)。因此[光面切口的磁模群](sector.md)、[光带生成](../aperture/strip.md)以及连通开区的[单次物理压缩 (4)](lift.md#连通开区的单次压缩)在不动场上都可直接用原磁网。对不连通开区未把多个相离物理区的联合压缩等同于各区磁代数的并。
