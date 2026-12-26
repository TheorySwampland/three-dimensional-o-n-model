# 一份无荷真空中大球经验律的完整代价

**研究定理，推导待复核。** 采用[一份真空中的经验律](sample.md#结论)的记号。固定原 GG 参数、实质量 $t$，$X=(T,J)$ 服从任一无荷单侧连续真空，也可取[局部平衡](unrestricted.md#结论)适用的任一无荷连续联合聚点。$J$ 以 $2\pi$ 为一单位。写 $D$ 为单位开球，$\omega=|D|=4\pi/3$，取
$$
       L_R=\frac1{\omega R^3}\int_{RD}\delta_{\tau_x X}\,dx,
       \qquad I=\mathfrak I_{t;0,0},\qquad
       a(b)=A(t,b n)
$$
其中 $|n|=1$，$a$ 不依赖方向。以下补齐非零磁均值经验律的下界，也说明为什么其代价会严格高于全周期的 $I$。

## 经验律与外部代价

$L_R$ 在[局部一阶矩空间](survey.md)以 $\omega R^3$ 为速度满足完整好大偏差，速率为
$$
        \boxed{\qquad
                I_D(\nu)=I(\nu)+\mathcal E_D(\nu).
                      \qquad}                                     \tag{1}
$$
$I(\nu)=\infty$ 时整个右端为无穷。在 $I(\nu)<\infty$ 时，$\mathcal E_D$ 是以下最小值，
$$
      \min\,\frac1\omega\int_{D^c}a(|v|)\,dx
$$
变量为 $v\in L^2(\mathbb R^3;\mathbb R^3)$ 和球内的平移不变律可测族 $\nu_x$，条件为
$$
          \operatorname{div}v=0,\quad
          B_{\nu_x}=v(x)\quad(x\in D),\quad
          \omega^{-1}\int_D\nu_x\,dx=\nu .                         \tag{2}
$$
$B_\mu$ 是磁均值。若 $\nu$ 的遍历分量都具有共同的磁均值 $B$，则可直接将后两项条件换成 $v|_D=B$。

事实上按[完整联合速率 (1)](equilibrium.md#联合大偏差)，无荷真空的位置经验律在球内取平均即给 $L_R$。此映射连续，因为球面零体积，第一边缘固定，局部范数一阶矩由所在立方的一致可积性控制。缩并后，球内代价由[强仿射性 (1)](affine.md#结论)精确为 $I(\nu)$，球外逐点选同密度的切态，见[可测选取](equilibrium.md#各处的局部切态)。故得 (1)。满足 (2) 时将 $\nu_x$ 各自再作遍历分解，按 $x$ 混合后即为 $\nu$ 的唯一遍历分解。分解的可测性也直接来自[经验平移平均的弱极限](affine.md#遍历分量)。所以若其分量有共同磁均值，则 $v$ 在球内恒定，反向可直接取 $\nu_x=\nu$。

## 只指定球平均磁通

在速率 (1) 上只要求 $B_\nu=bn$，取到的最小代价为
$$
     a_D(b)=
       \min_{\operatorname{div}v=0,\ \int_D v=\omega b n}
                \frac1\omega\int_{\mathbb R^3}a(|v|)\,dx .          \tag{3}
$$
确实在球内也逐点选切态即可。这也是 $J(n\mathbf1_{RD})/(\omega R^3)$ 的真实一维速率，因为旋转对称及凸性使给定一个分量时可去掉其余分量。球内的磁读数可先在各点用积分一的固定紧支光滑窗，再平均，所得读数对 $L_R$ 连续。与直接用球指标的差为归一化前支于固定宽度球壳的有界线性读数，其平方范数为 $O(R^2)$，由[磁通次高斯界 (2)](../gauge/source.md#极限和全阶界)得指数等价，所有实倍数的尾也受控。因此
$$
     g_D(h)=\lim_{R\to\infty}\frac1{\omega R^3}
            \log E\exp\{hJ(n\mathbf1_{RD})\}=a_D^*(h).              \tag{4}
$$

对 $|B_\nu|=b$，以 $E_+(b)$ 为规定 $v|_D=B_\nu$ 时最小外部代价，$E_-(b)$ 为仅规定 $\int_D v=\omega B_\nu$ 时外部代价的下确界，均保留 $\operatorname{div}v=0$。则
$$
  E_-(b)\le\mathcal E_D(\nu)\le E_+(b),\qquad
  E_-(b)\le a_D(b)-a(b)\le E_+(b).                                  \tag{5}
$$
前式由 (2)，后式由球内 Jensen 和恒定试值。

## 两种球外回流

以下 $x=r\theta$，$r>1$，$\theta\in\mathbb S^2$。两份显式外场都与球内常向量 $bn$ 的法向相合，
$$
        v_K(x)=b r^{-4}(2\theta\theta^{\mathsf T}-1)n,\qquad
        v_M(x)=\tfrac b2 r^{-3}(3\theta\theta^{\mathsf T}-1)n .
$$
直接微分知二者无散。前者用球面反演，模恒为 $b r^{-4}$，因而
$$
          E_+(b)\le 3\int_1^\infty r^2 a(b/r^4)\,dr\le3a(b).       \tag{6}
$$
末步用 $a(0)=0$ 和凸性，故小密度即使有线性起步也可用。此式也证明 (1) 目标有界，紧性保证最小值达到。

作势
$$
      V_M(x)=(n\cdot x)\min(1,r^{-3}) .
$$
其梯度在球内是 $n$，球外为 $-2v_M/b$，球外平方积分为 $2\omega$。对 (5) 任一可行场有 $\int_{D^c}\nabla V_M\cdot v=-\omega b$，由紧支截断和平方可积即得。因此
$$
       E_-(b)\ \ge\ b^2/(4c_e^2),
$$
因为 $a(b)\ge b^2/(2c_e^2)$。这给非零磁均值的严格附加代价。

若 $\sigma=c_e^2 w_{t+}>0$，则
$$
       E_\pm(b)\sim\frac{b^2}{4\sigma},\quad
        a_D(b)\sim \frac{3b^2}{4\sigma},\qquad
           g_D(h)\sim\frac{\sigma h^2}{3}.                         \tag{7}
$$
事实上由[恒源的精确二次项 (1)、(2)](../guard/equality.md#结论)，$a(b)\sim b^2/(2\sigma)$ 且以此二次函数为全局上界。代入 $v_M$ 即得外部上界。反向以 $g(h)=G(t,h n)$，用配对 $-z\nabla V_M$ 得
$$
           E_-(b)\ge z b-\omega^{-1}\int_{D^c}g(z|\nabla V_M|).
$$
令 $z=b/(2\sigma)$，用 $g(h)\sim\sigma h^2/2$ 即得。因而任一恒源切态在 $b$ 小时的球内经验代价，首项是相应全周期代价的 $3/2$ 倍。若 $\sigma=0$，则 $a_D(b)/b^2\to\infty$，从而 $g_D(h)=o(h^2)$。
