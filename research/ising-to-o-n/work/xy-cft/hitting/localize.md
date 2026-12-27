# 把球帽熵差移到一条细管

**伸缩不动磁聚点上的推导，待复核。** 取[三球面源态](hemisphere.md)的标记，$d=3-h,\nu=1/d,\rho=3\nu$。在赤道 $x_0=0$ 取半径 $r$ 的球帽 $B_r$，中心为第一轴正端，$M=B_{\pi/2}$。以下在**完整物理网**读取
$$
 \begin{aligned}
       \Delta S_C(\psi)&=A_C[\psi]-R_C(\psi),\\
       d_T(r)&=\frac{\pi(1-\cos r)^2}{2\sin r}
                           \langle\xi_T,D\xi_T\rangle-R_{B_r}(\xi_T).
 \end{aligned}
$$
第一行只用在群光滑的单位向量上，取[单片差 (9)](../selection/sphere.md#只有碰到边缘的窗口需要计费)。第二行在三球面常数源 $T$ 的实际制备上直接取[盘量 (1)](../secant/latitude.md#结论)。约定 $\xi_q$ 表三球面第一色体源 $q$ 的归一制备，$q$ 关于赤道反射对称，各式中的 $q$ 已包含场强。

## 结论

$r$ 在 $(0,\pi)$ 内任意固定紧段上变动。写
$$
  \lambda(z)=\frac{\sin r}{1+z\cos r},\qquad
             U=T\lambda(0)^d,\qquad z=x_1 .
$$
取固定 $0<\alpha<1$，$s=T^{-\alpha\nu}$。设 $0\le\chi\le1$ 为光滑窗，支在 $[0,1]$，在 $[0,1/2]$ 取一，令
$$
 \begin{aligned}
        \epsilon &= T^{-m},\qquad
        b(x)=\mathbf1_{\{|x_0|>\epsilon/\lambda(z)\}},\\
        q(x)&=b(x)\left[
                    U+\chi\!\left(\sqrt{x_0^2+z^2}/s\right)
                               (T\lambda(z)^d-U)\right].
 \end{aligned}
$$
则对任一固定 $k>0$，先取足够大的固定 $m$，有
$$
     \boxed{\qquad d_T(r)=\Delta S_M(\xi_q)+O_{k,m}(T^{-k}) .
                  \qquad}                                         \tag{1}
$$
余量在所取紧段上一致。因而剩下的场形只在赤道大圆的宽 $s$ 管内偏离常数，管内相对变化 $O(s)$，另有一条宽度 $O(\epsilon)$ 的赤道空带。此处没有把 $q$ 的熵差直接当成常数源 $U$ 的半球熵差。

## 从局部态距离传到单侧应力

设 $C$ 为任一真球帽，$C^+$ 为半径增加 $\sigma$ 的球帽，两份半径仍在固定紧段内。设 $\sigma^{-1}$ 至多为 $T$ 的固定多项式。两份归一体源制备 $\psi,\varphi$ 的源至多 $CT$，且对所有固定 $j$，
$$
        \|\psi\|_j+\|\varphi\|_j\le C_j T^{C_j},\qquad
                  \|w\|_j:=\|(1+D_{\rm p})^j w\|.
$$
用 $O(T^{-\infty})$ 表在任意固定 $k$ 下有 $C_kT^{-k}$ 的上界。如果
$\|\omega_\psi^{C^+}-\omega_\varphi^{C^+}\|=O(T^{-\infty})$，那么
$$
    \Delta S_C(\psi)-\Delta S_C(\varphi)=O(T^{-\infty}).           \tag{2}
$$
相对熵项直接用[有界源的态范数连续性 (2)](../selection/prepare.md#结论)。该估计中相对熵的费用只用包围球帽上的制备常数，允许余量 $\sigma$ 变小。

对单侧项，记 $A=A_C$，按[单侧应力 (2)、(4)](../selection/charge.md)有某一固定的双侧图阶 $j$ 和补帽内部局部对易性。对实光滑紧支概率窗 $f$ 在 $[-1,1]$ 内，取
$$
       Y=\int f(t)e^{it\tau D_{\rm p}} A e^{-it\tau D_{\rm p}}\,dt,
                                  \qquad 0<\tau<\sigma/4 .
$$
按形式取积分，由一次微分及[单位带估计 (3)](../selection/local.md#先平均再截幅)，
$$
 \begin{aligned}
     |Y[w]-A[w]|&\le C\tau\|w\|_{j+1}^2,\\
            \|Yw\|&\le C\tau^{-3j-3}\|w\|_{2j}.
 \end{aligned}                                                       \tag{3}
$$
第二行也可直接在两端径向整数带 $a,b$ 间把 $3j+3$ 阶导数移到窗上。各带块的范数由
$C\tau^{-3j-3}(1+a)^j(1+b)^j(1+|a-b|)^{-3j-3}$
上盖，故对右侧带乘 $(1+b)^{-2j}$ 后行列和有界。这里直接平均二次型，不要求 $A$ 自身已定义为自伴算子。

对 $C^+$ 的对易子中任一有界 $Z$，
$$
                 \langle Y\psi,Z\varphi\rangle
                          =\langle Z^*\psi,Y\varphi\rangle .
$$
事实上按[物理球帽对偶](../fixed/group.md)只须用补帽。先在补帽的紧内取群光滑算子，因共轭后的位移小于 $\sigma/4$，逐点应用上述形式对易性即可。再用紧内穷尽及群光滑化在强星拓扑逼近，由 (3) 的向量界得同一式。取[共同纯化](../secant/branch.md#一张表上的两份态)给出的对易子酉 $Z$，使 $\|\psi-Z\varphi\|=O(T^{-\infty})$。于是
$$
        |Y[\psi]-Y[\varphi]|
             \le (\|Y\psi\|+\|Y\varphi\|)\|\psi-Z\varphi\|.
$$
给定目标阶后令 $\tau=T^{-p}$，先使 $p$ 足够大以控制 (3) 首项，第二项仍只付固定多项式。故 (2) 成立。这样不须给所选的对易子酉估计任何图范数。

## 在原赤道挖空带

先取 $q_\epsilon^0=T\mathbf1_{\{|x_0|>\epsilon\}}$。由[挖缝的图范数 (2)](belt.md#结论)，$\xi_{q_\epsilon^0}$ 是群光滑态。这份态与 $\xi_T$ 的向量差至多 $C(\epsilon T^\rho)^{1/2}$，故按[有界源的态连续性](../selection/prepare.md#结论)，任给 $k$，取 $m$ 足够大，两份 $R_{B_r}$ 只差 $O(T^{-k})$。

能量项可保留旋转对称作比较。取[柱时间导数](hemisphere.md#整份能量)的标记，$a(v)=\operatorname{sech}^d v$，$\delta=\operatorname{arctanh}\epsilon$，$Y_v$ 为第一色球柱迹在整个截面的积分。把该文的积分上端换为 $-\delta$，有
$$
        \langle D\rangle_{\xi_{q_\epsilon^0}}
                     =T a(-\delta) E_{q_\epsilon^0}Y_{-\delta}
                         -T\int_{-\infty}^{-\delta}
                                       a'(v) E_{q_\epsilon^0}Y_v\,dv .
$$
$E_f$ 表按整份实源 $f$ 指数倾斜后的期望。在上式中换成 $E_T$，误差至多 $CT^2\epsilon$。
确实沿补充空带的路径，两个非负磁窗的纵向协方差由[真实响应](../../lee/response.md#正场与分离源)和零场二点上盖。各柱截面在零场有统一二阶范数，补带总系数为 $O(T\epsilon)$，而 $a'$ 绝对可积。再用 $E_T Y_v=4\pi\operatorname{sech}^h(v) F'(T)/(2\pi^2)$，将上端位置换回零只另付 $O(\epsilon T^\rho)$。因此按[旋转不动的单片差 (3)](../selection/charge.md#结论)，
$$
             d_T(r)=\Delta S_{B_r}(\xi_{q_\epsilon^0})+O(T^{-k}).
                                                                    \tag{4}
$$
这里先给定 $k$ 后加大 $m$，下文只需 $m$ 是固定有限数且充分大。

## 三次改动

把 $B_r$ 送到 $M$。逆向球面变换把新坐标 $z$ 送到 $(z+\cos r)/(1+z\cos r)$，另三坐标同乘 $\lambda(z)$，其保角倍率也是 $\lambda(z)$。由[体源的换图](../selection/prepare.md#同一只球帽上的态范数连续性)及[单片差的协变](../selection/sphere.md)，(4) 右侧的熵差恰为 $\Delta S_M(\xi_{q_0})$，其中 $q_0=b T\lambda(z)^d$。

取固定的光滑 $\theta:\mathbb R\to[0,1]$，在 $u\le1/8$ 为零，在 $u\ge1/4$ 为一。依次取
$$
 \begin{aligned}
       q_1&=q_0+\theta(-z/s)(q-q_0),\\
       q_2&=q_1+\theta(z/s)(q-q_0).
 \end{aligned}
$$
$q_0,q_1,q_2,q$ 均为 $b$ 乘一份在 $cT,CT$ 之间且 Lipschitz 常数至多 $CT$ 的源。确实每个窗有 $O(1/s)$ 导数处均有 $|z|\le s$，故变动的场强至多 $CTs$。因 $b$ 留有至少 $c\epsilon$ 的空带，诸制备均满足 (2) 的多项式图界。具体按[短热隙的证明](belt.md#挖缝的图范数)，将上半源向赤道平移 $c'\epsilon$，$c'$ 充分小。源的一阶积分变化至多 $CT\epsilon$，因跳跃位置的改动只在宽 $C\epsilon$ 的空带中，故仍有相同的指数图界。

* 从 $q_0$ 到 $q_1$ 只在 $z<-s/8$ 改动。对半径增大 $s/32$ 的 $M^+$，由[远处换源 (1)](remote.md#结论)得态距离为 $O(T^{-\infty})$。其中柱坐标 $v=-\operatorname{arctanh}z$，取共同宽度 $s/32$ 即可。该文的下限可用任意固定 $\alpha'\in(\alpha,1)$，因为 $s/32\ge T^{-\alpha'\nu}$ 对充分大 $T$ 成立。共同补充源只须去掉 $b$。由 (2) 得熵差只变 $O(T^{-\infty})$。
* 从 $q_1$ 到 $q_2$ 只在 $z>s/8$ 改动。对补帽用前一条，按[纯性 (9)](../selection/sphere.md#只有碰到边缘的窗口需要计费)直接转回 $M$。
* 从 $q_2$ 到 $q$ 只在 $|z|\le s/4$ 且 $|x_0|\ge s/4$ 改动。此时有**全向量**距离
$$
                 \|\xi_{q_2}-\xi_q\|=O(T^{-\infty}).
$$
事实上按 $x_0$ 轴的柱时间，用[两边远改动 (3)、(4)](remote.md#给两边远改动留一道正场)比较两份上半球制备。两种增量到切口均至少 $s/4$，共同底场仍在 $s/16<x_0<s/8$ 有一道完整强场球带。故负对数重叠至多 $C s^{-C}T^2 e^{-c sT^\nu}$。这一步不须补空带。再用 (2) 即可。

三份比较合并 (4) 给出 (1)。所有半径参数、补带的光滑上盖和 Möbius 倍率都只用给定紧段的共同界。
