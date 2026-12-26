# 外楔交半径上的解析向量

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的[非零全格距弱极限 W](../normalization.md)，记 $\alpha=2\Delta-1\in(0,1/2)$，$\nu=1-\alpha/2$。使用[抛物线的共同谱](../coboundary/order.md)和[外楔交的二次矩](../action/moment.md)。以下把一次质量空间嵌入完整磁空间的方式用一个上半平面解析向量表示。保留外楔交的零半径部分。

## 三种半径

在 $P_v>0$ 上去掉两对共同的 Weyl 变量，按[质量坐标](../action/radial.md#去掉横向坐标)写为
$$
       L^2(dp/p)\otimes L^2(dk)\otimes\mathcal K .
$$
物理质量算子记 $\mathsf M$。外楔交、内截锥的半径分别写成 $\widehat R,R$，模平移生成元为
$$
     \widehat Q=p(Y^2+\widehat R^2),\qquad Q=p(Y^2+R^2),
       \qquad Y=-i\partial_k,\qquad
          P_u=(k^2+\mathsf M^2)/(4p).
$$
$\mathsf M,\widehat R,R$ 只在 $\mathcal K$ 上作用，不要求三者对易。固定第一实磁分量，其一次空间在最后一个因子上由等距
$$
         I:\mathcal K_1=L^2(\mathbb R_+,m^{\alpha-1}dm)
                                      \longrightarrow\mathcal K
$$
嵌入，且 $\mathsf M I=I m$，含有界谱函数演算的交织。这份等距由两对共同酉群的交织给出，因一次空间的嵌入在另外两因子为恒等。记 $R_1=\sqrt{Z_1}$ 为[一次截锥的半径](../coboundary/collar.md#表示两个正量)。对于每个 $r>0$，
$$
           I\mathbf1_{[0,r]}(R_1)\mathcal K_1
               \subset\mathbf1_{[0,r]}(R)\mathcal K
               \subset\mathbf1_{[0,r]}(\widehat R)\mathcal K .
                                                                    \tag{1}
$$
第一项由[一次与全词的谱序](../coboundary/hardy.md#正性逐谱点成立)，第二项由[外楔交谱序 (3)](../action/moment.md#两个二次矩的谱序)。这两份包含都只要求分布函数按同一阈值比较。

精确伸缩在第一、二因子上按相应的物理动量同时改尺度，在 $\mathcal K$ 上留下酉群 $S_t$。具体可先用物理伸缩在 Weyl 变量上的作用除去 $p,k$ 上的通常伸缩，余者对两对 Weyl 算子都对易。于是
$$
     S_t^*\widehat R S_t=e^t\widehat R,\qquad
     S_t^*\mathsf M S_t=e^{-t}\mathsf M,\qquad
        S_t I h=I[e^{\alpha t/2}h(e^t m)] .
$$
前式也可直接用伸缩搬动每一相切楔及模群的唯一性，再减 $pY^2$。$R,R_1$ 同样按长度伸缩。

## 标量的一次坐标

定义酉对合 $\mathcal H_\alpha$，先在高斯上规定
$$
          \mathcal H_\alpha e^{-\beta m^2}
                    =(2\beta)^{-\alpha/2}e^{-r^2/(4\beta)}
                            \qquad(\beta>0).
$$
像与原来的标量积相同，均为 $\Gamma(\alpha/2)(\beta+\gamma)^{-\alpha/2}/2$，高斯族由 Laplace 唯一性全备。由[一次微分式 (3)](../coboundary/parabola.md#一次生成元)，$R_1^2$ 对应乘 $r^2$。确实高斯在微分算子上给
$$
    (-\partial_m^2-(\alpha-1)m^{-1}\partial_m)e^{-\beta m^2}
                        =(2\alpha\beta-4\beta^2 m^2)e^{-\beta m^2},
$$
送过 $\mathcal H_\alpha$，对 $\beta$ 微分即得 $r^2$ 的作用。高斯属于原算子域，可先作远处截断。其张成对乘 $r^2$ 是图核心，因为在权 $(1+r^4)r^{\alpha-1}$ 下仍有同一 Laplace 稠密性。

再设 $x=\log r$，把函数乘 $e^{\alpha x/2}$ 后记作 $h(x)$，一次空间变为 $L^2(dx)$。记原等距用该坐标读取为 $J$。在 $C_c^\infty(\mathbb R)$ 上，
$$
        R_1=e^x,\qquad S_t^1 h=h(x-t),\qquad
        \mathsf M_1^2=e^{-x}(P^2+\nu^2)e^{-x},\qquad P=-i\partial_x .
                                                                    \tag{2}
$$
第三式用 $\mathcal H_\alpha$ 的对合性把物理质量平方换成 $r$ 的同一微分式，随后作对数换元。它只在上述测试上规定微分表达，未把 $r=0$ 的边界条件改成另一个自伴扩张。记 $d(z)=z^2+\nu^2$。

## 有方向的嵌入

将 $\mathcal K$ 分为 $\widehat R>0$ 和 $\widehat R=0$，相应投影为 $P_+,P_0$。在正半径部分，$\log\widehat R$ 与 $S_t$ 的 Weyl 关系给出带重数的表示
$$
                \mathcal K_+=L^2(\mathbb R,dx;\mathcal V),\qquad
                   \widehat R=e^x,\quad (S_t h)(x)=h(x-t).
$$
零半径部分暂不改坐标。记 Fourier 变换为 $\widehat h(z)=(2\pi)^{-1/2}\int e^{-izx}h(x)\,dx$。则存在取值于 $\mathcal V$ 的全纯向量 $u$，满足
$$
 \boxed{\begin{aligned}
      \|u(z)\|&\le1\qquad(\Im z>0),\\
      \widehat{P_+ J h}(\tau)&=u(\tau)\widehat h(\tau)
                                               \quad\text{几乎处处},\\
      \|P_0 J h\|^2&=\int_{\mathbb R}
                        (1-\|u(\tau)\|^2)|\widehat h(\tau)|^2d\tau .
 \end{aligned}}                                                     \tag{3}
$$
$u(\tau)$ 为上侧边值。没有推出 $P_0 J=0$。

确实 $P_+ J$ 与平移交织，且由 (1) 把每个支在 $x\le a$ 的向量送到同一半轴。当 $a=0$ 时，对 $\Im z>0$ 的 Fourier 取值是连续泛函，范数 $(4\pi\Im z)^{-1/2}$。在这些输入上，$h\mapsto\widehat{P_+Jh}(z)$ 是左移半群的本征泛函，因而是 $h\mapsto\widehat h(z)$ 乘某固定向量 $u(z)$。逐分量用 Riesz 表示即可证明唯一性，核按负向移动 $b>0$ 时乘 $e^{iz b}$，除去 $e^{-izx}$ 便平移不变。比较两个取值泛函的范数得 $\|u(z)\|\le1$。固定一枚 Fourier 取值非零的输入即得局部全纯性。平移给全部上端有界的输入相同结论。特别对任意紧支 $h$ 和 $\lambda>0$，
$$
          \widehat{e^{\lambda x}P_+Jh}(\tau)
             =u(\tau+i\lambda)\widehat{e^{\lambda x}h}(\tau).       \tag{4}
$$
左侧在 $\lambda\downarrow0$ 时按 $L^2$ 收敛。取 $h(x)=\mathbf1_{x\le0}e^x$，分母无零，在每个有界区得到 $u(\cdot+i\lambda)$ 的 $L^2$ 边值。对每个分量由半平面有界调和函数的 Poisson 公式得
$$
               u(t+i\lambda)=\int P_\lambda(t-s)u(s)\,ds,\qquad
               P_\lambda(s)=\frac{\lambda}{\pi(s^2+\lambda^2)} .
$$
可先在高度 $\epsilon>0$ 应用公式，再送 $\epsilon$ 到零。向量积分同样成立，故在边值的 Lebesgue 点按范数收敛。这证明 (3)。

还有一个直接的读法。令 $\Im z>0$，取 $h_z(x)=\chi(x)e^{izx}$，$\chi$ 在 $x>x_0$ 恒一，且在充分负处为零。则
$$
            (P_+J h_z)(x)=e^{izx}u(z)\qquad(x>x_0) .               \tag{5}
$$
为核对符号，可先在 $x>x_0$ 对任意紧支向量测试 $g$ 配对。$(P_+J)^*g$ 支于同一右半轴。其 Fourier 变换在下半平面等于 $u(\bar w)^*\widehat g(w)$。具体地，(4) 给有界算子 $e^{\lambda x}P_+Je^{-\lambda x}$ 的 Fourier 乘子 $u(\tau+i\lambda)$。取伴随并在紧支测试上使用，即得所称的下半平面公式。将 $w=\bar z$ 代入就给 (5)。

## 质量差与零半径

对一次测试 $h$，在 $\operatorname{Dom}e^x$ 有
$$
 \begin{aligned}
    \|e^x h\|^2-\|\widehat R J h\|^2
       &=\int b_{\rm out}(\tau)
                |\widehat{e^x h}(\tau)|^2\,d\tau,\\
    b_{\rm out}(\tau)&=1-\|u(\tau+i)\|^2 .
 \end{aligned}                                                     \tag{6}
$$
由 (4) 及闭性即得。记[内截锥的质量导数乘子](../coboundary/parabola.md#结论)为 $b$。则
$$
   0\le b(-\tau)\le b_{\rm out}(\tau)
       = \int P_1(\tau-s)(1-\|u(s)\|^2)\,ds
           +\int P_1(\tau-s)\|u(s)-u(\tau+i)\|^2\,ds .             \tag{7}
$$
最后的等式是 (3) 和 Poisson 平均的方差公式。中间比较先对一次向量用 (1) 及尾积分。质量导数的范数等于一次半径的范数，且导数像稠密，见[质量导数的等距](../coboundary/collar.md#伸缩平均)。故从 $e^x h$ 到原质量导数的映射是酉的，按 (2) 中平移 $h(x-t)$ 及质量坐标的平移 $g(\log m+t)$，在 Fourier 端只把频率反号并乘一模函数。用 (6) 即得逐频比较。

因此在 W 下若非共形，由[整锥的严格角差及高频下界](../coboundary/mellin.md#结论)，(7) 右端在每个 $[-2T,-T]$ 上的积分下极限严格为正。第一项只看一次在外楔交零半径上的投影，第二项只看正半径通道的方向和模的变化。不能从嵌入等距直接将第一项删掉，也不能用 $b_{\rm out}$ 取代 $b$ 作反向判定。
