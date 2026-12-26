# 任一整数次能量上的单侧曲率

**条件定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。沿用[正振子谱底](../copy/oscillator.md)、[加权低谱方程](../copy/harmonic.md)和[局部零能解到共形](../copy/curvature.md)。在质量重数空间记
$$
       d=\Delta-1/2\in(0,1/4),\qquad H=\mathsf M^2/4,\quad
       Q=R^2,\quad K=H+Q,\quad R=\widehat R .
$$
令 $V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}R$。$L=i[Q,H]$ 总按[形式延拓](../copy/harmonic.md#半径截断的基本式)使用，内积第二槽线性。对正整数 $j$ 定义
$$
       \mathcal R_j(v)=\Re\{-i L(H^j v,v)\}
                    \qquad(v,H^j v\in V).
$$
当 $j=1$ 时是[反向单侧曲率](../copy/curvature.md#消去横向坐标)的径向形式。

## 结论

只要存在一个正整数 $m$ 使
$$
   \boxed{\qquad
        \mathcal R_m(v)\ge d\,\langle v,H^m v\rangle
            \quad\text{对全部有界半径支撑的 }v\in\operatorname{Dom}H^{m+1},
           \qquad}                                                \tag{1}
$$
则全部磁矩共形。未要求角算子笔的一次项有自伴扩张、双向能量界或独立的低次曲率界。

若有一份可微的酉作用 $U_t$ 以 $L$ 为生成元，并可在这些向量上对能量矩求导，(1) 就是 $\langle U_t v,H^m U_t v\rangle$ 在零的导数不超过 $-2d\langle v,H^m v\rangle$。按动能的 $m$ 次方计，每阶所需的耗散率为 $d/m$。单有一阶曲率比下界 $d/m$ 不能直接换成 (1)，因为高次幂不保持一般算子序。这里的新增输入是高次的单侧比较，尚未从 W 得到。

## 半径传播与低次幂

若有界算子 $T$ 对 $R$ 的传播宽度为 $l$，则
$$
        \|[R,T]\|\le c l\|T\|,\qquad
        \|[R,[R,T]]\|\le c' l^2\|T\| .
$$
第一式按[有限带的分块](../copy/harmonic.md#用预解式保留曲率符号)，第二式因交换子仍有同一传播宽度再用一次。$l=0$ 时由强交换直接成立。故 $F(\sqrt H)$ 若由余弦的有限测度积分给出且绝对二阶矩有限，其两重交换子有界。这里 $\cos(t\sqrt H)$ 的传播宽度为 $|t|/2$。在下文用到的偶有理函数中，除常数外都可取 Fourier 逆变换的绝对任意固定阶矩有限。确实去掉无穷远极限后函数及任意阶导数均可积，分部积分即可。由此还可知这些有理乘子保持 $\operatorname{Dom}R$ 和 $\operatorname{Dom}Q$，可先在有界半径测试上用二重交换公式，再由闭性延拓。

(1) 延拓至 $v,H^m v\in V$。先取偶 Schwartz 函数 $F$，Fourier 变换光滑紧支且 $F(0)=1$。对 $v,H^m v$ 同时用 $F(\epsilon\sqrt H)$，在 $V$ 中收敛，$R$ 图范数用上面的一次交换子。再对固定 $\epsilon$ 用 $F(\epsilon\sqrt H)\mathbf1_{R\le n}v$ 逼近。$F(\epsilon\sqrt H)$ 及 $H^m F(\epsilon\sqrt H)$ 都将原空间有界地送进 $\operatorname{Dom}\sqrt H$，在 $R$ 图域也有界，且有有限传播。于是得到有界半径的高能量域向量并保留两份图收敛。

对 $1\le j<m$、$v,H^m v\in V$ 有
$$
                 \mathcal R_j(v)\ge \frac{jd}m\langle v,H^j v\rangle .
                                                                    \tag{2}
$$
置 $D=H^m$，$a=j/m$，$c_a$ 取使 $y^a=c_a\int_0^\infty x^{a-1} y/(x+y)dx$ 的正常数。在 $V$ 内有
$$
            H^jv=c_a\int_0^\infty x^{a-1}D(x+D)^{-1}v\,dx .
$$
在 $x\le1$ 处，$D(x+D)^{-1}$ 的 $V$ 算子范数为 $O(1+x^{-1/(2m)})$，用固定偶有理函数 $s^{2m}/(1+s^{2m})$ 和 $\sqrt H$ 参数缩放后的一次交换子即可。$a>1/(2m)$ 使其可积。在 $x\ge1$ 处对 $Dv\in V$ 用 $(x+D)^{-1}$，付 $O(1/x)$，故绝对收敛。设 $w=(x+D)^{-1}v$，则 $w,Dw\in V$，由 $L(Dw,Dw)$ 实，
$$
       \Re\{-i L(Dw,v)\}=x\mathcal R_m(w)
                      \ge d x\langle v,D(x+D)^{-2}v\rangle .
$$
代回积分，标量分部积分 $c_a\int_0^\infty x^a y/(x+y)^2dx=a y^a$ 给 (2)。

## 一份有界的能量乘子

令
$$
         A=H(1+H)^{-1},\qquad D_m=A^m.
$$
这里 $D_m$ 与上一节临时的 $D$ 不同。对任意 $f\in V$，令 $u=(1+H)^{-m}f$，有 $u,H^m u\in V$，$H^k u\in V$ 对 $0\le k\le m$ 同样成立。由 (1)–(2)，
$$
 \begin{aligned}
  \Re\{-i L(D_m f,f)\}
     &=\sum_{k=0}^{m-1}{m\choose k}\mathcal R_{m-k}(H^k u)\\
     &\ge d\sum_{k=0}^{m-1}{m\choose k}\frac{m-k}{m}
                       \langle u,H^{m+k}u\rangle
       =d\langle f,D_m(1+H)^{-1}f\rangle .
 \end{aligned}                                                     \tag{3}
$$
此处 (2) 用于 $v=H^k u$ 时，只先知道 $v,H^{m-k}v\in V$。为明确域，先给 $f$ 作一份 $F(\epsilon\sqrt H)$ 平滑，此时每个 $H^l u$ 都在 $V$，所以求和合法。撤去平滑后，左侧按 $V$ 收敛，最右侧乘子有界，得到 (3)。中间的高次能量读数只按谱形式使用。最后等式是二项式展开。

由 $D_m$ 的二重交换子有界，固定 $C_m<\infty$ 使
$$
         \Re\langle D_m f,Qf\rangle
             =\langle Rf,D_m Rf\rangle+
                   \tfrac12\langle f,[R,[R,D_m]]f\rangle
                              \ge-C_m\|f\|^2                     \tag{4}
$$
在 $f\in\operatorname{Dom}Q$ 上成立。这只用已有的有限传播，没有采用反向曲率上界。

## 加权的低振子谱

固定 $0<\lambda<d$，$P_\lambda=\mathbf1_{[0,\lambda]}(K)$，$\eta=P_\lambda\eta$。对 $0<s<1$ 及 $t\ge0$，取
$$
             f(t)=e^{s Q}e^{tK}\eta,\qquad g(t)=f'(t).
$$
由[指数权与加权配对](../copy/harmonic.md#得到指数权)，记 $N(s)=((1+s)/(1-s))^\lambda$，则
$$
 \begin{aligned}
        \|f(t)\|^2&\le N(s)e^{2\lambda t}\|\eta\|^2,\\
       H(v,f)+(1-s^2)\langle v,Qf\rangle-isL(v,f)
                                  &=\langle v,g\rangle\qquad(v\in V).
 \end{aligned}                                                      \tag{5}
$$
这两项不使用该文的曲率下界。$f,g\in V$，$Qf$ 存在，由稍大的固定 $s'<1$ 的指数权即得。

以 $D_m f$ 为 (5) 的第一槽，写 $X(t)=\langle f,D_m f\rangle$，用 (3)–(4) 得
$$
       \tfrac12 X'(t)\ge
           s d X(t) - C_m(1-s^2)N(s)e^{2\lambda t}\|\eta\|^2 .
$$
确实对 $y\ge0$，$y+s d/(1+y)\ge s d$，所以 $H(D_m f,f)$ 恰可支付 (3) 中的分母损失。取 $sd>\lambda$，乘 $e^{-2sdt}$ 并从零积至无穷。因 $X(t)\le\|f(t)\|^2$，上端项为零，故
$$
      \boxed{\quad
       \|A^{m/2} e^{sQ}\eta\|^2
         \le \frac{C_m(1-s^2)N(s)}{sd-\lambda}\|\eta\|^2
               \longrightarrow0\qquad(s\uparrow1).
      \quad}                                                       \tag{6}
$$

## 从高次局部方程降到零能

写 $f_*=e^Q\eta$，只在有限半径上读取。由 (5) 对 $B\ge2$ 取 $s=1-B^{-2}$，有
$$
                 \|\mathbf1_{\{R\le B\}} f_*\|\le C_\lambda B^\lambda\|\eta\|.
                                                                    \tag{7}
$$
对任何有界半径支撑的 $\psi\in\operatorname{Dom}H^m$，$H^m\psi$ 仍有同样的半径支撑，由余弦的二阶差作 $m$ 次幂再送步长到零。按 (6)，
$$
     \langle H^m\psi,f_*\rangle
       =\lim_{s\uparrow1}\langle(1+H)^m\psi,D_m e^{sQ}\eta\rangle=0 .
$$
这一步没有将 $m$ 限在由 $1/d$ 决定的范围。令
$$
                      a(t)=\langle\cos(t\sqrt H)\psi,f_*\rangle .
$$
经余弦作用后 $\psi$ 仍在 $H^m$ 域内，半径支撑最多增加 $|t|/2$。每个紧时间段可先把 $f_*$ 乘同一有界半径截断，再求 $2m$ 阶导数。刚才的局部方程给 $a^{(2m)}=0$。由 (7)，$|a(t)|\le C_\psi(1+|t|)^\lambda$，而 $\lambda<1$，故该多项式为常数。取二阶导数得 $\langle H\psi,f_*\rangle=0$。

由有界半径的光滑截断，$f_*$ 局部在 $\operatorname{Dom}\sqrt H$。用本页第一节的 $F(\epsilon\sqrt H)$ 逼近任一有界半径的形式测试，保留共同有界支撑，就有
$$
                    H(\psi,f_*)=0
$$
在全部这类测试上成立，允许测试触及零半径。还需把 (6) 换成一阶能量趋零，才能使用低谱上的等能量关系。令 $g=e^{-(1-s)Q}$，则 $e^{sQ}\eta=g f_*$。由[半径切开式 (4)](../copy/harmonic.md#半径截断的基本式)和刚得的零能方程，
$$
       H[g f_*]=\tfrac14\|g'(R)f_*\|^2
                 \le C(1-s)\|e^{(1+s)Q/2}\eta\|^2
                 \le C_\lambda(1-s)^{1-\lambda}\|\eta\|^2 .
$$
为核对使用无穷支撑的高斯，可先乘半径 $B$ 内为一、$2B$ 外为零的光滑截断。紧支撑时直接得到等号。由 (7)，对固定 $s<1$，截断差及其导数乘 $f_*$ 的二范数都趋零。对截断差再用同一等号，故左端按形式域收敛。

这样得到[局部零能到共形的证明](../copy/curvature.md#带高斯权的物理伸缩)所需的全部低谱输入，即指数权、有界半径上的零能方程及 $H[e^{sQ}\eta]\to0$。沿该证明的带权物理伸缩及[磁点的正振子检验](../copy/oscillator.md#结论)，得全阶磁共形。
