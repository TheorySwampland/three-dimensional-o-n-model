# 路径公共部分的磁高斯谱与详细平衡

**研究推导，待复核。** 取[两方向的正量](dual.md)的 W、$H_0,Q_0,D,K_+,K_-$。只用
$$
 \begin{gathered}
       0\le D\le H_0,\quad [D,H_0]=0,\quad JDJ=D,\\
       0\le K_\pm\le Q_0,\quad [K_\pm,Q_0]=0,\quad JK_+J=K_-,\\
       e^{-iuQ_0}D e^{iuQ_0}
            =u^2 e^{iH_0/u}K_{\operatorname{sgn}u}e^{-iH_0/u}
                                           \quad(u\ne0),\\
       G_tD G_{-t}=e^{2t}D,\quad G_tK_\pm G_{-t}=e^{-2t}K_\pm .
 \end{gathered}
$$
末式由 $G_t A_b G_{-t}=A_{b e^{2t}}$ 及 $K_\pm=b^2 A_{\pm b} D A_{\pm b}^*$。两份强交换均在各自的一对内。没有假定 $K_+=K_-$。

## 结论

在一次磁分量的 $(p,k,m)$ 坐标，固定实非零光滑 $h$ 支在正紧段，取
$$
        v_t=h(p)\exp\!\left(-t\frac{k^2+m^2}{4p}\right)
                               \qquad(\Re t>0),
                       \qquad \|v_1\|=1 .
$$
吸收归一化常数到 $h$ 内。写 $G_s=e^{isL_G}$，令 $\mu$ 为 $L_G$ 在 $\sqrt{K_+}v_1$ 的谱测度，$A=D[v_1]$。对 $r>0$ 令 $\rho_r$ 为特征函数 $\operatorname{sech}^r x$ 的偶概率密度。直接以 $e^{2x}$ 换元作 Fourier 变换可得
$$
      \rho_r(\lambda)=\frac{2^{r-1}}{2\pi\Gamma(r)}
                 \left|\Gamma\!\left(\frac{r+i\lambda}{2}\right)\right|^2 .
$$
在下式使用完整磁维数 $\Delta\in(1/2,3/4)$。置
$B=\rho_{1-\Delta}*\mu$，则
$$
  \boxed{\begin{gathered}
       0\le B\le\tfrac\Delta2\,\rho_2,\qquad
       B(-\lambda)-A\rho_2(\lambda)
           = e^{-\pi\lambda}\big(B(\lambda)-A\rho_2(\lambda)\big).
  \end{gathered}}                                                    \tag{1}
$$
故 $B(-\lambda)/\rho_2(\lambda)=A+O(e^{-\pi\lambda})$ 于正无穷，常数只依赖 $\Delta$。

若两份 $K_\pm$ 在这些磁热腿上的压缩相同，或仅 $\mu$ 为偶测度，则
$$
    \langle v_s,K_\pm v_t\rangle
             =st\,\langle v_s,D v_t\rangle
             =st\left(\frac2{s+t}\right)^{1+\Delta}A
                                  \qquad(s,t>0).                    \tag{2}
$$
尚未由 W 证明该对称性或 $A$ 非零。

## 磁热腿的两种图界

由[横向自由因子及一次谱序](../weakform/probe.md#横向自由因子)，令
$Q_1=p(Y^2+R_1^2)$ 为含横向的标量一次二次矩。在 $v_t$ 上的变换为按 $t^{-\Delta}$ 乘高斯
$\exp(-Q_1/t)$，还带同一 $p$ 函数，见[一次 Hankel 变换](../atlas/causal.md#标量的一次坐标)。特别
$$
    \|v_t\|^2=(\Re t)^{-\Delta},\qquad
    Q_0[v_t]\le Q_1[v_t]
          =\tfrac\Delta2 |t|^2(\Re t)^{-1-\Delta}.                 \tag{3}
$$
$G_s v_t=e^{\Delta s}v_{e^{2s}t}$。因此
$$
   \sqrt{K_+} v_t=t^{(1-\Delta)/2}
                  G_{\frac12\log t}\sqrt{K_+} v_1
                                         \qquad(t>0).
$$
$Q_1$ 同样变换。对任意有限线性组合用 $K_+\le Q_0$ 及一次谱序，比较两组 $G_s$ 轨道的 Gram 核。直接算高斯内积有
$$
       \langle v_s,Q_1 v_t\rangle
                =\tfrac\Delta2 st\left(\frac2{s+t}\right)^{1+\Delta},
$$
故 $\mu\le(\Delta/2)\rho_{1+\Delta}\,d\lambda$。这也可先对时间的紧支光滑积分使用 Gram 界，再按 Fourier 变换检验谱测度。因此 $0\le B\le(\Delta/2)\rho_2$。

另一图界是，对固定 $t>0$，$u$ 在任一有界范围内且 $y=-\Im u<1/t$ 时，
$$
        \sqrt{H_0[e^{iuQ_0}v_t]}
               \le C_t\big(1+(1/t-y)^{-(1+\Delta)/2}\big).          \tag{4}
$$
常数可依赖所用范围。说明临界端 $y\uparrow1/t$。对 $j=0,1$，由同阈值的半径谱序
$$
       \|e^{yQ_0} H_0^j v_t\|
               \le C_t(1/t-y)^{-\Delta/2-j}.
$$
确实在一次表示 $H_0^j$ 为热长的 $j$ 次导数，故径向高斯只多次数至多 $j$ 的 $Q_1$ 多项式。$Q_0$ 的递增函数可按尾积分逐项上盖，因一次谱序也适用于这些输入。又
$\|\sqrt{Q_0}e^{yQ_0}v_t\|\le C_t(1/t-y)^{-(1+\Delta)/2}$。
在[径向切开式](harmonic.md#半径截断的基本式)中取 $e^{yQ_0}$，首项以两份权图的 Cauchy 估计，导数项由最后一界控制，得 (4)。这里先用远端光滑截断再按闭性或图收敛放开，整个物理空间的切开式来自[光面二次项](../action/speed.md#抛物线)和[根号传播](../modular/oscillator.md#根号的有限传播)。实相位部分再用精确二次式。对 $y\le0$ 的有界段用高斯乘子界。由这些局部图界和弱全纯性，$e^{iuQ_0}v_t$ 在所写开半平面是 $H_0$ 形式图值的全纯函数。

## 调节两槽热长，得到裂缝外的一份全纯函数

在 $|\Re z|<1$ 令
$$
          f_\pm(z)=\langle v_{1+\bar z},K_\pm v_{1-z}\rangle .
$$
由 (3) 及谱演算，按形式读全纯。对每个 $-1<x<1$，取
$$
     L_x(u)=D(e^{i\bar uQ_0}v_{1+x},e^{iuQ_0}v_{1-x}).
$$
由 (4)，$L_x$ 在
$-1/(1-x)<\Im u<1/(1+x)$ 全纯。对实 $u\ne0$，两份正量的关系给
$$
                   L_x(u)=u^2 f_{\operatorname{sgn}u}(x-i/u).       \tag{5}
$$
于是 $-(z-x)^2 L_x(-i/(z-x))$ 全纯于以 $[-1,x]$、$[x,1]$ 为直径的两个闭圆盘之外。它在下半平面与竖条带的共同部分同 $f_+$ 相等，在上半平面同 $f_-$ 相等，由 (5) 及全纯唯一性即得。任一这样的共同部分可先竖直向远处移动，故是连通的。

不同 $x$ 的两份延拓也在公共域重合。公共域中非实点可向上或向下远移再沿水平线进入竖条带，轴上的点则在 $[-1,1]$ 以外。取遍 $x$，覆盖 $\mathbb C\setminus[-1,1]$，因为任一竖条带内的非实点都可取 $x=\Re z$。所得函数记为 $F$。由 $Jv_t=v_{\bar t}$、$JK_+J=K_-$ 得 $f_-(-z)=f_+(z)$，故 $F$ 为偶函数。在无穷远用 $x=0$ 展开，
$$
                          F(z)=-A z^2+O(1).                         \tag{6}
$$
区间上方与下方的边值可不同。直接越过这条区间拼接会额外要求两份压缩相同。

## 平移一条宽度为圆周率的带

置
$$
        T(w)=F(\tanh w)-A\operatorname{sech}^2 w,
                           \qquad -\pi<\Im w<0 .
$$
中点 $-i\pi/2$ 由 (6) 及 $\operatorname{sech}^2 w=1-\tanh^2 w$ 可去。上、下边值分别为
$$
 \begin{aligned}
       T(x)&=\operatorname{sech}^{1-\Delta}x
                         \int e^{-ix\lambda}d\mu(\lambda)
                                -A\operatorname{sech}^2 x,\\
       T(x-i\pi)&=T(-x).
 \end{aligned}                                                       \tag{7}
$$
上边第一项就是 $f_+(\tanh x)$，由 $G$ 轨道的伸缩公式得到。两边都由 $C e^{-(1-\Delta)|x|}$ 上盖。

说明移线时条带内部没有额外边项。先在 $z$ 接近一处记 $\epsilon=|z-1|$。当 $\Re z<1-\epsilon^2/2$ 时，(3) 给
$|F(z)|\le C\epsilon^{-\Delta}$，因为一槽热长模为 $\epsilon$，实部至少 $\epsilon^2/2$。在其余区域用 $x=0$ 的延拓，此时
$$
             1+\Im(-i/z)=1-\Re z/|z|^2\ge c\epsilon^2,
$$
故由 (4) 得 $|F(z)|\le C\epsilon^{-1-\Delta}$。另一端用偶性。于是 $T(w)$ 在整个闭带只按 $C e^{C|\Re w|}$ 增长。对
$T(w)e^{\pm(1-\Delta)w}e^{-\eta w^2}$ 在长矩形用最大值原理，先延长再送 $\eta\downarrow0$，得 (7) 的衰减界在全带仍成立。

对 (7) 乘 $e^{i\lambda w}$ 作条带积分，因下边的指数多 $e^{\pi\lambda}$，得到 (1)。若 $\mu$ 为偶，(1) 给 $B=A\rho_2$，于是 (7) 恒零，$f_+(z)=f_-(z)=A(1-z^2)$。若一开始两压缩相同，由 $f_-(-z)=f_+(z)$ 也有 $\mu$ 为偶。最后用 $G_s$ 同比改变热长及 $D$ 与 $H_0$ 的强交换，即得 (2)。
