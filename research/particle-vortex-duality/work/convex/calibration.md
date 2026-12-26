# 散度极小场的共同梯度与差分

**研究定理，推导待复核。** 原 GG 连续极限，固定任意实质量增量 $t$，写 $G=G(t,\cdot)$、$A=A(t,\cdot)$，$c_e=e/(2\pi)$。由[物理压强](constant.md#结论)、[旋转](../current/large.md#结论)及[双副本式](../insertion/burden.md#同时的曲线聚点)，
$$
 \begin{gathered}
         A(v)=a(|v|),\quad G(H)=g(|H|),\quad G=A^*,\\
   \frac{|v|^2}{2c_e^2}\le A(v)\le D(|v|+|v|^2),\qquad
                  A(2v)\le4A(v).
 \end{gathered}                                                     \tag{1}
$$
$a,g$ 在非负半轴凸且不减，$a$ 严格递增。给定散度 $f$，只要求存在 $v_*\in L^2(\mathbb R^3;\mathbb R^3)$ 使 $\operatorname{div}v_*=f$ 且 $\int A(v_*)<\infty$。这包含[中性面积增长数据](../current/transport.md#结论)。所有积分未注明区域时均在全空间。定义
$$
                 D_t(f)=\min_{\operatorname{div}v=f}\int A(v) .
$$
由 (1) 和凸积分的弱下半连续性，极小值达到。

## 共同校准

存在 $p\in W^{1,2}_{\rm loc}(\mathbb R^3)$，令 $H=\nabla p$，有
$$
        \boxed{\quad
          H\in\partial A(v),\qquad v\in\partial G(H)
                           \quad\text{几乎处处}
              \quad}                                               \tag{2}
$$
对每个极小场 $v$ 成立。任一这样的 $H$ 都满足
$$
    |H|\le C_D(1+|v|),\qquad |v|\le 2 c_e^2 |H|,\qquad
             G(H)\le 2A(v),\qquad H\cdot v\le3A(v).                \tag{3}
$$
反向，满足 (2) 的可行有限费用场必为极小场。

固定一份极小场 $v$，在任一有界球 $\Omega$ 内取 $L^2$ 扰动 $u$。泛函
$$
               \mathcal F(u)=\int_\Omega [A(v+u)-A(v)]
$$
有限连续，沿紧支于球的光滑无散子空间在零点极小。其在零的右方向导数为连续次线性函数。在上述子空间取零泛函，用 Hahn–Banach 延拓到全空间使受该方向导数上界控制，记其 $L^2$ 代表为 $H_\Omega$。于是 $\int H_\Omega\cdot u\le\mathcal F(u)$。取有理向量乘任意可测集指标得逐点支撑条件。它与全部紧支旋度正交，故无旋。

由支撑条件沿 $H_\Omega$ 的方向试步长 $1+|v|$，用 (1) 得 (3) 的第一界。沿 $v$ 试零及 $2v$ 得
$$
       A(v)\le H_\Omega\cdot v\le A(2v)-A(v)\le3A(v),
$$
于是其余各界也成立。逐球弱紧，取对角极限得到共同的局部 $L^2$ 闭形式 $H$，每个固定球的支撑不等式传递。其全局原函数可将 $H$ 光滑化后取原函数，扣除单位球均值，逐球用 Poincaré 及弱紧取得。注意 $\int G(H)<\infty$，没有先用 $H\in L^2$。

## 无穷远的分部积分

设 $\operatorname{div}w=0$ 且 $\int A(w)<\infty$，又 $H=\nabla p$ 局部平方可积且 $\int G(H)<\infty$。则
$$
                  \int w\cdot H=0 .                               \tag{4}
$$
乘积绝对可积由 $|w||H|\le A(w)+G(H)$。取 $\chi_R$ 在 $B_R$ 为一，在 $B_{2R}$ 外为零，$|\nabla\chi_R|\le C/R$。用 $\chi_R(p-d_R)$ 测试无散式，$d_R$ 取为环带 $E_R=\{R<|x|<2R\}$ 上的均值。由局部平方可积性这一步可用光滑逼近。

写 $E_R'=\{R/2<|x|<4R\}$。对某个绝对常数 $C$，
$$
         \int_{E_R} g\left(\frac{|p-d_R|}{CR}\right)
                              \le C\int_{E_R'}G(H).               \tag{5}
$$
先在半径与 $R$ 可比的一枚球内用其球均值。两点差除直径受线段上 $|H|$ 的平均控制，Jensen 后对两点平均。线段参数在前半时以第一端点作变量，后半以第二端点作变量，Jacobi 因子的倒数至多八。可先取内部光滑化，由凸性和 Fatou 得原式。用固定有限个这样的球在 $E_R'$ 内覆盖 $\overline E_R$，连接的相邻球重叠体积不少于 $cR^3$。在重叠处平均可按同一界控制球均值差，再沿球链求和，用凸性把球数吸入 (5) 中的 $C$。这样可先用一枚参考球的均值，再平均一次取 $d_R$。估计不要求 $g$ 在零附近满足倍增条件。由 (5) 和 Fenchel，
$$
      \frac1R\int_{E_R}|w||p-d_R|
                  \le C\int_{E_R'}[A(w)+G(H)]\ \longrightarrow0 .
$$
这就证明 (4)。

对另一份有限费用场 $\tilde v$，有 $A(\tilde v-v)\le2A(\tilde v)+2A(v)$，由凸性及 (1) 即得。若两者有相同散度，用 (4) 于其差，支撑不等式给极小性。若费用相同，则非负的支撑余量积分为零，故 $H\in\partial A(\tilde v)$ 几乎处处。这给出共同性和反向。

## 共同差分

写 $\delta_z u(x)=u(x+z)-u(x)$，$v,H$ 满足 (2)，
$$
       M_z(x)=\delta_z v(x)\cdot\delta_z H(x)\ge0 .
$$
若 $f\in L^2$ 紧支，则
$$
       \int M_z=-\int\delta_z f\,\delta_z p .                       \tag{6}
$$
用 $\chi_R\delta_z p$ 测试差分散度式。左端可积由各平移对的 Fenchel 界。边缘项用
$$
 |\delta_z p(x)|\le |z|\int_0^1 |H(x+\theta z)|\,d\theta
$$
和同一 Fenchel 界，积分后至多 $C |z| R^{-1}\int[A(v)+G(H)]$，故趋零。于是
$$
       \boxed{\quad
              \int M_z\le C_f |z|^2,\qquad |z|\le1 ,
              \quad}                                               \tag{7}
$$
在以下任一情形成立。

* $f\in W^{1,2}$ 紧支。取包含支撑及两单位余地的球 $B$，由 (6) 可取 $C_f=\|\nabla f\|_2\|H\|_{L^2(B)}$。
* [右侧零质量原子](../guard/equality.md#结论) $w_{t+}>0$，$f\in L^2$ 紧支。记 $\sigma_0=c_e^2 w_{t+}$。$G$ 具有强凸常数 $\sigma_0$，故 $H\in L^2$ 且 $M_z\ge\sigma_0|\delta_z H|^2$。把 (6) 右侧的 $\delta_z$ 移到 $\delta_z p$ 上，得上界 $|z|\|f\|_2\|\delta_z H\|_2$，可取 $C_f=\sigma_0^{-1}\|f\|_2^2$。
* $f\in L^2$ 紧支且为有界变差函数，另知某一极小场在支撑邻域局部有界。此时 (3) 给同一邻域的 $H$ 局部有界，(6) 用 $\|\delta_z f\|_1\le|z|\,|Df|(\mathbb R^3)$ 即得小截距估计，余下截距用可积上界。

在第二种情形即使 $f$ 不紧支，只要 $f\in L^2$ 且有有限费用可行场，仍有 (7)。这是因为此时 $\delta_z p\in L^2$，可直接在全空间配对。也可用 $L^2$ 中无散场和梯度的正交性。此时对偶梯度唯一，且 $\|\nabla H\|_2\le\sigma_0^{-1}\|f\|_2$。为保留最后这个常数，对三条坐标先用差商得到 $H\in\dot H^1$，再将三个 (6) 除以步长平方求和并取极限，右侧为 $\int f\Delta p$，左侧下极限不小于 $\sigma_0\|\nabla H\|_2^2$，而 $\|\Delta p\|_2=\|\nabla H\|_2$。
