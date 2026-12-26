# 由反向支撑给出的逐点上盖

**研究推导，待复核。** 取[整锥辛补的反向支撑](reverse.md)的三维自由 XY、W 及符号。令 $\eta$ 为[外整锥模偏移的压缩律](../atlas/spectrum.md#两个切面的归一)在有限实轴上的边际，$d\rho(\lambda)=e^{-\pi\lambda}d\eta(\lambda)$ 为偶测度。$u(z)$ 为[外楔交的解析嵌入](../atlas/causal.md#有方向的嵌入)，$b_o(x)=1-\|u(x+i)\|^2$。记 $P_y(t)=y/(\pi(y^2+t^2))$。

## 结论

取
$$
         w(t,\lambda)=
       \frac{|1-e^{\pi(t+id)}|^2}
                {(1+e^{\pi t})(e^{-\pi\lambda}+e^{\pi(t+\lambda)})}.
$$
对每个 $x\in\mathbb R,\ y>0$ 有
$$
   \boxed{\quad
        \|u(x+iy)\|^2
         \ \ge\ \int_{\mathbb R}
             \exp\!\big((P_y*\log w(\cdot,\lambda))(x)\big)
                                            \,d\rho(\lambda).
          \quad}                                                     \tag{1}
$$
不需要 $\eta$ 为概率，也不要求其有矩。

特别，若外整锥的[图差常数](../modulus/sumrule.md#结论)
$\gamma_o=2\pi\int\lambda\,d\eta(\lambda)$ 有限，含义包括 $\eta(1)=1$，则
$$
             \boxed{\qquad
                   \lim_{|x|\to\infty}|x|\,b_o(x)
                                  =\frac{\gamma_o}{\pi}.
                    \qquad}                                        \tag{2}
$$
当 $\gamma_o=+\infty$，左端为趋于正无穷的通常极限。这里将[逐频下极限与整档极限](../atlas/lower.md#结论)的外楔交版本提升为完整逐点极限。尚未由 W 推出 $\gamma_o=0$。

## 整锥模共轭磁腿的谱权

由[未来锥一次模共轭](../modular/cone.md#未来锥的一次空间)的时间反演版本，过去锥一次模共轭 $j_1$ 将实磁点 $X$ 送至 $-X$ 的磁点乘 $e^{-i\pi\Delta}$，一次模半幂为 $e^{\pi D_1}$，其中 $D_1$ 是一次物理伸缩生成元。于是
$$
                       j\iota=e^{-\pi B_\infty}s\,\iota j_1 .      \tag{3}
$$
确实在一次过去锥实空间内，$s\iota\xi$ 在标准部分的实空间中，故
$$
       j\iota\xi=e^{-\pi K_\infty}s\iota\xi
                =e^{-\pi B_\infty}s\iota e^{\pi D_1}\xi .
$$
最后一步的联合谱合法，由 $D$ 与 $B_\infty$ 强交换及一次压缩为乘积谱。由详细平衡，
$\int e^{-2\pi\lambda}\,d\eta=\eta(1)$，
故 $e^{-\pi B_\infty}s\iota$ 在一次空间有界。两边按反线性延拓到实空间的复张成，再按连续性即得 (3)。

去掉 $p,k$ 槽，$j_1 J_W$ 留下 $e^{-i\pi\Delta}$ 乘横向反射，按[反向支撑的定义 (1)](reverse.md#结论)，$T_\theta$ 就是在 $J$ 左乘 $e^{(i\theta-\pi)B_\infty}s$ 所得的径向嵌入。此处 $J$ 表磁一次半径嵌入。用有界 Borel 函数 $h$ 取代 $e^{i\theta\lambda}$，令
$$
     T_+(h)=h(B_\infty)e^{-\pi B_\infty}s J,\qquad
     T_-(h)f=j_0 T_+(\widetilde h)\bar f,\qquad
                     \widetilde h(\lambda)=\overline{h(-\lambda)} .
$$
两个算子对 $h$ 都复线性。其平方范数和压缩满足
$$
 \begin{aligned}
     T_\pm(h)^*T_\pm(h)
                   &=\left(\int e^{\mp\pi\lambda}|h|^2 d\rho\right)1,\\
     J^*T_\pm(h)&=\left(\int h\,d\rho\right)1 .
 \end{aligned}                                                       \tag{4}
$$
直接按联合谱、偶性和 $J$ 保持实结构核对即可。以上也定义在两份加权 $L^2$ 的交中。

## 插入下半平面的标量外函数

由[半径平方上的 Hilbert 变换 (2) 与 (5)](reverse.md#结论)，
$$
       \mathcal T(h)=
          T_+(h)(1-i\mathcal L)/2 +T_-(h)(1+i\mathcal L)/2
$$
具有反向支撑。先取 $h(\lambda)=e^{i\theta\lambda}$，再对
$L^2(2\cosh(\pi\lambda)d\rho)$ 用这些指数的复线性包稠密性及 (4) 延拓。指数稠密性由有限测度的 Fourier 唯一性即得。$\mathcal T(h)$ 的输出没有零半径投影，在对数半径为下半平面有界全纯向量 $v_h$ 的边值乘子。由 (4) 和相反方向的支撑，
$$
       \langle u(\bar z),v_h(z)\rangle=\int h\,d\rho
                                       \qquad(\Im z<0).             \tag{5}
$$
实边值为该常数，左侧有界全纯，故恒等。

在实轴上，$(1-i\mathcal L)/2,(1+i\mathcal L)/2$ 的乘子由余切公式为
$$
               a(t)=\frac1{1-e^{\pi(t+id)}},\qquad b(t)=1-a(t).
$$
两项 $T_\pm(h)$ 向正半径投影后仍有各自的平移乘子，因交织伸缩。其范数上界由 (4) 给出。用
$p=(1+e^{\pi t})^{-1}$，向量和的平方以两项平方分别除以 $p,1-p$ 后相加上盖，得
$$
             \|v_h(t)\|^2\le
         \int\left(\frac{|a(t)|^2e^{-\pi\lambda}}p+
                   \frac{|b(t)|^2e^{\pi\lambda}}{1-p}\right)|h|^2d\rho
                  =\int\frac{|h(\lambda)|^2}{w(t,\lambda)}d\rho .   \tag{6}
$$
可先在参数 Hilbert 空间的可数稠密子集共同取边值，再由 (4) 的上界在同一满测集延拓。未要求 $T_\pm(h)$ 的零半径分量分别消失。

对每个实 $\lambda$，取下半平面的标量有界全纯函数 $m_\lambda$，使
$$
          |m_\lambda(x-iy)|^2
                      =\exp (P_y*\log w(\cdot,\lambda))(x).
$$
具体对有界实函数 $\frac12\log w$ 的 Poisson 延拓加调和共轭后取指数，共轭在 $-i$ 归零。$\lambda$ 在紧段时 $\log w$ 有共同界，所取函数关于 $\lambda$ 可测。给定紧支 $h\in L^2(d\rho)$，令 $h_z(\lambda)=m_\lambda(z)h(\lambda)$。它在前述参数图范数下有界全纯，故 $v_{h_z}(z)$ 有界全纯。实边可用 (6)，得
$$
                   \|v_{h_z}(z)\|\le\|h\|_{L^2(d\rho)}
                                            \qquad(\Im z<0).
$$
确实 $h_z$ 的边值由 Fubini 和支配收敛按参数范数取得，再用 $h\mapsto v_h$ 到有界全纯函数的一致界，在稠密子集先取固定参数边值即可。最后在 (5) 用 $h_z$ 并对紧支 $h$ 优化，得到 (1)。

## 贴近实边的单侧一阶展开

记 $X>0$。将 $\log w$ 写成
$$
   \log w(t,\lambda)
       =\log w(t,0)-\pi\lambda
             +\int_0^\lambda\pi
                  \big(1-\tanh(\pi(t/2+a))\big)\,da .
$$
$\log w(t,0)$ 在两端指数衰减且在实轴有界，故
$(P_1*\log w(\cdot,0))(X)=O_d(X^{-2})$。记最后的积分经 $P_1$ 卷积后为 $E(X,\lambda)$。则
$$
          |E(X,\lambda)|\le C|\lambda|/X\quad(|\lambda|\le X/4),
             \qquad X E(X,\lambda)\longrightarrow 2\lambda
                         \quad(\lambda\text{ 固定}).
$$
确实将 $1-\tanh(\pi(t/2+a))$ 换成 $2\mathbf1_{t<-2a}$，误差以 $-2a$ 为中心指数衰减，其卷积在 $|a|\le X/4$ 时为 $O(X^{-2})$。阶跃项乘 $\pi$ 后卷积恰为 $2\arctan(1/(X+2a))$。

当 $\gamma_o<\infty$，$d\eta_-(\lambda)=e^{-\pi\lambda}d\rho(\lambda)$ 为 $\eta$ 的反射概率，有绝对一阶矩。用 (1)，只保留 $|\lambda|\le X/4$，再用 $e^x\ge1+x$，得
$$
 \begin{aligned}
   \|u(X+i)\|^2
       &\ge\int_{|\lambda|\le X/4}
                 (1+E(X,\lambda)+O_d(X^{-2}))\,d\eta_-(\lambda)\\
       &=1-\frac{\gamma_o}{\pi X}+o(X^{-1}).
 \end{aligned}
$$
最后一步用支配收敛和 $\eta_-(|\lambda|>X/4)=o(1/X)$。由偶性即有 (2) 的上极限界。

下极限界不需要有限矩。按[同一竖线上的 Schwarz–Pick](../atlas/lower.md#从固定复角到高度一)对外嵌入 $u$ 原样应用，所需固定复角极限由[外贴边联合律](../atlas/spectrum.md#结论)给出，即
$$
  \liminf_{X\to\infty}X b_o(X)\ge
       \frac4\epsilon
        \frac{1-\sqrt{\int e^{-2\arctan(\epsilon)\lambda}\,d\eta}}
             {1+\sqrt{\int e^{-2\arctan(\epsilon)\lambda}\,d\eta}} .
$$
送 $\epsilon\downarrow0$，若 $\eta(1)<1$ 则右边趋无穷；若 $\eta(1)=1$，由详细平衡，负轴指数可积，正轴单调收敛，得下界 $\gamma_o/\pi$，包含正无穷。由此证得全部 (2)。

## 实边的零半径漏失

在几乎每个 $x>0$，(1) 还给
$$
   1-\|u(x)\|^2
          \le 1-\eta(1)+C_d e^{-\pi x/2}
                              +\eta([x/4,\infty)).
$$
确实用边值极限和 Fatou 得 $\|u(x)\|^2\ge\int w(x,\lambda)d\rho$。在 $\lambda\ge-x/4$，
$$
       e^{\pi\lambda}w(x,\lambda)
           =\frac{|1-e^{-\pi(x+id)}|^2}
                        {(1+e^{-\pi x})(1+e^{-\pi(x+2\lambda)})}
                      \ge 1-C_d e^{-\pi x/2}.
$$
只对这部分按 $\eta_-$ 积分即可。该界不要求零半径部分约化真实质量。
