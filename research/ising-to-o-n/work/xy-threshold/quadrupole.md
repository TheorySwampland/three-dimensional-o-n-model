# 假设温带中的纯荷二局部响应

取三维最近邻铁磁单位圆自旋。$h$ 是指数中的齐次纵场，$\mu_h$ 取自由立方盒热力学极限，$X=\cos\theta,Y=\sin\theta,z=e^{\mathrm i\theta}$，记
$$
 M=\mu_h X_0,\qquad H_x=\mu_h(z_0 z_x),\qquad
 \Delta(x)=\mu_h(s_0\cdot s_x)-\mu_0(s_0\cdot s_x).
$$
$H_0$ 即 $\mu_h\cos(2\theta_0)$。$h>0$ 时定义带符号的局部泛函
$$
 \mathcal A_h=\frac{(\mu_h+\mu_{-h})/2-\mu_0}{H_0}.
$$

## 结论

假如 $\beta_\chi<\beta_m$，则对 $(\beta_\chi,\beta_m)$ 中几乎每个 $\beta$，从任意 $h\downarrow0$ 都可选出子列，使得 $\mathcal A_h$ 在每个固定有限点集的边缘密度按 $C^\infty$ 收敛。其极限 $\mathcal A$ 具有下列性质。

* $\mathcal A$ 满足平移、立方群及角反号不变性，并满足零场的局部 Gibbs 条件方程。它在常数上为零，$\mathcal A(\cos2\theta_i)=1$。
* 对所有有限支撑整数荷 $p$，$\mathcal A(e^{\mathrm i p\cdot\theta})$ 非负，且仅在总荷为 $2$ 或 $-2$ 时可以非零。每个总荷为 $\pm2$ 的固定读数实际严格为正。
* 对有限点集上 $X_i^2$ 的任意有界递增函数 $f$，有 $\mathcal A(f)\ge0$。若每个坐标的 Lipschitz 常数为 $L_i$，则 $|\mathcal A(f)|\le\frac12\sum_i L_i$，这条界也适用于不单调的 $f$。
* 写 $A(x)=\mathcal A(z_0z_x)$，则 $A(x)-1$ 条件负定，且
$$
 1\le A(x)\le 1+C_\beta |x|_1^2,\qquad
 A(e_1)\ge\frac{2}{3\beta}>1 .                                         \tag{1}
$$

这里的泛函只要求各有限点集上的有符号测度彼此相容，未要求在无穷体积有有限总变差。最后一个严格界有一个不必选子列的后果。在同一满测集的每个温度上，有 $c_\beta>0$，当 $h$ 充分小时
$$
 \boxed{\begin{aligned}
 \mu_h (Y_0-Y_{e_1})^2-\mu_0 (Y_0-Y_{e_1})^2 &\ge c_\beta H_0,\\
 \mu_0 (X_0-X_{e_1})^2-\mu_h (X_0-X_{e_1})^2 &\ge c_\beta H_0 .
 \end{aligned}}                                                       \tag{2}
$$
因此即使只对一条最近邻差检验，若有横向核随场按矩阵序下降的估计，也将排除中间开温带。通常的逐点下降没有给出那个矩阵序。本页仍为研究推导，尚待复核。

## 归一化与各荷扇区

固定[局部中性增量 (3)](support.md#假设温带内的距离)成立的温度。由[二荷响应下界](../large-charge/companion.md)和[磁化五次方估计](field.md)，
$$
 H_0\ge c h/M,\qquad
 \frac{M^4}{H_0}\longrightarrow0,\qquad
 \frac{h}{H_0}\longrightarrow0 .                                      \tag{3}
$$
前一估计在该文虽写于 $\beta_\chi$，证明只用零场磁化率发散和 $M(0+)=0$，在当前温度原样适用。因为 $M\le C h^{1/5}$，对固定总荷为零的 $p$，由[局部中性增量](support.md)取任意 $0<\epsilon<2/5$，
$$
 0\le\mathcal A_h(e^{\mathrm i p\cdot\theta})
 \le h^{1-\epsilon} M/H_0\longrightarrow0.
$$
总荷为奇数时由两种场的平均严格消去。总荷为 $m\ne0$ 时，把纵场接到共同鬼点，给定任意固定 $p$，沿有限条有正下界的普通键把全部物理荷移至原点。由[有限移荷](../infrared/sharpness/charge.md#移动有限个单位荷)，读数与 $\mu_h(z_0^m)$ 之比有依赖于 $p,\beta$ 的正上下界，与 $h$ 无关。

对 $m>0$ 有 $\mu_h(z_0^m)\le m! M^m$。为明晰起见，可直接用[两套方向的计数](../switch/identity.md#定向数)。把带 $m$ 对同址外腿的流与真空配对，差层所有外腿只可能在原点和鬼点之间成对连接。固定一条原点外腿，将它所在的开迹反向，按被配到的鬼点外腿分成 $m$ 类。给定该标签时反向是单射，逐点配对分母不变。去掉连接限制后每类至多为两份各带 $m-1$ 对及一对的乘积，迭代即得。负荷用共轭。于是 $|m|\ge4$ 的偶荷由 (3) 消失，而总荷为 $\pm2$ 的每个 Fourier 矩都在固定正紧区间内。到这里得到的是多项式上的紧性。

## 振幅耦合给出光滑测试界

给定有限集 $D$，用 $P,Q\subset D$ 记两个指标集，允许相交。令
$$
 r_i=X_i^2,\qquad X_P=\prod_{i\in P}X_i,\quad Y_Q=\prod_{i\in Q}Y_i .
$$
对任意 Lipschitz 函数 $f$，有
$$
 |\mathcal A_h(X_PY_Q f(r_D))|\le C_{\beta,D}
            \left(\|f\|_\infty+\sum_{i\in D}\operatorname{Lip}_i f\right) .  \tag{4}
$$
若 $|P|$ 或 $|Q|$ 为奇数，则由反射对称左端为零。以下只考虑二者都为偶数。

在有限自由图上条件于全部振幅。由[条件符号与振幅格条件](../embedding/gram.md#条件符号)，两组符号分别为独立的 Ising 系统，耦合为 $J_{ij}\sqrt{r_i r_j}$ 和 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$。正场仅在第一组加场 $h\sqrt{r_i}$，格条件仍由 Griffiths 两式给出。振幅律随非负场随机递增，因增场的对数密度比是第一组 Ising 磁化乘 $\sqrt{r_i}$ 之和对场的积分，逐坐标不减。取振幅的有序耦合 $r^h\ge r^0$。

记第一组条件均值为 $u_h(r)=\mathbb E_h[X_P\mid r]$，第二组为 $v(r)=\mathbb E_h[Y_Q\mid r]$。均在 $[0,1]$ 内，两条 Griffiths 不等式给
$$
 u_h(r^h)\ge u_0(r^0),\qquad v(r^h)\le v(r^0).
$$
故所测函数在两态的期望之差的绝对值至多为
$$
 \|f\|_\infty\left[(\mu_h-\mu_0)X_P+(\mu_0-\mu_h)Y_Q\right]
    +\sum_{i\in D}\operatorname{Lip}_i f\,(\mu_h-\mu_0)X_i^2.
$$
先在有限图用相应记号，再取自由极限。括号中只剩固定三角多项式，已知为 $O_{\beta,D}(H_0)$，末项每个矩差恰为 $H_0/2$，得到 (4)。取两个空集还直接得到对振幅读数的单调性和 Lipschitz 界。

任意光滑局部测试都可按每个 $X_i,Y_i$ 的奇偶分解成上述形式。具体地在圆周上取一个坐标远离零的片，以另一个坐标作局部参数。光滑奇函数除去该参数后光滑且偶，偶函数在半轴上是参数平方的光滑函数。要取一次平方变量微分时，只需用原偶函数的二次导数上界，除去奇因子时再多用一次导数。逐点使用这个分解并取有限覆盖，(4) 给出
$$
 |\mathcal A_h(F)|\le C_{\beta,D}\|F\|_{C^{m_D}},\qquad
 m_D=4|D|+2,                                                         \tag{5}
$$
这里 $F$ 是 $D$ 上的光滑函数，较大的导数阶只为方便。

## 从光滑测试到光滑密度

令 $K_D^t(\theta_D;\omega_{\partial D})$ 为场 $t$ 时给定外邻角的 Gibbs 条件密度，相对于 $D$ 上 Haar 概率。固定 $D$ 时它对内外角和场都是光滑函数，各固定阶导数在 $|t|\le1$ 上一致有界。有限边缘 $\mathcal A_h|_D$ 的密度为
$$
 \mathcal A_h\!\left(K_D^0(\theta_D;\cdot)\right)+O_{D,k}(h/H_0)
                                                                    \tag{6}
$$
其中误差在内角的任意固定 $C^k$ 范数下成立。确实分别对三种场用条件方程，再把两个带场密度换成零场密度。第一项的内角各阶导数按 (5) 在外邻点集上一致有界，误差由 (3) 趋零。用紧性与对角选取可使所有有限边缘同时在 $C^\infty$ 收敛。有限边缘间的相容性随极限传递。再在 (6) 中允许乘任意有界的局部外部测试，便得到零场的局部条件方程。对振幅读数的随机序先对连续递增测试传递，也可对有界可测递增函数沿有限图、场强两次极限使用局部密度的收敛。固定场时有限图密度的收敛由同一条件核的光滑有界性与局部弱收敛得到。

## 两个相邻同号荷

由[纵横矩阵方向](../embedding/magnetic.md)，$M^2-H_{x-y}$ 是正半定矩阵。其对角相同，故存在向量使得 $H_{x-y}-H_0$ 为对应向量间距离平方的一半。沿最短路用三角不等式，
$$
 0\le H_x-H_0\le |x|_1^2(H_{e_1}-H_0).
$$
由 Ginibre，$H_0=\mu_h[\cos(\theta_0+\theta_{e_1})\cos(\theta_0-\theta_{e_1})]\ge H_{e_1}G(e_1)$，其中 $G$ 是零场点积。因此 $A(x)-1$ 条件负定，亦即对有限支撑实系数 $a$ 且 $\sum a_x=0$，有 $\sum_{x,y}a_x a_y(A(x-y)-1)\le0$。这还给出 (1) 的非严格部分。

在原点以 $\sin 2\theta_0$ 分部积分，得到
$$
 2 H_0=3\beta\big[H_{e_1}-\mu_h\cos(3\theta_0-\theta_{e_1})\big]
             +\frac h2\big[M-\mu_h\cos 3\theta_0\big].
$$
被减去的两矩均非负，故
$$
 \liminf_{h\downarrow0} H_{e_1}/H_0\ge 2/(3\beta).
$$
这里用 (3)。最后
$$
 \begin{aligned}
 (\mu_h-\mu_0)(Y_0-Y_{e_1})^2&=H_{e_1}-H_0-\Delta(e_1),\\
 (\mu_0-\mu_h)(X_0-X_{e_1})^2&=H_{e_1}-H_0+\Delta(e_1).
 \end{aligned}
$$
由于 $\Delta(e_1)=o(H_0)$，下节的 $\beta_m<2/3$ 便给出 (2)。

## 所需的粗逆温上界

为核对常数，只用[偶周期盒的高斯支配](../continuity/endpoint.md#周期盒的穿越)。当 $\beta<\beta_m$ 时周期盒中平均自旋的二阶矩趋零。否则沿子列由旋转不变性与有界性，第一坐标的体平均大于某个正数的概率有正下界。施加常数小场后，单位体积增压便至少是该正数乘场强。周期和自由压强相同，这与无磁化矛盾。去掉零模再取 Riemann 极限得
$$
 1\le\frac{2}{\beta}\int_{[-\pi,\pi]^3}
    \frac{1}{2\sum_i(1-\cos p_i)}\,\frac{d^3p}{(2\pi)^3}
   =\frac1{3\beta}\sum_{n\ge0}p_{2n},
$$
其中 $p_{2n}$ 是三维简单随机游走的回原点概率。零点附近的和与积分都由 $C|p|^{-2}$ 在小球上的积分量级控制。最后等式将 $\phi=(\cos p_1+\cos p_2+\cos p_3)/3$ 与 $-\phi$ 平均，再展开 $1/(1-\phi^2)$。

直接有限和给
$$
 \sum_{n=0}^{16}\frac{(2n)!}{6^{2n}}
    \sum_{i+j+k=n}\frac1{(i!j!k!)^2}<1.41 .
$$
其余用 $1-\cos p\ge2p^2/\pi^2$，把 $\phi\ge0$ 的一半加倍，
$$
 p_{2n}\le 2\int_{\mathbb R^3}e^{-4n|p|^2/(3\pi^2)}
   \frac{d^3p}{(2\pi)^3}
   =2\left(\frac{\sqrt{3\pi}}4\right)^3 n^{-3/2}<n^{-3/2}.
$$
尾和小于 $1/2$，故 $\beta_m\le1.91/3<2/3$。

## 适用边界

这些条件没有排除纯荷二的局部有符号响应，也没有给出它的唯一性。尤其不能用零场概率 Gibbs 态的唯一性直接排除这样的对象。即使各有限集上的密度都光滑，那些有符号测度的总变差仍可随点集增长。
