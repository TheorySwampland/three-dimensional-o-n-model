# 单侧的纵场和真实越面

**研究推导，待复核。** 取[单侧终端占时](cone.md)的 W、牛顿核、$N\ge3$ 与可积纪录。设 $D$ 是开坐标半空间，$S=\partial D$，$U$ 是另一开半空间，$\theta$ 为反射。非负光滑紧支 $g,h$ 支于 $D$，$h$ 不恒零。记
$$
     V=G(g,h),\qquad H=G(g,\theta h),\qquad C=V-H .
$$
场窗从 $h$ 一枚制作。令 $p=G_Dh$ 是 $D$ 的 Dirichlet 势，延零到另一侧。其面扫掠电荷为 $\sigma$，满足
$$
             -\Delta p/(4\pi)=h-\sigma,\qquad
             G(g,\sigma)=H .
$$
更具体地，若 $D=\{x_1>0\}$，则
$$
  p(x)=G*(h-\theta h)(x)\quad(x\in D),\qquad
  \sigma(dz)=\int_D\frac{x_1 h(x)}{2\pi |x-z|^3}\,dx\,dS(z).
$$
这是对镜像公式取内法导数再除以 $4\pi$。面电荷非负、总质量等于 $\|h\|_1$。

## 结论

下文构造光滑非负紧支 $p_\epsilon$，支于 $D$，趋近上述 $p$。纵场为 $tX_{f_\epsilon}$，$f_\epsilon=-\Delta p_\epsilon/(4\pi)$，实际桥不接纵源。记 $\mathcal A$ 为整条格步严格留在 $D_R$ 内，$\mathcal H$ 为触面事件。以 $\Gamma$ 表任意固定条额外普通桥，端窗皆为固定非负光滑紧支窗，各自在任一侧皆可。$q$ 为读完 $\Gamma$ 的末图。记
$$
  \mathcal L=\limsup_{\epsilon\downarrow0}\limsup_{t\to\infty}
                       \limsup_R ,
$$
其中最内先取热力学上极限。以下结论将 $\epsilon,t$ 两层上极限改成任意联合趋近 $(0,\infty)$ 也成立。为简写，场 $t f_\epsilon$ 略去。
$$
 \boxed{\begin{aligned}
    &\mathcal L\int
          \left|\mu^q_{gh}(\mathcal A)-C\right|\,d\Pi_\Gamma=0,\\
    &\inf_{v\in C_c^\infty(U),\,v\ge0}\mathcal L
               \int d\Pi_\Gamma\int_{\mathcal H} e^{-L(v)}
                                             \,d\mu^q_{gh}=0 .
 \end{aligned}}                                                      \tag{1}
$$
特别是原图中真实触面质量趋于 $H$。投掉任意固定条新增的 $g,h$ 留侧桥，每条只需乘 $C$，原表可一直保留任意有界筛选。这是针对指定纵场和其终窗的结论。

## 将负电荷放在面附近

取支于半径 $\epsilon$ 球内的非负光滑近似单位，先与 $p$ 卷积，再整体向 $D$ 内平移 $2\epsilon$。在半径 $1/\epsilon$ 球外作光滑截断，超过双倍半径为零，取截断函数 $\chi_\epsilon$ 非负、不超过一，导数有相应的缩放界。所得即 $p_\epsilon$。因 $G*f_\epsilon=p_\epsilon$，$v$ 支于 $U$ 时 $v p_\epsilon=0$。有
$$
                f_\epsilon=h-e_\epsilon+a_\epsilon,\qquad
                \|a_\epsilon\|_{L^1}\to0 ,
                                                                    \tag{2}
$$
其中 $e_\epsilon$ 为 $\sigma$ 同样卷积、平移和截断的结果，满足[终端面层 (3)](cone.md#末点趋向边界)。$h$ 的卷积平移误差在 $L^1$ 趋零。对 $p$，在远环带上函数值与一阶导数分别为 $O(|x|^{-2})$ 和 $O(|x|^{-3})$，这是镜像抵消，延零后弱一阶导数没有面质量。故截断引入的两项 $L^1$ 费用为 $O(\epsilon)$。

给定 $v$，写 $F_v^q(g,l)=\int e^{-L(v)}\,d\mu_{gl}^q$。由[负轴方程 (5)](../longitudinal/resolvent.md#给定额外整桥)和 (2)，
$$
       \limsup_R\int\big|F_v^q(g,h)-F_v^q(g,e_\epsilon)-C\big|
             \,d\Pi_\Gamma
              \le C_{\Gamma,g,v}/t+o_{\epsilon\downarrow0}(1).      \tag{3}
$$
这里 $t$ 前的常数不依赖 $f_\epsilon$。将末窗中 $a_\epsilon$ 放大到光滑非负上包络，$L^1$ 范数仍趋零，按[额外表估计 (4)](cone.md#给定额外普通桥)控制。$G(g,f_\epsilon)\to C$ 由 $p_\epsilon$ 在 $g$ 支撑上的一致收敛。代入该页 (3)、(4) 即有
$$
 \inf_{v\in C_c^\infty(U),\,v\ge0}
              \mathcal L\int\big|F_v^q(g,h)-C\big|\,d\Pi_\Gamma=0 .   \tag{4}
$$
可选同一列递增的 $v$，因 (3) 中余下的 $F_v^q(g,e_\epsilon)$ 非负且递减。全程没有将 $h-\sigma$ 本身当作正端窗，也没有求逆一份接近无穷的时间权。

## 从时间到格步

对任意固定场，原图有 $\liminf_R\mu_{gh}(\mathcal A)\ge C$。一法是给定周期镜面真实自旋，按[面上预测](../reservoir/defect.md#同一个有界密度)的条件协方差下界。该处的零场条件预测收敛，同样用于 $e^{tX_{f_\epsilon}}$ 乘 $1,Y_g,Y_h,Y_gY_h$，按[固定纵场下的预测](../polar/range.md#固定纵场下的预测)用逆矩界相除。纵场只在 $X$，两份横色磁窗给定面的协方差极限仍是 $C$。远处周期对面按[首触前缀](../reservoir/prefix.md#面上的向量)的热力学处理去掉。这里所有场参数都先固定，只需极限下界本身与场无关。

原图有
$$
         0\le\mu_{gh}(e^{-L(v)};\mathcal H)
                         =F_v(g,h)-\mu_{gh}(\mathcal A).
$$
先取 (4) 的空表情形，再以[额外表估计 (4)](cone.md#给定额外普通桥)把这份正误差转回任意 $\Gamma$，即得 (1) 第二式。第一式由 (4) 和三角不等式。取 $\Gamma$ 为空，定义 $A_R(\xi)$ 为给定两镜面真实自旋的留侧路径总质量。还得到
$$
                 \mathcal L\,\mathbb E_{t f_\epsilon}
                                     |A_R(\xi)-C|=0 .
$$
确实它逐图在上述条件协方差之上。按[不碰盒的配分消去](../polar/exterior.md)的同一论证，此时保留整个对侧的末图真自旋，也与原图相应边缘相差趋零于总变差，乘数为 $C$。

固定 $0\le l\le C_0h$，允许用 $l$ 替换普通桥末窗而保持纵场不变时，(1) 的第二式按正性保留。空表下第一式也成立，常数换成 $G_D(g,l)$。这是把 $h=l/C_0+(h-l/C_0)$ 分拆，两项都已有原图的条件协方差下界，且和取得等号。没有只由此推断附加任意 $\Gamma$ 后分拆项也分别取得等号。

## 有界盒内的时间结论

若 $D$ 为有界开直角盒，$U$ 为其闭包的外部，取 $p=G_D h$ 延零。仍有 (4)，此时 $p$ 本身已紧支。给出细节。把 $h$ 在各面作奇反射并周期延拓，因远离边界且均值为零，可按 Fourier 级数解周期 Poisson 方程，得光滑奇反射解。限于盒内有零边界，由最大值原理非负，延零后 $-\Delta p/(4\pi)=h-\sigma$，$\sigma$ 为各面的内法导数除以 $4\pi$，有界、非负，棱上无原子。可先以盒心为中心收缩一小比例，再用足够小的非负光滑近似单位卷积，让 $p_\epsilon$ 支于 $D$。体项在 $L^1$ 趋于 $h$，面项按[面层估计](cone.md#末点趋向边界)处理，故 (3)、(4) 照用，$C=\langle g,G_Dh\rangle$。

此推广只给外部占用势的递增极限。给定整个盒外真实自旋的磁预测不能直接由[整盒预测](../polar/box.md)的六个半空间取交得到，因此没有在盒内版本写下 (1) 的真实格步断言。半空间版本中，纵场在对侧的投影严格为零，故[完全留在对侧的路径](../longitudinal/shadow.md)不受它影响。(1) 所约束的两端却在纵场这一侧，这两句仍不能直接给出零场越面等式。
