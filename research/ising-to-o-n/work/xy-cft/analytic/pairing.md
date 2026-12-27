# 实际柱坐标中的正内积和全部方向的一阶对称误差

**研究推导，待复核。** 用[移动磁表的平移式](magjet.md)及[全部柱方向的识别](frame.md)。沿用无非磁三次正底及任意磁三次秩，$f_s(y)=u_s+\sum_{k\ge1}\Phi_{s,k}(y)$ 是[真实柱的一步漂移](whitney.md)。原格的 $w(s)=H_\nu(s)+e^{-s^\beta}$ 如前。以下全部估计均在一个固定检测柱坐标系中。

## 磁表给出正内积

存在磁表上实解析的对称矩阵 $\mathcal G$，在 $Z(Q)$ 为单位阵，邻域中正定，并在真实输入上满足
$$
 \boxed{\qquad
             D(Z_s)^{\mathsf T}\mathcal G(Z_s)
                         -\mathcal G(Z_s)D(Z_s)=O(w(s)).
       \qquad}                                                       \tag{1}
$$
这里 $D$ 是[磁表上的同一份根](point.md#全纯读数)。只对实际输入使用 (1)。

具体用[两臂的实配对](../mobility/metric.md#正内积及速度)中的同一 $r_0$，仍可先缩小固定倍以容纳全部端点模板。把[双端读数 $U_{nm}(r_0,r_0)$](../mobility/ward.md#双端和两个内端的读数)按每个臂的内部 $n-1,m-1$ 枚标记作为整张带标记图读取，最内模板的真腿按固定小比例 $\tau$ 取半径，引入 $\tau^{-h}$ 还原单位。空模板和常数项按原规则。记所得为 $U_{nm}(Z)$。沿[双代入 (6)](../mobility/cancel.md#在一条内臂上消去)定义
$$
 \begin{aligned}
     E(Z)&=B^{3+D(Z)},\\
     H(Z)&=\sum_{n,m\ge1}
         (E^n)^{\mathsf T} w(Z)^{\mathsf T} U_{nm}(Z) w(Z) E^m,\\
       \mathcal G(Z)&=\frac{H(Z)+H(Z)^{\mathsf T}}{2(L_0 r_0)^6}.
 \end{aligned}                                                       \tag{2}
$$
$w(Z)$ 在此为[解析制备矩阵 (4)](point.md#全纯读数)。两个臂在共同的中央位置相距一；最内模板的固定腿数及两条链给复杂度 $O(1+n+m)$。因此对充分小固定 $\eta>0$，$U_{nm}$ 在 $X_\eta$ 小邻域的上盖为 $C B^{-(3+4\delta)(n+m)} e^{C\eta(n+m)}$。因 $\|E\|\le B^{3+\delta}$，(2) 正常收敛并全纯，对实输入为实。

对真正的 $Z_s$，(2) 与[原格双代入](../mobility/metric.md#两臂的相反运动)相差 $O(w(s))$。确实仅对打开的固定数目端点补单位，内部的消元矩阵及切口都不换。用[整条新臂的比较 (5)–(6)](point.md#全纯读数)，每个 $U_{nm}$ 的改动至多
$$
       C(1+n+m)^C e^{C\nu(n+m)} w(s)
                             B^{-(3+6\delta)(n+m)}
$$
加去格差及真截断的小量。取固定 $\nu$ 充分小后仍可求和。两端矩阵及矩阵幂的变化由该页 (5) 只多一个 $1+n+m$ 因子。超出实际截断的其余项直接用几何尾和 $M(s)/\log(e/w(s))\to\infty$。由[实际正配对 (1)](../mobility/metric.md#结论)及 $D(Z_s)-D_*(s)=O(w(s))$ 给 (1)。在 $Q$ 处用该页的双留数或直接取极限，$\mathcal G(Z(Q))=1$。式 (2) 未使用原格正配对本身作为磁表的精确函数。

## 传给字母柱

用 $P$ 为[固定可逆图行](frame.md)。对 $y$ 取形式式
$$
 \begin{aligned}
     B_s(y)&=(P\mathcal R_T(\mathcal Z^s(y)))^{-1}
                                      P\,\partial_y \mathcal Z^s_T(y),\\
     g_s(y)&=B_s(y)^{\mathsf T}\mathcal G(\mathcal Z^s(y)) B_s(y),\\
     \alpha_s(y)&=g_s(y) f_s(y).
 \end{aligned}                                                       \tag{3}
$$
其中 $B_s(0)$ 正是前页的 $B_s$。设 $A_s=\partial_y f_s(0)=\Phi_{s,1}$，$g_s=g_s(0)$。则
$$
 \boxed{\begin{aligned}
        c\,1&\le g_s\le C\,1,\\
        |g_s A_s-A_s^{\mathsf T}g_s|
                   +|d_y\alpha_s(0)| &\le C w(s).
 \end{aligned}}                                                       \tag{4}
$$
$d_y$ 把列按通常欧氏坐标识作一形式后取外微分。式 (3) 各个系数一致有界，并满足[全阶平移公式 (1)](magjet.md#定义与结论)。具体任取 $l\ge k$ 和 $N$，把这里任一形式式写作 $R_s$，有
$$
      [R_t]_k=[R_s^{[l]}(\Delta x+y)]_k
                     +O_{l,k,N}(|\Delta x|^{l+1-k}+W^N).
                                                                    \tag{5}
$$
这里和 (3) 一样，允许每个式子多做任意预定有限次微分。

(4) 的正定来自 (1) 及[共同换基](frame.md#结论)。在该处的第二行对 $e^{-\ell D}$ 用 (1) 逐幂拆开，实矩阵指数的反对称误差仍为 $O(w(s))$。两端乘 $B_s^{\mathsf T}$ 和 $B_s$，便给 $g_s(1+A_s)$ 同阶反对称误差。 $g_s$ 对称，去掉它，余下即 (4) 第一项。求外微分的附加项只多 $\partial_y g_s(0)$ 乘 $u_s$，真实 $|u_s|\le Cw(s)$。式 (5) 由磁表和[一步漂移的各阶式](whitney.md#结论)直接复合。对正参数的表权预留固定层差，$P$ 后的有限矩阵均为有共同解析邻域的有界映射。一次形式微分在原公式只需提高一次 $l,k$，乘积用有限 Leibniz 公式。对解析复合亦可先对输入取到 $l$ 次，按 $\Delta x$ 和 $y$ 在同一固定小复盘作有限阶展开，余下含 $l+1-k$ 次的 $\Delta x$。共同零次变化满足 $O(|\Delta x|+W^N)$，对其余项只需按需要提高端点余量。因此同一 $g_s$ 对任意两次访问有
$$
                      |g_t-g_s|\le C_N(|\Delta x|+W^N).
$$
特别在 $s+\ell$ 与 $s$ 之间变化为 $O(w(s))$。这一结论只在实际点上给出对称误差。没有对 $\operatorname{skew}(g_s(y)\partial_y f_s(y))$ 在任意小开球逐值给出相同控制。
