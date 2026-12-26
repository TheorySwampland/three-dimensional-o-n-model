# 从粗格平面波控制连续四阶核

**研究推导，待复核。** 沿用[四阶系数](coefficient.md)的 GG 参数和连续聚点，$Y=J/c_e$，$e=e^{-\ell}/\sqrt d$，$\kappa,d$ 固定。这里所有电荷幂均按 $e$ 表示，$\ell$ 只以对数尺度出现。写 $F$ 为 $Y$ 在动量和零上的[连续四阶截断核](quartic.md#守恒与四动量)。对向量方向 $a$，写 $a_T$ 为对相应动量的横向投影，零动量处取零。

## 结论

在所有实动量及复测试方向上有
$$
\boxed{\quad
|F(p_1,a_1;\ldots;p_4,a_4)|
\le C e^2\prod_{j=1}^4
\big[|a_{j,T}|\min(|p_j|,1)(1+|p_j|)^5\big].
\quad} \tag{1}
$$
所以 $e^{-2}$ 倍的 $Y$ 四阶截断量在全体 Schwartz 测试上一致有界。这里的 $e^{-2}$ 为电荷负二次幂。又对任意固定实光滑紧支或 Schwartz 测试 $h$，$L\ge1$，
$$
\boxed{\quad
L^3 \kappa_4\!\left(\frac{J(h(\cdot/L))}{\sqrt{\chi L}}\right)
=e^2\left[
\left(\frac{3}{2\kappa}+O(e(1+\ell)^K)\right)
\int|\operatorname{curl}h|^4
+O_h\!\left(\frac{(1+\ell)^2}{L^2}\right)
\right].
\quad} \tag{2}
$$
这把[直接 Taylor 余项](coefficient.md#结论)看见主项的充分条件放宽到 $L/(1+\ell)\to\infty$。常数对各聚点一致。没有用固定间距的样本对一般连续测试作有误差率的解析反演。

## 每单位体积的半范数

记四阶截断量为 $T$，多线性延至复方向。定义
$$
N(f)=T(f,\bar f,f,\bar f)^{1/4}.
$$
由[双副本半正性](duplicate.md#四阶张量及连续极限)，在两对 $(f,g)$、$(h,k)$ 上用 Cauchy–Schwarz，再对 $(f,\bar f)$、$(g,\bar g)$ 等用一次，得
$$
|T(f,g,h,k)|\le N(f)N(g)N(h)N(k).
$$
所以 $N$ 为半范数。对有界测试 $f$，用立方体 $Q_R=[-R,R]^3$，令
$$
n(f)=\limsup_{R\to\infty}|Q_R|^{-1/4}N(f\mathbf1_{Q_R}).
$$
它也是半范数，并且 $n(f)\le C\|f\|_\infty$。事实上把四槽分成单位盒后，[指数聚簇](infrared.md#块上截断核与局部消去)使固定首盒的其余三盒绝对和有界。若一槽支在固定宽度的边界带，只有 $O(R^2)$ 个首盒。故取固定平移不改变 $n$。在单个平面波 $E_{p,a}(x)=a e^{ip\cdot x}$ 上，定义中上极限是极限，且
$$
n(E_{p,a})^4=F(p,a;-p,\bar a;p,a;-p,\bar a).
$$
可在首槽的盒分片后撤去其余槽距离边界越来越远时的截断，或用[平面波读数](quartic.md#定阶的两次不等式)的同一证明。四个方向不同而动量和为零时同理，故
$$
|F(p_1,a_1;\ldots;p_4,a_4)|\le\prod_j n(E_{p_j,a_j}).
\tag{3}
$$

## 取单个谐波

固定 $(0,1)$ 面的[帐篷测试](axis.md#有限个面上的下界) $h_z$，仅有 $e_2$ 分量。给定 $p\in\mathbb R^3$，令
$$
U_p(x)=\sum_{z\in\mathbb Z^3} e^{idp\cdot z} h_z(x).
$$
重叠数一致有界。$n(U_p)^4$ 等于 $d^{-3}$ 乘粗四阶核在准动量 $(dp,-dp,dp,-dp)$ 的值。确实，展开四个测试时可先舍掉在大盒边界处截断的窗，中心数与体积之比趋于 $d^{-3}$。按第一窗为原点平移，三组相对位置绝对可和。

由[粗面四点的展开](classical.md#对真实聚点的推论)，粗核按相对位置的绝对和为 $O(e^2)$。证明同[系数估计 (3)](coefficient.md#粗格动量)，截在 $C_0\ell$，最外层由一致隙与径向交换核的指数衰减给出。任意固定阶位置权也有同一结论。特别地
$$
n(U_p)\le C\sqrt e,\qquad
n(U_{s e_0})\le C\sqrt e\,|s|\quad (|ds|\le1).
\tag{4}
$$
后一式用[倒格像公式](coefficient.md#倒格像不改首项)得轴向四阶核在零处至少四次消失，再用四次位置权。这里 $\sqrt e$ 是电荷的平方根。

函数 $e^{-ip\cdot x}U_p(x)$ 具有周期 $d\mathbb Z^3$，以下只取其常数 Fourier 系数。将 $e^{-ip\cdot t}U_p(x+t)$ 在 $t\in[0,d]^3$ 上取平均，得
$$
d^{-3/2}\Phi(dp)e^{ip\cdot x}e_2,\qquad
|\Phi(v)|=
|\operatorname{sinc}(v_0/2)|^2
|\operatorname{sinc}(v_1/2)|^2
|\operatorname{sinc}(v_2/2)|.
$$
对大盒内的 $N$ 先用积分三角不等式。盒边界上的 $O(R^2)$ 界对这些平移一致，积分中的读数在截断后关于平移在 $L^2$ 连续。除以体积的四次方根送极限，即得
$$
d^{-3/2}|\Phi(dp)|\,n(E_{p,e_2})\le n(U_p).
\tag{5}
$$
这一步保留其它谐波的可能相关性，未把截断四点看成独立频率之和。

在 $0<d|p|\le1$ 时，先取 $p=|p|e_0$，由 (4)–(5) 得 $C\sqrt e |p|$ 的单位横向界。用[全旋转](../diagonal/rotation.md#结论)送到任意实横向单位向量。一般复横向再取实部和虚部。其他动量需要避开 $\Phi$ 的零点。给定 $r=d|p|\ge1$，可选单位向量 $\omega$ 使
$$
|\omega_2|\le 3/4,\qquad
|\sin(r\omega_j/2)|\ge c_*\quad(j=0,1,2)
$$
其中 $c_*>0$ 绝对固定。事实上均匀球面的每个坐标在 $[-1,1]$ 均匀，每个正弦条件的失败概率至多 $C c_*(1+1/r)$。取 $c_*$ 小后用并集界即可。因此 $|\Phi(r\omega)|\ge c(1+r)^{-5}$，且 $e_2$ 对 $\omega$ 的横向投影长度有正下界。对波矢 $|p|\omega$ 用 (5)，再用守恒及旋转即可。代回 (3) 得 (1)，中间固定大小的动量区间可由依赖 $d$ 的常数吸收。

## 小动量余项

给定四个实单位方向和四个动量 $v_i$，$\sum v_i=0,\ \max_i|v_i|=1$。令
$$
f(z)=z^{-4} F(z v_1,a_1;\ldots;z v_4,a_4).
$$
由[分片解析性](quartic.md#守恒与四动量)及共同隙，$f$ 在某个共同闭圆盘 $|z|\le r_0$ 的邻域全纯，原点奇性可去，且在圆盘上有一致常数上界。由 (1)，实直径上界可换成 $C e^2$。对上下半圆盘分别用两常数定理。圆弧在 $|z|\le r_0/2$ 的调和测度至多 $C|\operatorname{Im}z|$，可由弧上取一、直径上取零的有界调和函数在内直径奇反射后的梯度界得到。于是
$$
|f(z)|\le C e^2\exp(C(1+\ell)|\operatorname{Im}z|),\qquad |z|\le r_0/2.
$$
在 $c/(1+\ell)$ 的圆盘用 Cauchy 估计，并用反演使 $f$ 为偶，得 $|f(t)-f(0)|\le C e^2(1+\ell)^2 t^2$ 于其半径一半内。对于实 $t$ 直至 $r_0$，由 (1) 同一界仍成立。更大实动量用 (1) 再付 $(1+|t|)^{20}$ 即可。

代入[连续 Fourier 积分](quartic.md#守恒与四动量)，对 $h(\cdot/L)$ 换元后，用 $\widehat h$ 的快速衰减吸收固定次幂的动量权。再由[单位换算及系数 (1)](coefficient.md#结论)即得 (2)。
