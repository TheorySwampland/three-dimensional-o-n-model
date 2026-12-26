# 在实际角重数上读取整锥模偏移的全部有界连续函数

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。用[全部标准类时方向](matrix.md)及[大频率的近等距](../weakform/timelike.md)的记号。为免混淆，整锥模偏移写作 $B_\infty$，在标准类时重数 $\mathcal W_s$ 上读取。外楔交正半径重数为 $\mathcal V$。其[闭形式算子笔](../atlas/pencil.md#结论)写作
$$
      \mathfrak a_z=z^2+zB_{\rm a}+C,\qquad
                   |B_{\rm a}[v]|\le2\|v\|\sqrt{C[v]} .
$$
$C$ 也表示对应的非负自伴算子，$\mathcal D=\operatorname{Dom}\sqrt C$。$B_{\rm a}$ 只用形式。记 $W_Y:\mathcal W_s\to\mathcal V$ 为[类时频窗 (1)](../weakform/timelike.md#结论)给出的收缩，$F_R=F(\sigma)$、$F_\infty=F(\sigma_\infty)$ 为光面和整锥的标准化形状读数。

## 结论

对 $Y\ge1$ 定义有界自伴算子
$$
           X_Y=(1+C/Y)^{-1/2} B_{\rm a}(1+C/Y)^{-1/2} .
$$
中间项用形式配对，$\|X_Y\|\le\sqrt Y$ 由上面的二次式得到。则对**全部标准类时方向** $w\in\mathcal W_s$ 及 $f\in C_b(\mathbb R)$，
$$
      \boxed{\quad
            \| f(X_Y)W_Yw-W_Y f(2B_\infty)w\|
                                    \longrightarrow0 .
                \quad}                                              \tag{1}
$$
与[形状的强交织](../weakform/timelike.md#光面形状和无穷远探测器)合用，任一固定有限个 $f(X_Y)$、$F_R$ 的有序乘积也成立，右侧相应换成 $f(2B_\infty)$、$F_\infty$ 的乘积。右侧这些算子交换，左侧不要求它们交换。没有对 $B_{\rm a}$ 假定自伴实现、算子核心或角能量图界。

特别取[磁一次的解析向量](../atlas/causal.md#有方向的嵌入) $u(z)$，令 $u_Y=u(iY)$。对 $F\in C(\Sigma)$ 有
$$
 \boxed{\begin{aligned}
   \lim_{Y\to\infty}\langle u_Y,F_R f(X_Y)u_Y\rangle
                        &=\int F(\sigma)f(2\lambda)\,d\rho(\sigma,\lambda),\\
   \lim_{Y\to\infty}\big\|(1+C/Y)^{-1/2} B_{\rm a}u_Y\big\|^2
                        &=4\int\lambda^2\,d\rho(\sigma,\lambda).
 \end{aligned}}                                                      \tag{2}
$$
第二式的左侧仍按形式与 Riesz 表示读取。这里 $\eta,\rho$ 是[外整锥的联合律](../atlas/spectrum.md)，$d\rho=e^{-\pi\lambda}d\eta$。式 (2) 不要求 $\eta(1)=1$，也不要求 $\eta$ 有矩。因 $\rho$ 有双向指数矩，右侧二阶矩总有限。

## 将反向测试推到大高度

记 $j_*=e^{i\pi\Delta}j_s$，$Z=cj_* e^{\pi B_\infty}$ 取自[角方向间的闭算子](matrix.md#角方向间的闭算子)。对 $w\in\operatorname{Dom}Z$，令 $v_w(z)$ 为[反向半径算子](matrix.md#全部标准方向的反向支撑)的下半平面乘子。则在 $\Im z<0$ 的每个紧子集上，连同各阶固定的 $z$ 导数，
$$
       v_w(Yz)=W_Y(-z)^{-iB_\infty}w+o(1).                         \tag{3}
$$
对 $-z$ 用上半平面支。右侧函数全纯有界，因幂的实模在参数 $\lambda$ 上为 $\exp(\lambda\arg(-z))$，由 $\|w\|+\|e^{\pi B_\infty}w\|$ 控制。

证明先在实边的负侧。对正紧段 $a\le t\le b$，由[实边 Gram (3)](matrix.md#两条平行线上精确的-gram)，
$$
              v_w(-Yt)=U(-Yt)w+O_{w,a}(e^{-\pi Ya}) .
$$
由[近等距 (1)](../weakform/timelike.md#结论)，在 $L^2([a,b])$ 上可将右侧换为 $W_Y t^{-iB_\infty}w+o(1)$。在正侧则
$$
              v_w(Yt)=U(Yt)Zw+O_{w,a}(e^{-\pi Ya}) .
$$
由两份楔实结构，$U(Yt)Zw=j_0 U(-Yt)cZw$，其中 $j_0$ 是正半径重数上的楔共轭。现在 $cZw=j_* e^{\pi B_\infty}w$ 在标准部分。用负侧的近等距和[两份共轭的渐近交织 (2)](../weakform/lens.md#结论)，右侧在 $L^2([a,b])$ 上等于
$$
     W_Y j_* t^{-iB_\infty} j_* e^{\pi B_\infty}w+o(1)
                   =W_Y t^{-iB_\infty} e^{\pi B_\infty}w+o(1).
$$
共轭的收敛在固定紧集的输入上一致，故可随 $t$ 连续变化。正负两侧正是 (3) 的边值。双方在整个下半平面有固定上界，故按 Poisson 公式，删去零附近和无穷尾后用边界的局部平均收敛，即得开半平面紧集上一致的 (3)。导数由 Cauchy 公式。

令 $\mathcal E=\operatorname{Dom}\exp(\pi|B_\infty|/2)$，对 $g\in\mathcal E$ 定义
$$
               R_Y g=v_{\,e^{-\pi B_\infty/2}g}(-iY) .
$$
这里 $R_Y$ 是重数向量的映射，与物理半径 $R$ 区分。由 (3) 在 $z=-i$ 的值和导数，
$$
 \begin{aligned}
        R_Yg-W_Yg&\to0,\\
        Y\partial_Y R_Yg+i W_Y B_\infty g&\to0,\\
        \|\partial_Y^2 R_Yg\|&=O_g(Y^{-2}).
 \end{aligned}                                                      \tag{4}
$$
求导时只对下半平面乘子的参数求导，在 Cauchy 公式中固定外面的 $Y$，未对 $W_Y$ 求导。

## 常数项只付次线性能量

设 $g\in\mathcal E$，写 $r_Y=R_Yg$，$m(Y)=\|r_Y\|^2$，$\nu=1-d$，$D_Y=(Y-1)^2-\nu^2$。由[反向虚移 (4)](bessel.md#局部交织与反向虚移)，$Y>2$ 时对任意 $a\in\mathcal D$ 有
$$
       -i(Y-1)B_{\rm a}(a,r_Y)+C(a,r_Y)
          =D_Y\langle a,r_Y-r_{Y-2}\rangle+\nu^2\langle a,r_Y\rangle .
                                                                    \tag{5}
$$
由 (4)，
$$
     Y(r_Y-r_{Y-2})=-2iW_Y B_\infty g+o(1),\qquad
                 m(Y)\to\|g\|^2,\qquad Ym'(Y)\to0 .
$$
最后一步用 $W_Y$ 渐近等距以及 $\langle g,B_\infty g\rangle$ 为实。取 (5) 第一槽为 $r_Y$，取实部给
$$
    C[r_Y]=\nu^2 m(Y)+
           \tfrac12D_Y\big(m(Y)-m(Y-2)+\|r_Y-r_{Y-2}\|^2\big)
                   =o(Y).                                         \tag{6}
$$
还得到精确的一阶积分式
$$
   \lim_{Y\to\infty}Y\left(m(Y)-\|g\|^2+
                              \int_Y^\infty\frac{C[r_t]}{D_t}dt\right)
                      =\nu^2\|g\|^2+2\|B_\infty g\|^2 .
                                                                    \tag{7}
$$
确实将 (6) 除以 $D_Y$ 积分，移位差只剩末端 $\|g\|^2$ 减 $\tfrac12\int_{Y-2}^Y m(t)dt$，后者与 $m(Y)$ 只差 $o(1/Y)$。另两项逐一用 $D_t\sim t^2$、$t^2\|r_t-r_{t-2}\|^2\to4\|B_\infty g\|^2$ 即得。

## 将形式关系变成范数关系

在 (5) 中取 $a=(1+C/Y)^{-1/2}b$，$\|b\|\le1$。有 $\|a\|\le1$，$C[a]\le Y$。所以
$$
               |C(a,r_Y)|/Y\le\sqrt{C[r_Y]/Y}=o(1)
$$
对整球一致。由 (4)–(5) 及除以 $-i(Y-1)$，即有
$$
   \left\|(1+C/Y)^{-1/2} B_{\rm a} r_Y
                 -2(1+C/Y)^{-1/2} W_Y B_\infty g\right\|\to0 .      \tag{8}
$$
对每个 $g\in\mathcal E$，由 (6) 及谱演算，
$$
        \|(1+C/Y)^{1/2}r_Y-r_Y\|\le\sqrt{C[r_Y]/Y}\to0 .
$$
结合 (4)，得 $(1+C/Y)^{-1/2}W_Yg-W_Yg\to0$；按收缩性和 $\mathcal E$ 稠密，这句话适用于任意 $g\in\mathcal W_s$。于是对于 $\omega_Y=(1+C/Y)^{1/2}r_Y$，
$$
        \|\omega_Y-W_Yg\|\to0,\qquad
                     \|X_Y\omega_Y-2W_Y B_\infty g\|\to0 .        \tag{9}
$$
取 $g$ 在 $B_\infty$ 的有界谱带，将第二式减去 $\pm i$ 乘第一式，左乘 $(X_Y\mp i)^{-1}$。得 (1) 对两个预解函数成立，先在 $w=(2B_\infty\mp i)g$ 上，再由稠密性对所有 $w$。有界乘积和一致逼近给 $C_0(\mathbb R)$ 的全部函数。推广到有界连续函数时，取 $0\le\chi\le1$ 紧支连续，在 $w$ 的 $2B_\infty$ 谱中取 $\|(1-\chi(2B_\infty))w\|$ 任意小。已证的交织及 $W_Y$ 渐近等距使 $\|(1-\chi(X_Y))W_Yw\|$ 的上极限同样小。于是 (1) 对 $f\chi$ 的结论传给 $f$。

## 回到磁方向

令 $e$ 为一次质量方向，取
$$
                  g_0=e^{-\pi B_\infty/2}se\in\mathcal E .
$$
确实 $\int e^{-2\pi\lambda}\,d\eta=h=\eta(1)$。有 $\|g_0\|^2=\rho(1)$，且由[两份方向的配对 (4)](matrix.md#两条平行线上精确的-gram)，
$$
                \langle u_Y,R_Yg_0\rangle
                          =\langle e,e^{-\pi B_\infty}se\rangle
                          =\rho(1) .
$$
两边向量的平方范数都趋于 $\rho(1)$，第一份用[贴边联合律](../atlas/spectrum.md#结论)，第二份用 (4)。故 $u_Y-W_Yg_0\to0$，按 (1) 及形状交织得到 (2) 第一行，包含 $h=0$ 情形。

为取得未截断的第二行，还须直接读出正向虚移。事实上[贴边核](../atlas/spectrum.md#结论)给每个实 $t>0$，
$$
           \|u(iYt)-W_Y t^{-iB_\infty}g_0\|\to0 .
$$
也可从上段把 $Y$ 换成 $Yt$，再用 $W_{Yt}g_0-W_Yt^{-iB_\infty}g_0\to0$，这里后项表示 $W_Y$ 作用于 $t^{-iB_\infty}g_0$。两项在 $t$ 的右半平面局部一致有界。由 Cauchy 公式或先在实轴作差分再用一致二阶导数界，
$$
        Y(u_{Y+2}-u_Y)=-2iW_Y B_\infty g_0+o(1).
$$
用[正向质量方程 (2)](../atlas/pencil.md#结论)，
$$
 i(Y+1)B_{\rm a}(a,u_Y)+C(a,u_Y)
   =((Y+1)^2-\nu^2)\langle a,u_Y-u_{Y+2}\rangle
                                        +\nu^2\langle a,u_Y\rangle .
$$
先取 $a=u_Y$ 的实部得 $C[u_Y]=o(Y)$。再如 (8) 取 $a=(1+C/Y)^{-1/2}b$，得到
$$
          \big\|(1+C/Y)^{-1/2} B_{\rm a} u_Y
                                   -2 W_Y B_\infty g_0\big\|\to0 .
$$
这给出 (2) 第二行。

## 一片形状上的谱后果

若 $\eta(1)=1$ 且不共形，则 $\rho$ 在某个不含零的有界开区间有正质量。由[圆周形状的条件一阶矩](../weakform/circle.md#休止系中的条件角平均)，对任意非空开区间 $I\subset\mathbb R$，此段偏移有正质量同时带有 $\sigma(I)>0$ 的形状。更具体地，若 $k\ge0$ 连续、紧支于 $I$ 且非零，$f\ge0$ 有界连续，则
$$
    \lim_{Y\to\infty}\langle u_Y,\sigma(k) f(X_Y)u_Y\rangle
         =\left(\int\frac{2 k(z)}{\pi(1+z^2)^2}\,dz\right)
                                     \int f(2\lambda)d\rho .
$$
因而只要在某一个这样的窗口上，所有支在非零偏移区间的极限读数均为零，就在 $\eta(1)=1$ 下得到全阶磁共形。此额外条件只用于排除退化份额，(1)–(2) 及窗口等式均不需要它。本页尚未证明相应的谱消失或标准占满。
