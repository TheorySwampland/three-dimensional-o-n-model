# 正振子的热演化和向外的伸缩

**条件定理，研究推导待复核。** 采用[正振子的谱底](oscillator.md)所用 W 和记号，
$$
             H_*=\mathsf M^2/4,\qquad Q_*=R^2,\qquad
                K_*=H_*+Q_* ,\qquad E=\operatorname{Dom}H_*^{1/2}.
$$
$E$ 取图范数。$S_t$ 是[物理伸缩](../atlas/causal.md#三种半径)在重数空间的作用，$S_t^* R S_t=e^tR$。本页用一参数强连续酉群 $U_t$，它给出与 $S_t$ 相同的半径变化，却可有不同的角作用。

## 一个向外传播条件

令 $b=B/2$ 为[正半径算子笔](../modular/pencil.md)的一次项的一半。先要求在正半径有自伴实现，其域包括 $\mathcal D=\operatorname{Dom}C^{1/2}$，于 $\mathcal D$ 表示原形式。假设有
$$
 \begin{split}
   U_t&=S_t e^{-it b} \quad(R>0),\qquad U_t=1\quad(R=0),\\
   H_*[U_t\xi]&\le e^{-2h t}H_*[\xi]\qquad(t\ge0,\ \xi\in E) .        \tag{1}
 \end{split}
$$
要求 $U_t$ 双向保持 $E$，在每个紧时间段上图范数一致有界。这里 $h>0$。由 $H_*\ge0$ 的闭性及 $t\to0$ 的原范数连续性，配合局部一致有界性，有图范数弱连续。它也强连续，因以光滑紧支时间核平均的向量强连续，且其张成有原向量在图范数中的弱极限，故在图范数稠密。

对磁点真空标签 $\gamma$ 再要求
$$
             \langle\gamma,U_t\xi\rangle
                  =e^{-\kappa t}\langle\gamma,\xi\rangle
                      \qquad(\xi\in E),\qquad \kappa>0 .             \tag{2}
$$
则有
$$
          \boxed{\qquad
           \mathbf1_{[0,\min(h,\kappa))}(K_*)\gamma=0 .
                \qquad}                                            \tag{3}
$$
特别若 $h,\kappa\ge d=\Delta-1/2$，则全部磁矩共形。这一步使用[低谱检验 (1)](oscillator.md#结论)。在 (1) 中的半径变化和 (2) 中的磁点变化都是精确条件，只有能量变化允许指数损失。

## 径向一次项

写 $H_*(\psi,\xi)$ 为形式，内积第二槽线性。对 $R$ 支撑有界的两份 $E$ 向量，令
$$
          L(\psi,\xi)= i\left\{
                   H_*(Q_*\psi,\xi)-H_*(\psi,Q_*\xi)\right\}.
$$
由[有界半径的相位界](../modular/pencil.md#局部相位的精确系数)，这里乘 $Q_*$ 可先在稍大段截光滑。不同截断给同一式。对任意支撑有界的 $\psi\in E$，第二槽可取任意 $\xi\in E$，先用光滑有界支撑截断 $\xi$，在 $\psi$ 的支撑邻域等于一。由[质量的局域性](../atlas/pencil.md#紧支测试与局域性)，截断无关，所得泛函属于 $E^*$。

对这些 $\psi,\xi$，有
$$
             \frac d{dt}\langle\psi,U_t\xi\rangle
                            = i L(\psi,U_t\xi) .                    \tag{4}
$$
先取 $\psi$ 支在正半径紧段，$\xi$ 也可在固定紧时间内截在正紧段。在 $x=\log R$ 坐标用 $P=-i\partial_x$，$L$ 在光滑紧支张量上就是 $-P-b$。确实用[频率表示](../modular/pencil.md#结论)展开
$H_*[e^{-isQ_*}\eta]$，将 $P$ 换为 $P-2s e^{2x}$ 作用在 $e^{-x}\eta$ 上，一次项即为该式，见[同一计算](shape.md#在单份上和物理伸缩比较)。取 $\psi$ 为光滑紧支标量函数乘 $w\in\mathcal D$，则它在 $U_t$ 的生成元域中，故 (4) 直接由第一槽微分成立。一般正紧段的 $\psi,\xi$ 用这样的张量在 $E$ 中逼近，支撑可留在共同的稍大正紧段。具体先对 $e^{-x}\psi$ 截对数频带，有界频带上形式范数与 $\mathcal D$ 图范数等价，用有限张量和逼近，再以稍大紧支截断乘回 $e^x$，见[正半径的图逼近](../coboundary/fiber.md#读数限制在正半径上)。在 (4) 的积分式中使用该逼近即可。

去掉近零留白。取光滑截断 $\chi_\epsilon(R)$，在 $R\le\epsilon$ 为一，在 $R\ge2\epsilon$ 为零，以固定轮廓缩放。对任意 $\psi\in E$，
$$
        \epsilon\|H_*^{1/2}\chi_\epsilon\psi\|\longrightarrow0,\qquad
        \|H_*^{1/2}Q_*\chi_\epsilon\psi\|=O_\psi(\epsilon).
                                                                    \tag{5}
$$
第二项由 $R^2\chi_\epsilon$ 的函数值、导数上界 $O(\epsilon^2),O(\epsilon)$，按[相位的图范数估计](../modular/pencil.md#局部相位的精确系数)作 Fourier 积分得到。第一项须保留导数只在中间环上。对 $\psi\in\operatorname{Dom}H_*$，用
$$
     H_*[\chi_\epsilon\psi]
         =\Re\langle H_*\psi,\chi_\epsilon^2\psi\rangle
                +\tfrac14\|\chi_\epsilon'(R)\psi\|^2 .
$$
该恒等式在零半径也可用。先用[局部相位的二次系数](../modular/pencil.md#局部相位的精确系数)计算二重交换子，系数在正半径为 $|\chi_\epsilon'|^2/4$，在函数为常数的零端邻域上为零。后者由支撑局域性先在该开段内的 $E$ 向量核对，再用截断所得的稠密性。取原向量与该有界系数配对，即得恒等式。乘 $\epsilon^2$ 后，第二项只用 $\mathbf1_{\epsilon<R<2\epsilon}\psi$ 的范数，故趋零。再用同一 Fourier 图估计给出 $\epsilon\chi_\epsilon:E\to E$ 的一致有界性，放到全部 $\psi\in E$。两界对 $E$ 中紧集一致。

在 $L(\chi_\epsilon\psi,U_t\xi)$ 中，把第二槽先截在半径 $4\epsilon$ 以内，截断在 $3\epsilon$ 内等于一。由 (5) 及 Cauchy，此项趋零，在紧时间内一致。用 $(1-\chi_\epsilon)\psi$ 检验 (4) 的积分式再取极限。左侧漏掉的零半径投影在 $U_t$ 下固定，故时差为零。右侧极限连续，得到 (4)。此处没有预设 $R=0$ 约化物理质量算子。

## 加权后的一步

用 $J=e^{-Q_*}$。对 $R$ 支撑有界的 $\psi\in E$ 以及任意 $\xi\in E$，
$$
                K_*(\psi,J\xi)=H_*(J\psi,\xi)-i L(J\psi,\xi).
                                                                     \tag{6}
$$
此处 $K_*(\cdot,\cdot)$ 表闭形式。$J$ 从 $E$ 有界地映到 $K_*$ 形式域，因 $R e^{-R^2}$ 有界，乘子 $J$ 的图界来自相位估计。在 (6) 中可先给两槽取共同的有界半径，因大半径的部分配对为零。在此段上用光滑截断的 $Q_*$，两槽的相位配对为二次多项式，一次系数为 $L$，二次系数为 $Q_*$。二次系数在零端同样成立，因 $R^2$ 的导数在零为零，可用 (5) 截去该端取得，或用 $0\le\Gamma_F\le\operatorname{Lip}(F)^2/4$ 于任意小的近零邻域。于是对实 $s$，
$$
 H_*(e^{-is Q_*}J\psi,e^{-is Q_*}\xi)
 =H_*(J\psi,\xi)+sL(J\psi,\xi)+s^2\langle J\psi,Q_*\xi\rangle .
$$
固定有界段，可按两槽反向延拓到 $s=-i$，即第一槽用 $\bar s$、第二槽用 $s$。左侧为 $H_*(\psi,J\xi)$，得 (6)。

令 $W_\epsilon=U_\epsilon e^{-\epsilon H_*}$。对同样的 $\psi$，在 $\xi$ 的 $E$ 单位球上一致有
$$
    \langle\psi,J(W_\epsilon-1)\xi\rangle
                =-\epsilon K_*(\psi,J\xi)+o_\psi(\epsilon).          \tag{7}
$$
确实，热步由谱演算给 $-\epsilon H_*(J\psi,\xi)$，余项为 $o(\epsilon)$，这是将差商移到第一槽，在 $E^*$ 范数收敛。伸缩步按 (4) 的时间积分给 $i\epsilon L(J\psi,\xi)$。此处 $L(J\psi,\cdot)\in E^*$，与 $U_s e^{-\epsilon H_*}$ 合成时在 $0\le s\le\epsilon$ 按 $E^*$ 范数趋回原泛函。理由是两族在 $E$ 一致有界，先将泛函用原 Hilbert 空间中的向量逼近，再用两族在原空间中伴随的强连续。代回 (6) 即得。

## 等距步长的热乘积

固定初值 $\xi\in E$，写 $\xi_j=W_\epsilon^j\xi$。由 (1) 有
$$
       \|\xi_j\|\le\|\xi\|,\qquad
         H_*[\xi_j]\le e^{-2h j\epsilon}H_*[\xi].
                                                                    \tag{8}
$$
故取 $\epsilon=1/n$，每个固定 $t\ge0$ 有
$$
       J\xi_{\lfloor nt\rfloor}
                       \rightharpoonup e^{-tK_*}J\xi
                     \qquad\text{在 }K_*\text{ 形式域}.              \tag{9}
$$
证明如下。对每个有界时间段，向量列的分段线性插值在 $K_*$ 形式域有共同上界。按 (7)，与任一有界半径的固定形式测试的配对等度连续。这些测试在 $K_*$ 形式域稠密，因在越来越大的半径外用光滑截断，$Q_*$ 形式图收敛显然，$H_*$ 形式图有界且在原空间强收敛，再取凸组合即可。故对所有固定 Hilbert 测试亦有配对等度连续。对可数稠密族抽取子列，得到每个时刻按原空间的弱极限 $v(t)$，也即形式域弱极限，因形式域有界且嵌入单射。阶梯值与插值的弱极限相同。求和 (7)，用有界收敛得
$$
       \langle\psi,v(t)-v(0)\rangle
                     =-\int_0^t K_*(\psi,v(s))\,ds .
$$
先用上述有界半径测试，再用形式域稠密性，成立于全部形式测试。在 $K_*$ 的每个有界谱段上这是有界算子的常系数方程，唯一解为 $e^{-tK_*}J\xi$ 的相应投影。于是无需保留子列，得 (9)。

## 在整步上读取磁点

磁点满足 $J\gamma=\gamma$，按 $E^*$ 解释。事实上用[一次半径下的高斯](oscillator.md#高斯向量和半径误差) $e^{-sH_*}\gamma$ 逼近，$s\downarrow0$ 时在 $E^*$ 收敛。由 $0\le1-e^{-R^2}\le R^2$ 及半径四次矩比较，
$$
                 \|(1-J)e^{-sH_*}\gamma\|=O(s^{1-d/2}) .
$$
故得所称等式。

在整数 $l\ge0$ 的一段取 $j=nl$。有
$$
       \|\xi_{j+n}-U_1\xi_j\|_E
                          \le C e^{-hl}\sqrt{H_*[\xi]} .             \tag{10}
$$
形式半范数由 (8) 及 (1) 直接给。对原空间范数，逐步撤去热算子，已过的步保留 $W_\epsilon$，后段只用 $U$，故只须求和 $\|(1-e^{-\epsilon H_*})\xi_i\|$。由
$$
        (1-e^{-y})^2\le y(1-e^{-2y})/2\quad(y\ge0)
$$
每个平方至多为
$$
 \tfrac\epsilon2\left(H_*[\xi_i]-H_*[e^{-\epsilon H_*}\xi_i]\right)
            \le \tfrac\epsilon2\left(H_*[\xi_i]-H_*[\xi_{i+1}]\right).
$$
望远镜求和后用 Cauchy 及 $n\epsilon=1$ 得 (10)。

记 $F_l=\langle\gamma,e^{-lK_*}J\xi\rangle$。用 (2)、(9)、(10) 及 $J\gamma=\gamma$ 得
$$
        |F_{l+1}-e^{-\kappa} F_l|
                     \le C e^{-hl}\sqrt{H_*[\xi]} .
$$
于是 $|F_l|\le C_\xi(1+l)e^{-l\min(h,\kappa)}$。由此得到 (3)。具体地，令 $\gamma_1=e^{-K_*}\gamma$，它是一个 Hilbert 向量。对 $\gamma_1$ 和 $J\xi$ 的 $e^{-K_*}$ 交叉谱测度，支在 $[0,1]$，其 $l$ 阶矩为 $F_{l+1}$。由幂级数展开，其 Cauchy 变换全纯延拓过 $(e^{-\min(h,\kappa)},1]$，且从上下两侧的值相同。对任一支在该开邻域的光滑紧支函数作配对，Cauchy 变换在上下高度 $\pm i\epsilon$ 的差除以 $2\pi i$ 正是该谱测度的 Poisson 平滑，极限为零，故谱测度在这段为零。$J E$ 在原空间稠密，因为 $E$ 稠密且 $J$ 自伴无核。因此 $\gamma_1$ 无 $K_*<\min(h,\kappa)$ 的谱，亦即 (3)。
