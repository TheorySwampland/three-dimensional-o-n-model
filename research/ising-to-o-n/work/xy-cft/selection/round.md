# 两次平面反演读出圆盘的法向一阶变化

**平面公式的推论，研究推导待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 任一伸缩不动磁聚点，用[连续径向形变 (1)](direction.md#形变与结论)、[完整物理平面上的反演](../fixed/inversion.md)和下文所列直线式。只在形变的一阶弱极限使用直线式。下面先说明反演后向量必有有限物理能量，再处理反演中心恰在形变边界的情形。

## 平面输入

取 $P=\{(x,z):z<0\}$，$P_h(g)=\{z<hg(x)\}$，记 $K(O)=-\log\Delta_{\mathcal R(O),\Omega}$。写 $P_g^v$ 为[光面剖面 (3)](../pulserow/profile.md#仿射剖面和半侧模群)的生成元，$P_g^q=\Theta P_g^v\Theta$，$\Theta$ 为物理时间反演，$S_g=P_g^v+P_g^q$。有 $S_1=H$，$H$ 为物理时间平移的非负生成元，且对连续有界实剖面 $|S_g|\le\|g\|_\infty H$ 按两侧的形式界理解。由[两张光面切口 (1)、(2)](../membrane/graphlog.md#结论)有直线法向式
$$
         h^{-1}\big(K(P_h(g))-K(P)\big)[\eta]
                         \ \longrightarrow\ 2\pi S_g[\eta]        \tag{1}
$$
对有界一致连续实 $g$ 及 $\eta\in\operatorname{Dom}H^{1/2}\cap\operatorname{Dom}|K(P)|^{1/2}$ 成立。若实际图形由 $P_h(g\pm\epsilon_h)$ 夹住、$\epsilon_h\to0$，只须对两份固定 $g\pm\epsilon$ 用 (1)，再送 $\epsilon\to0$。

## 结论

取时间零半径 $r$、中心为零的盘 $D$，$n$ 为任一单位向量，$\tau$ 与之正交且长度一。对两个极点 $p=\pm rn$，分别取 $n_p=p/r$ 与任一相应切向 $\tau_p$。定义
$$
 \begin{aligned}
   \Phi_p(y)&=\left(
        {2r(y-p)\cdot\tau_p\over|y-p|^2},
               1+{2r(y-p)\cdot n_p\over |y-p|^2}\right),\\
   \omega_p(x)&={x^2-1\over1+x^2}\,n_p+{2x\over1+x^2}\,\tau_p .
 \end{aligned}
$$
由平面反演及相似变换，$\Phi_p$ 在平面网中有保真空酉实现 $J_p$。它将 $D$ 送到 $P$，将 $r\omega_p(x)$ 送到 $(x,0)$。取[方向式](direction.md#形变与结论)的 $O_h(f)$ 与同一份探针 $\xi$，以下把 $f$ 的自变量写为圆周单位向量。对所有连续实 $f$，
$$
 \boxed{\qquad
    \lim_{h\downarrow0}\frac{[K(O_h(f))-K(D)][\xi]}h
             =\frac{\pi}{r}\sum_{p=\pm rn}
                         S_{f\circ\omega_p}[J_p\xi] .
       \qquad}                                                       \tag{2}
$$
因此[一阶角测度](direction.md#形变与结论)唯一，表示式不依赖于用哪条直径的两端。特别
$$
        \frac{\pi}{r}\big(H[J_{rn}\xi]+H[J_{-rn}\xi]\big)
                              =\partial_r K(D)[\xi] .                \tag{3}
$$
矩阵元按极化读。实际弧管 $T_h$ 的长度为 $dh$、初切向 $e$ 时，[弧管与直管 (8)](direction.md#直管和弧管的同一阶)中的首项可用 (2) 取 $f(\omega)=d(e\cdot\omega)_+$，不再需要抽列。

## 从两根平行楔取得能量

记 $P_\delta=\{z<\delta\}$，先取固定 $\delta\in(0,1/4)$。由于
$$
             \Phi_p(y)_2=\frac{|y|^2-r^2}{|y-p|^2},
$$
$P_\delta$ 的原像是中心 $-\delta p/(1-\delta)$、半径 $r/(1-\delta)$ 的盘。因此 $\eta=J_p\xi$ 在两只楔 $P,P_\delta$ 的完整模对数上都有有限绝对一阶矩，由[热探针 (3)](../armmotion/heat.md#直到实轴)及固定平面酉。这里只要求原探针是所说的有限和。

设
$$
        W(t)=\exp(itK(P_\delta)/(2\pi))
                          \exp(-itK(P)/(2\pi)).
$$
由[物理楔模群的群律](../armmotion/boost.md#正确的群律)，用 $q=z-t_{\rm 时},\ v=z+t_{\rm 时}$ 的坐标约定，有
$$
       W(t)=U\big(\delta\sinh t,\,0,\,\delta(1-\cosh t)\big).
$$
$U$ 表时间、横向、纵向的平移。由[范数平方积分](../armmotion/moment.md#两根生成元的共同形式域)及两个绝对一阶矩，
$\int\|(W(t)-1)\eta\|^2t^{-2}\,dt<\infty$。用
$W(t)W(-t)^*=U(2\delta\sinh t,0,0)$
及三角不等式，右边一参数的相同积分在零附近也有限。以 $s=2\delta\sinh t$ 换元即得 $H[\eta]<\infty$。特别不需预设平面反演把时间光滑向量送到时间光滑向量。还得到
$$
               (K(P_\delta)-K(P))[\eta]=2\pi\delta H[\eta] .
$$
事实上在 $W(t)$ 的期望上取零点一次导数，两个因子的一次矩使乘积交叉项为 $o(t)$。平移一侧由谱锥及有限能量作支配收敛即可。相同计算也适用于小负 $\delta$。

## 两份在极点二次消失的高度

令
$$
             f_p(\omega)=\frac{1-n_p\cdot\omega}{2} f(\omega).
$$
于是 $f_{rn}+f_{-rn}=f$。只需分别在 $f_p$ 上计算，由[全部列的一阶可加性 (2)](direction.md#形变与结论)即可相加。这个权使形变在对应极点处二次消失。实际计算即使 $f$ 没有导数也成立。

在原边界上写
$$
     c=n_p\cdot\omega,\quad u=h f(\omega)/2,\qquad
                    y=(r+u(1-c))\omega .
$$
除去极点，像的第二坐标为
$$
       z=\frac{2ru+u^2(1-c)}{2r(r+u(1-c))+u^2(1-c)}
                              =\frac ur+O(h^2).
$$
若 $x_0=(\omega\cdot\tau_p)/(1-c)$ 是未扰动时的第一坐标，新的第一坐标满足
$$
       x-x_0=-x_0\frac{u^2(1-c)}{2r(r+u(1-c))+u^2(1-c)}
                                               =O(h^2)
$$
因 $|x_0|(1-c)\le1$。$g(x)=(2r)^{-1}f(\omega_p(x))$ 一致连续，故整个像边界满足 $|z-hg(x)|=o(h)$。在 $\Phi_p$ 遗漏的点 $(0,1)$ 附近恒为图形外部，因原片有界，那里没有额外边界。两份上下包络分别把整张平面的上、下远端留在外、内，因此像区域被 $P_h(g\pm o(1))$ 夹住。具体地，每一根竖线在上包络上方或下包络下方都不能再遇边界，且两极远处可由原盘的两份同心径向界或在极点处的二次消失直接判定。也可分别用两包络外侧的连通性和 $(0,1),(0,-1)$ 的归属。

取 $\eta=J_p\xi$ 应用 (1)，$\Phi_p$ 搬动模对数，得到 $f_p$ 的贡献为 $(\pi/r)S_{f\circ\omega_p}[J_p\xi]$。两极相加给出 (2)。取 $f=1$ 即 (3)，实函数的一般极化给全部交叉式。

## 反演后还能控制二次能量

上述 $\eta$ 实际属于 $\operatorname{Dom}H^2$。令 $K_0,K_\delta$ 表两只楔的完整模生成元各除以 $2\pi$。因对应的两个盘在 $\xi$ 上有[全部阶模矩](../armmotion/heat.md#直到实轴)，$\eta$ 在两只 $K$ 的二次域中。用上一节两个群的乘积在零作一次强导数，再取 $W(t)W(-t)^*$，得到
$$
        \eta\in\operatorname{Dom}H,\qquad
                        (K_\delta-K_0)\eta=\delta H\eta .
$$
说明如何取得二次域而不预设 $K_0 K_\delta$ 的交叉域。令 $T_L=H/(1+H/L)$。两只推进同样共轭平移谱，平移部分不影响。于是 $\|[K,T_L]u\|\le\|T_L u\|$，$K$ 为任一只。确实在谱 $(E,p)$ 上对 $E\cosh t\pm p_z\sinh t$ 作该有界函数并在零求导，绝对值不超过 $E/(1+E/L)$。导数对固定 $L$ 有界，保留 $K$ 的算子域，且同 $T_L$ 交换。故
$$
 \begin{aligned}
  \|T_L K\eta\|^2
   &\le \|K^2\eta\|\,\|T_L^2\eta\|
                 +2\|T_L K\eta\|\,\|T_L\eta\|\\
   &\le \|K^2\eta\|\,\|T_L H\eta\|
                 +2\|T_L K\eta\|\,\|H\eta\| .
 \end{aligned}
$$
由 $\delta\|T_L H\eta\|\le\|T_L K_\delta\eta\|+\|T_L K_0\eta\|$ 并吸收，$\|T_L H\eta\|$ 一致有界。送 $L\to\infty$ 即得。整套常数对紧位置族可共用，只需两盘的二次模范数上盖。

## 仅在后方取一枚极点

对短弧管可直接使用直线式的高阶误差。选 $p=-re$，初切向为 $e$，以 $\Phi_p$ 拉直。后方固定角邻域内边界始终不动。确实中心移过 $s e+O(s^2)$，在该邻域内各点的法向量同 $e$ 内积都小于 $-1/2$，原盘即为径向最大者。其余部分离极点有固定余量。故径向扰动的 $O(h^2)$ 余项在换图后仍只付 $O(h^2)$。具体地，令
$$
      f(\omega)=d(e\cdot\omega)_+,\qquad
      g(x)=\frac{1+x^2}{2r} f(\omega_p(x))
                     =\frac d{2r}(1-x^2)_+ .
$$
原边界的切向坐标误差至多 $O(h)$，换回 $h g$ 只付 $O(h^2)$，因 $g$ 是紧支 Lipschitz 函数。像区域于是由 $P_h(g\pm C h)$ 夹住。由[直线高阶界 (2)](../membrane/graphlog.md#结论)，(1) 对有界 Lipschitz 剖面有余项 $O(h\|(1+H)^2\eta\|^2)$，常数对 $g$ 加小常数后有界，故
$$
   \boxed{\quad
      [K(T_{2h})-K(T_h)][\xi]
             =\frac{\pi dh}{r}S_{(1-x^2)_+}[J_{-re}\xi]
                      +O_{\xi,r,d}(h^2).
           \quad}                                                   \tag{4}
$$
弧管取中心路径半径 $d$，直臂取同样位移长度。常数允许在半径紧集与有界平移、旋转下共用。上式先对单管用 (1)，再把 $2h$ 和 $h$ 两项相减。它控制的是**整份完整模形式**，不把在两个管之间改变归属的局部因子自动传到另一边。
