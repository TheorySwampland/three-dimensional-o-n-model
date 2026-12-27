# 在一张真格图中对调变分点

**研究推导，待复核。** 把[时间对调](dilation.md#对调两个位置的时间)和[原格 Ward](ward.md)接起来。固定以 $R=e^{t_*}$ 为格长的一张图，$t$ 表**相对**对数长度。先在 $|t|\le1$，需要时公式在 $|t|\le C b_x M$ 使用。设 $M\to\infty$，$a=a(t_*)$，所有原格标量 $A$、卷积宽 $\rho$ 及孔宽 $u,\delta$ 如前，在这一张图内全都不动。记 $D_s(x)=1+s|x|^2/4$，$\lambda_s(x)=\log D_s(x)$。用
$$
 \begin{aligned}
     \omega(z)&=\omega_{t,s}(z)=t+\log D_s(e^{-t}z),\qquad l(z)=e^{\omega(z)},\\
     f(z)&=\chi_{D,0}(z)\,e^{-3\omega(z)}
                      \mathfrak a(t_*)/\mathfrak a(t_*+\omega(z)),\\
     D&=e^{b_f M},\qquad
            e^{-b_s M}\le s\le e^{b_s M}.
 \end{aligned}                                                       \tag{1}
$$
$D$ 是源截断半径。以下取
$$
                  0<\nu\ll b_s\ll b_x\ll b_f\ll b_3 ,
$$
$b_3$ 是[原格两条式子](ward.md#一份实际源和两种微分)中可先固定的余量。表示误差的 $c>0$ 可取到大于 $b_s$ 的预定固定倍数，再选 $\nu$。

## 将网格相位积分掉

令 $W(\omega)$ 为 $\log Z(f)$ 对一格均匀平移后的平均。此处同时平移整份格胞、格点和上面的实际读数，物理窗保持不动。记
$$
       H_\omega(x)=-\frac{\delta W}{\delta\omega(x)},\qquad
       P_\omega(y)= E_f Y_{u,y}
                   \quad\text{在格点位于 }y\text{ 的图中},\qquad
       H(t,s)=e^{3t}H_\omega(0),\quad P(t,s)=e^{3t}P_\omega(0).
$$
$H_\omega(x)$ 是 $d(t_*+\omega(x)) f(x) E_f X_\rho(x)$ 的相位平均。在 $P_\omega(y)$ 中无须再平均相位，以 $y$ 作原点的真格正是平均一个 $dy_R$ 和式时的条件网格。因此对普通平移，$P_\omega(y)$ 准确地用 $P_{\omega(y+\cdot)}(0)$ 读取，空间截断亦一起移动。

以 $K_\omega(y,x)$ 表 $P_\omega(y)$ 对 $\omega(x)$ 的变分。它有一份对角质量与一份核。记 $d_x=d(t_*+\omega(x))$，指数和期望都在 $y$ 的图中。分别为
$$
 \begin{aligned}
 k^{\rm loc}_\omega(y)
       &=[h'(t_*+\omega(y))+d_y c_u(l(y))]
                                     f(y) E_f X_\rho(y),\\
 K^o_\omega(y,x)
       &=-d_x f(x)\big[
            \operatorname{Cov}_f(Y_{u,y},X_\rho(x))\\
       &\hspace{35mm}
        -\chi_{u,y}(x) E_f[A_y e^{-\Phi(f\chi_{u,y})}X_\rho(x)]
                                                             \big].
 \end{aligned}                                                       \tag{2}
$$
在 $|x-y|<u$ 中，第二式中两份含 $A_y X_\rho(x)$ 的乘积**先相消**，故未对相遇的两份裸读数要求任何范数。$k^{\rm loc}$ 的导数来自 $c_u=\beta_u-h$，其中 $\beta_u$ 在整张图内固定。

对 $r=|x-y|\le1$，用 $q_r=\max(r,\rho)$，有
$$
          |K^o_\omega(y,x)|
             \le C a\,u^{-C\nu}
                            \left[(r+u)^{-3}+q_r^{-2\beta}\right] . \tag{3}
$$
这里局部 $f,l$ 上盖及其余窗参数代价可乘回。若全源及光滑参数方向的 $C^1$ 范数和一阶积分范数至多 $A_1$，局部长度与倒数至多 $A_1$，仅多付 $C A_1^C$。对沿任意共同平移的导数也是如此，因可把平移只给源。$r\ge1$ 时上盖可换成 $C a u^{-C\nu}$ 乘 $|f(x)|$，另可乘参数上盖的多项式。各次微分允许相应的窗及其导数。

证 (3)。对 $r<u$，$\chi=1$，点腿的二点至多 $C(q_r^{-2\beta}+1)$，由[原格点腿的有场上盖](double.md#磁点在有界场中的局部上盖)或[纵场二点](../../lee/response.md#正场与分离源)。剩下的 $E_f[A_y e^{-\Phi(f\chi_{u,y})}]$ 至多 $C a u^{-2\nu}$，由[单孔 (2)](transfer.md#一枚孔缩短)与计数上盖。对 $r\gtrsim u$，先将 $u$ 扩至 $c r$，若本来 $u\asymp r$ 则只保留此尺度。另一点腿可在 $c'r$ 的小壁读，(2) 型的改孔费用至多 $C a r^{-2\beta-3\nu}$ 加相应的局部长度因子。余下从距两点 $\asymp r$ 处一起撤源，一条环腿的误差至多 $C a r^{-3-\nu-\beta}r^{3-\beta}$。现在 $A_y X_\rho(x)$ 是反号奇读数，按[一荷转移 (1)](../extended/contact.md#一荷的自由壁余项)传给 $v\ge C r$ 的壁，费用为
$C a r^{-3-\nu}v^{-\beta}$。按[撤近源 (1)](transfer.md#传到更大的壁以前先撤近源)传至单位壁即给 (3)。有额外体窗的各阶估计同理。在 $r$ 为正定值的各处还可对 $Y_{u,y}$ 先用整个缩孔估计，不损失 $u^{-C\nu}$。$r\ge1$ 时先在两点各自单位球内读取即可。

## 单源的两条恒等式

用[单源式 (1)](ward.md#一份实际源和两种微分)，先把 $\delta$ 孔换成 $u$ 孔。在 $|y|\le e^{b_3' M}$，$b_f\ll b_3'\ll b_2$，直接用[相邻孔正幂](transfer.md#一枚孔缩短)，更外面没有局部源，两个读数完全相同。在整体伸缩方向 $V(z)=z$ 上有
$$
        W'(\omega)[1-z\cdot\nabla\omega]
                   =\int P_\omega(y)\,dy+O(e^{-cM}).              \tag{4}
$$
实际源截断的运动只在 $|z|\asymp D$，按普通点均值上盖，代价 $C e^{C(b_s+b_x)M}D^{-1-\alpha}$，可取 $0<\alpha<1/4$。这是因为[实际长度 (1)](contact.md#尺度和磁单位)使 $f$ 在该处有 $C e^{C(b_s+b_x)M}D^{-4-\alpha}$ 的上盖。右边外积分按原格 Ward 的大截断读取，取其半径远大于 $D$。按[单源式的参数版](ward.md#固定中心的一次特别移动)，(4) 可在原点一只半径 $\varepsilon=e^{-b_0'M}$ 的平滑概率窗方向上微分，$b_s,b_x\ll b_0'\ll b_f$。所需有限次导数只付 $\varepsilon$ 的固定负幂。外截断的运动在微分后仍然可略。

以 $G_\varepsilon$ 表这份窗。微分 (4) 左边给
$$
       -\partial_t\int H_\omega(x)G_\varepsilon(x)\,dx+
                    \int H_\omega(x)\, x\cdot\nabla G_\varepsilon(x)\,dx .
$$
时间积分时 $H$ 的读数均可换成中心值，只付指数误差。具体地，网格相位平均使共同平移只改动源，点均值的源微分由普通两点上盖，代价为源的局部与全局方向窗范数，均至多 $C e^{C(b_x+b_s)M}$。在 $|x|\le1$ 的长度因子同理。这给第二项 $-3H_\omega(0)$，第一项的误差读成两端差，亦可对 $t$ 求一次普通源导数以后直接作平移。

对 (4) 右边，变分后将 $y$ 换成 $y+x$，只移源和外截断，(3) 的积分代价至多 $C e^{C(b_x+b_s)M}u^{-C\nu}\log(e/u)$。说明无穷远一侧。在 $|y|$ 大于 $e^{C_0(b_x+b_s)M}$ 且 $x$ 在原点单位球时，用[远离集中源的均值估计 (7)](tail.md#三份局部估计)给 $C a e^{C(b_x+b_s)M}|y|^{-4-\epsilon}$。这里对靠近源中心的一枚点磁腿作变分也可使用该证明。只须在中心取固定半径小球，额外一枚点的普通费用用[有场点预测](double.md#磁点在有界场中的局部上盖)，源与参数方向的普通积分费用仍为多项式。中心源读数含一枚点时，向远处投影前在它自己的单位壁上取有界预测，归一、取偶、中心化，按 (6) 型的逐壳估计传递。$A_y$ 附近的稀源仍用 (5)，那里没有额外点。对沿共同平移的导数和外截断边缘亦然。于是可在整个积分中把平移换成零，付 $C\varepsilon e^{C(b_x+b_s)M}u^{-C\nu}\log(e/u)$。若要保留截断的格点球，先在 (4) 作平滑外截断再微分即可。

因此有
$$
 \begin{aligned}
 -\partial_t H(t,s)
       &= e^{3t} k^{\rm loc}_\omega(0)
            +\int e^{6t}K^o_\omega(e^t x,0)\,dx+O(e^{-cM}),\\
   (\partial_t+2s\partial_s-3)P(t,s)
       &= e^{3t} k^{\rm loc}_\omega(0)
            +\int e^{6t} K^o_\omega(0,-e^t x)\,dx .
 \end{aligned}                                                       \tag{5}
$$
第二行仅用 $(\partial_t+2s\partial_s)\omega=1$，截断的位置固定。第一行的外积分仍按所述上限，若改变固定倍率上限，代价同为指数小。两条局部质量完全相同。

## 只留下两点互换的非对角差

用[移动时间端点 (6)](dilation.md#对调两个位置的时间)的 $B,C$，将 $K$ 取为 $K^o$，记为 $B_R,C_R$。由 (5) 有
$$
      -\partial_t(H+P+B_R)
                    =(2s\partial_s-3)P+C_R+O(e^{-cM}).             \tag{6}
$$
这也按任意有界时间区间积分理解。$C_R$ 中只需保留
$$
                          e^{-b_x M}\le |x|\le e^{b_x M}.           \tag{7}
$$
误差仍为 $O(e^{-cM})$，$c$ 先于 $b_s,\nu$ 固定。

大 $x$ 端对未换位的项用上一节的中心源估计，此时 $|t|\le1$，该估计中的增长因子可取 $C e^{C b_s M}$。对已换位的第二项使用以 $e^{t+\lambda_s(x)}R$ 为单位的 (3)，源在该单位仍是同一 $s$ 的 (1)，$|x|$ 就是该单位下两点距离。$|x|\gg1$ 有一枚 $f(-x)$ 因子，故代价至多 $C a e^{C b_s M}u^{-C\nu}(1+|x|)^{-4-\alpha+C\nu}$。这里换的是测量单位，未重置 $A$ 或 $\beta_u$。只要把二者和各孔按同一绝对空间读出即可，(5) 型的壁界按倍率只多出包络的 $\nu$ 次幂。外部截断使 $|x|$ 不超过 $C D$，需要时可先把单张图上可换的指数余量选为 $C b_f$。

小 $x$ 的差要一起估计。在第二项中先以 $x'=D_s(x)x$ 作换元，使两项中的第二点都距第一点 $e^t|x'|$。Jacobian 及 $e^{6\lambda_s}$ 同一的差为 $O(s|x|^2)$。第一项按 $y=e^t x'$ 作共同平移，使标量位置回到 $0$。两份源和长度相差一次 $O(|x'|)$ 的平移及 $O(s|x'|^2)$ 的时间变化。用 (3) 的积分，代价至多
$$
              C e^{C b_s M} u^{-C\nu}
                          (1+\log(e/u))\, e^{-b_x M}.
$$
换元在截断边缘多出的环只占该档的 $O(s e^{-2b_x M})$，同样处理。这就得到 (7)。可以把 (7) 的内外边缘改为各自固定比例内的光滑径向截断，导数按半径的倒数计，边缘误差相同。这一步避免了先对两处孔附近的裸点核分别估到最小格距。
