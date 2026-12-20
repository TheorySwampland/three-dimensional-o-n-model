# 反射空间的荷一投影与荷二二点和的对数下界

在三维最近邻零场铁磁 XY 模型取全空间自由态，沿用[逐腿反射](pointmirror.md)的记号。令 $z_x=e^{\mathrm i\theta_x}$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle,\quad
 g(r)=G(re_1),\quad k(r)=K(re_1),\quad
 Y_L=\sum_{|x|_\infty\le L} K(x).
$$
记 $G_u=G(u)$，下文未标注的距离用最大范数。先固定全部格点位置取有限自由盒的热力学极限，再让距离增大。

## 结论

定义普通二点函数的二进壳读数
$$
 w_j=2^{3j}g(2^j)^2,\qquad B_j=\sum_{i=0}^j w_i,\qquad
 D_L=\max_{0\le j\le\lfloor\log_2 L\rfloor} B_j/w_j .
$$
这里 $B_j$ 与半径 $2^j$ 内的普通平方泡图差固定倍数。上界按二进壳和 $G(x)\le g(|x|_\infty)$ 求和，下界在互不相交的一范数环带上用 $G(x)\ge g(|x|_1)$ 求和。

在 $\beta=\beta_\chi$，对每个整数 $L\ge2$，
$$
 \boxed{\qquad D_L^3 Y_L\ \ge\ c\log(2+L).\qquad}                      \tag{1}
$$
特别地，若有某个 $p<3/2$ 及 $c_0>0$ 使
$$
 g(n)\ge c_0(m/n)^p g(m)\qquad(1\le m\le n),                         \tag{2}
$$
则 $D_L$ 有界，故 $Y_L\ge c'\log(2+L)$。这对 $g(n)\asymp n^{-s}$、$1\le s<3/2$ 适用，不要求荷二指数存在。此时轴向荷二二点不可能是 $o(n^{-3})$。确实，若 $k(n)=o(n^{-3})$，由 $K(x)\le k(|x|_\infty)$ 将有 $Y_L=o(\log L)$。对一般普通二点，(1) 的 $c$ 只依赖固定临界模型。使用 (2) 时 $c'$ 还可依赖 $p,c_0$。

证明要点是把一对相距 $r$ 的荷二与负荷一插入，在所有 $n\gg r$ 的反射空间中投到单自旋。投影外的平方范数只付 $k(n)$，且恰好消去一个通常只按绝对值控制的混合三点平方。这样可在同一基准轴上比较不同距离的投影系数。

## 任意温度的投影余项

此节固定 $\beta>0$，取 $u\ne0$，$r=|u|_\infty$。对整数 $n\ge5r$，在 $t_1=n/2$ 反射，记反射为 $\vartheta_n$，内积为
$$
 (F,H)_n=\langle F\,\overline{\vartheta_n H}\rangle.
$$
两函数均支撑在 $t_1\le n/2$。置 $W=z_0^2\bar z_u$，
$$
 h_n=\frac{(W,z_0)_n}{g(n)}=\frac{H_{u,ne_1}(0)}{g(n)} .
$$
则
$$
 \boxed{\quad 0\le\|W-h_n z_0\|_n^2
 \le\frac{k(n)}{g(n)}\big(g(n)g(n-2u_1)+G_u^2\big)
 \le 2 G_u^2\frac{k(n)}{g(n)} .\quad}                               \tag{3}
$$

事实上取 $x=0,\ y=ne_1,\ j=u,\ i=\vartheta_n u$，$U=x-y,\ A=i-j$。由[反向六点交换 (7)](pointmirror.md)，
$$
 g(n)\|W\|_n^2
 \le k(n)C(U+A)+H_{yj}(x)H_{xi}(y)
 =k(n)C(U+A)+g(n)^2 h_n^2.
$$
这里 $C(P)=\langle z^P\rangle$，点名代表单位正荷。最后等号用镜面对称。减去投影平方后，复 Wick 上界给 $C(U+A)\le g(n)g(n-2u_1)+G_u^2$。再用 $n-2u_1\ge 3r\ge |u|_1$ 和轴向单调性，得 (3)。此处的反射正性对整数及半整数面都成立。

对 $y_1\ge n/2$，将右侧单自旋也扣去投影，即在左侧用
$z_{\vartheta_n y}-[G_y/g(n)]z_0$ 检验，得到
$$
 \left|H_{u,y}(0)-h_n G_y\right|
 \le \sqrt2\,G_u
 \sqrt{\frac{k(n)}{g(n)}
        \left(g(2y_1-n)-\frac{G_y^2}{g(n)}\right)} .                \tag{4}
$$
取 $y=me_1,\ m\ge n$，给出两距离比较
$$
 \boxed{\quad
 |h_m-h_n|\le \sqrt2\,G_u\frac{\sqrt{k(n)}}{g(n)}
 \left(\frac{g(n)g(2m-n)}{g(m)^2}-1\right)^{1/2}.
 \quad}                                                              \tag{5}
$$
例如 $g$ 在 $[n,2m-n]$ 上为纯指数时右端为零。以下只用 $m=2n$ 及较粗的
$$
 |h_{2n}-h_n|\le \sqrt2\,G_u\sqrt{k(n)}/g(2n).                         \tag{6}
$$

## 对每个端点附近的壳求和

取二进半径 $R=2^J$，$J\ge6$，先要求
$$
 g(R/32)\le C_0 g(R).                                                 \tag{7}
$$
令 $a=0,\ b=Re_1$。在 $1\le |x-a|_\infty=r\le R/32$ 上取 $u=a-x,\ y=b-x$，则 $y_1\ge31R/32$。按 $2^j\le r<2^{j+1}$ 分壳。起始反射距离 $n_0=2^{j+4}$ 满足 $5r\le n_0\le R/2$。由[逐腿反射 (1)](pointmirror.md)
$$
 h_{n_0}\le C\sqrt{k(\lfloor 2^j/8\rfloor)\frac{G_u}{g(n_0)}}
 \le C G_u\frac{\sqrt{k(\lfloor 2^j/8\rfloor)}}{g(n_0)},
$$
末步用 $G_u\ge g(3r)\ge g(n_0)$。以 (6) 加倍至 $n=R/2$，再用 (4) 处理不在同一射线上的实际末端 $y$。这里 $G_y\le C_0 g(R)$，$g(2y_1-n)\le g(n)$。故置
$$
 v_i=\sqrt{k(\lfloor 2^i/128\rfloor)}
$$
后，有
$$
 \frac{H_{ab}(x)}{g(R)}
 \le C_{C_0}G_u\sum_{i=j}^{J}\frac{v_i}{g(2^i)} .                    \tag{8}
$$
具体地，首项用 $i=j+4$，第 $n\to2n$ 项用 $2^i=2n$，末端余项用 $i=J$。起点 $r=0$ 的比值恰为一。另一端作镜像得到相同结论。

将 (8) 平方并对一壳求和，用 $G_u\le g(2^j)$。设 $b_i=2^{3i/2}v_i$，端点附近的总和至多
$$
 C_{C_0}\left[1+\sum_{j=0}^J
 \left(\sum_{i=j}^J\sqrt{\frac{w_j}{w_i}}\,b_i\right)^2\right].
$$
这里 $\sum_{i=0}^J b_i^2\le C Y_R$。对 $i\ge8$ 在一范数介于 $2^{i-8}$ 和 $2^{i-7}$ 的互不相交半开壳上用 $K(x)\ge k(|x|_1)$ 即得，小 $i$ 用 $Y_R\ge1$。

上三角矩阵 $T_{ji}=\mathbf1_{j\le i}\sqrt{w_j/w_i}$ 的二范数至多 $2D_R$。事实上取 Schur 权 $p_i=\sqrt{w_i/B_i}$，则
$$
 \frac{\sum_{i\ge j}T_{ji}p_i}{p_j}
 =\sum_{i\ge j}\sqrt{B_j/B_i}
 \le\sum_{h\ge0}(1-1/D_R)^{h/2}\le 2D_R ,
$$
其中用到 $B_{i-1}\le(1-1/D_R)B_i$。又
$$
 \frac{\sum_{j\le i}T_{ji}p_j}{p_i}
 =\frac{\sqrt{B_i}}{w_i}\sum_{j\le i}\frac{w_j}{\sqrt{B_j}}
 \le\frac{2B_i}{w_i}\le2D_R.
$$
末式对 $\sqrt{B_j}-\sqrt{B_{j-1}}$ 求和，取 $B_{-1}=0$。所以两个端点附近的总和至多 $C_{C_0}D_R^2Y_R$。

## 临界模型的剩余区域与选尺度

从这里起固定 $\beta=\beta_\chi$。在余下区域设 $r=\min(|x-a|_\infty,|x-b|_\infty)>R/32$。若 $r\le L$，用[逐腿反射 (1)](pointmirror.md)及 (7) 得
$$
 \left(\frac{H_{ab}(x)}{g(R)}\right)^2
 \le C_{C_0} k(\lfloor r/8\rfloor).
$$
对该区求和至多 $C_{C_0}Y_L$，因为按较近端点分组，位移各坐标除以 $24$ 再向零取整得到 $w\in Q_L$，$|w|_1\le \lfloor r/8\rfloor$，每个像只有有界个原像。若 $r>L$，直接用 $H_{ab}(x)\le G(x-a)G(x-b)$。由[临界二点上下界](../infrared/scale.md)有 $g(n)\le C/n$ 及 $g(n)\ge c/n^2$，所以此区总和至多 $C R^4/L$。这一步及下面选半径用到临界性。

合并以上估计，应用[独立单流开迹对数下界 (1)](twotrail.md)，对满足 (7) 的 $64\le R\le L$ 有
$$
 \log\frac{2g(R)^2}{k(R)}
 \le C\sum_x\left(\frac{H_{ab}(x)}{g(R)}\right)^2
 \le C_{C_0}\big(D_R^2Y_L+R^4/L\big).                                 \tag{9}
$$
该对数下界在自由态中使用时，固定 $R$ 先在有限自由盒内乘回 $g(R)^2$，再由 Fourier 矩随增边单调将右端分子换成全空间量，最后取盒极限。

对每个充分大的 $L$，在 $[L^{1/8},L^{1/4}]$ 中有满足 (7) 的 $32$ 的整数次幂 $R$，$C_0$ 可绝对固定。否则把区间内至少 $c\log L$ 个不等式 $g(R)<g(R/32)/C_0$ 连乘，在末半径得到 $g(R)\le L^{-c\log C_0}$。先取 $C_0$ 足够大即与 $g(R)\ge c'L^{-1/2}$ 矛盾。

对这个半径，$R^4/L\le1$。由 $B_{i-1}\le(1-1/D_L)B_i$，
$$
 w_J\ge B_J/D_L\ge g(1)^2 \exp(J/D_L)/D_L .
$$
又一范数内球比较给出 $k(R)\le C Y_L/R^3$，故
$$
 \log\frac{2g(R)^2}{k(R)}
 \ge \frac{J}{D_L}-\log(D_L Y_L)-C .
$$
由 (9)、$J\ge c\log L$ 和 $D_L,Y_L\ge1$，得到
$$
 c\,\frac{\log L}{D_L}
 \le C D_L^2Y_L+C+\log(D_LY_L)
 \le C' D_L^2Y_L .
$$
这证明 (1)，有界的 $L$ 通过调小常数包含。若另有 (2)，则 $w_i/w_j\le c_0^{-2}2^{-(3-2p)(j-i)}$ 对 $i\le j$ 成立，$D_L$ 一致有界。

当 $D_L$ 有界时，(1) 特别排除 $Y_L=o(\log L)$，仍允许 $k(r)$ 在 $r^{-3}$ 量级。未证 $D_L$ 在临界模型中有界，也未得到[荷二增长判据](chargecriterion.md)所需的任意正增长指数。
