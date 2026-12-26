# 带一次高度权的真空向量给出中面乘法表示

**条件定理，研究推导待复核。** 取[正侧得分的迹公式](half.md)的条件。沿用[等时通量](flux.md)中的 $C,V,Q,\ell,c_0=3\lambda+\Delta$ 及 $F,G,f,g,A$。正侧体窗支在互离的正高度区间，可取空词。用 $\mathcal A\ge0$ 表[迹的二点系数](../separated/sensor-ward.md#伸缩与单磁腿)，故
$$
   \langle\theta(y)\theta(y')\rangle
                    =\frac{\mathcal A}{4}|y-y'|^{-6},
       \qquad y\ne y',\quad \theta=\operatorname{tr} T .
$$

## 结论

在 $z>0$ 的每个点 $(x,z)$，$\theta(x,z)$ 的反射向量是完整中面芽 $X$ 的二阶变量，记为 $u_z(x)$。任取 $0<\epsilon<1<R$，定义
$$
            v_{\epsilon,R}=-2\int_\epsilon^R\int_{|x|_\infty<R}
                                     z\,u_z(x)\,d^2x\,dz .
$$
则
$$
 \boxed{\qquad
 \begin{aligned}
       V(f,g)&=\lim_{\epsilon\downarrow0,\ R\uparrow\infty}
                      E[v_{\epsilon,R} f g],\\
       V(Af,g)=V(f,Ag)
             &=\lim_{\epsilon\downarrow0,\ R\uparrow\infty}
                      E[v_{\epsilon,R} A f g].
 \end{aligned}
 \qquad}                                                            \tag{1}
$$
各极限可独立趋向。$f,g$ 也可取互异正高度上的面磁词预测。若 $s>0$ 固定，只要补入的磁腿与其余同侧磁腿分离，$P_s(Af)$ 就可作正侧词预测使用。因此[通量分解 (7)](flux.md#乘法表示所会给出的式子)成为
$$
 \boxed{\quad
       \ell(fg,A)=2c_0 E[Afg]-
          \lim_{s\downarrow0}\lim_{\epsilon\downarrow0,\ R\uparrow\infty}
                 \frac{E[(\tau_s v_{\epsilon,R}-v_{\epsilon,R})
                                       (A_s-A)f\,(\tau_s g)]}{s}.
       \quad}                                                       \tag{2}
$$
$\tau_s$ 将相应中面读数平移到高度 $s$，$A_s=\tau_s A$。若在时间零有单腿 $A$，(1) 没有要求 $A\in\operatorname{Dom} H$。式 (2) 也未把时间极限与另两个极限交换。

固定 $\chi\in L^2(\mathbb R^2)$ 有界紧支，置
$$
       v_\epsilon(\chi)=-2\int_\epsilon^1\!\!\int
                           z\,\chi(x)u_z(x)\,d^2x\,dz .
$$
有精确的对数系数
$$
 \boxed{\qquad
      \lim_{\epsilon\downarrow0}
            \frac{\|v_\epsilon(\chi)\|_2^2}{\log(1/\epsilon)}
                   =\frac{\pi\mathcal A}{12}\|\chi\|_2^2 .
       \qquad}                                                      \tag{3}
$$
由[应力迹判据 (5)](../separated/sensor-ward.md#单个标量)，对任一非零 $\chi$，该比值的下极限为零等价于全磁场共形。这里没有从原格估计得到这一小量。

## 反射空间的实现

按[应力的多槽极限](../stress/trace.md#取常数项的近似)，可用支在正侧小球中的局部磁读数实现 $\theta(x,z)$ 的分离配对。这些读数投到完整中面后的 Gram 矩是与下侧镜像的真期望，因为给定 $X$ 后两侧独立。取两份不同精度的读数也有同一极限，故这些向量在 $L^2(X)$ 中 Cauchy。由二点和反射，
$$
        E[u_z(x)u_{z'}(x')]
                =\frac{\mathcal A}{4}
                         \big(|x-x'|^2+(z+z')^2\big)^{-3} .        \tag{4}
$$
这里 $|\cdot|$ 为欧氏范数。故向量在正高度连续，且 $P_s u_z(x)=u_{z+s}(x)$。对所有 $B\in L^p(X)$、$p>2$，$E[u_z(x) B]=\langle\theta(x,z)B\rangle$，按同文对分离真外测的收敛即可。前述有限截断积分都是二阶向量的普通积分。

## 上下两半的抵消

先取 $B=g$，或取 $B=A g$。在[半空间公式 (1)](half.md#结论)的正高度积分内，有
$$
 \begin{aligned}
        \theta^{\rm W}_{F B}(x,z)
                &=\theta^{\rm W}_{F A'\vartheta G}(x,z),\\
        \theta^{\rm W}_{(\vartheta F)B}(x,z)
                &= E[u_z(x) f B],
 \end{aligned}                                                       \tag{5}
$$
其中 $A'$ 分别为 $1$ 或 $A$。对分离点，先在正高度用上述局部磁近似，再按整面分隔即可。对于第一行中 $F$ 的磁腿处，接触项也有同样的分隔分解，余项由[融合后的可积性](../separated/sensor-ward.md#伸缩与单磁腿)处理。第二行在开正侧没有任何接触。

第一行乘以 $z$ 可绝对积分。无穷远用[应力的远端上界](../separated/moment.md#无穷远的估计)。若 $A'=A$，零面上的这枚磁迹亦用单磁腿融合，且它自己的接触被 $z=0$ 消去。两行之差乘以 $z$ 已有[中面和外圈的一致估计](odd.md#绝对收敛的意义)，故第二行乘以 $z$ 亦绝对可积。这样
$$
               R(F;B)=W_+(F A'\vartheta G)
                            -2\int_{z>0} z\,E[u_z(x) f B]\,d^2x\,dz .
$$
由[三个半空间通量 (4)](flux.md#三个半空间通量)在 $0+$ 的值，
$$
           C(f,B)=\langle JF,B\rangle-W_+(F A'\vartheta G).
$$
这一步在有 $A$ 时将它放在应力平面下方。两式合并，用 $Q(f,B)=\langle JF,B\rangle-R(F;B)$，得 (1)。另一侧的 $A$ 用通量交换差。代入[等时二次矩 (3)](flux.md#配对与结论)便得 (2)。

## 对数费用

按 (4) 及 Fubini，
$$
   \|v_\epsilon(\chi)\|_2^2=
       \mathcal A\int_\epsilon^1\!\!\int_\epsilon^1
                  z z'\,\langle \chi,k_{z+z'}*\chi\rangle\,dz\,dz',
       \qquad k_t(x)=(|x|^2+t^2)^{-3}.
$$
实 $\chi$ 取实内积，复窗用 Hermite 内积。$t^4 k_t$ 为总质量 $\pi/2$ 的逼近恒等核，故 $t^4\langle\chi,k_t*\chi\rangle\to(\pi/2)\|\chi\|_2^2$，且绝对值有同一上盖。取 $t=z+z'$、$u=z/t$ 后，$z z't^{-4}\,dz\,dz'=u(1-u)\,dt\,du/t$。$t\ge1$ 部分有界。在 $2\epsilon<t<1$，$u$ 的范围为 $(\epsilon/t,1-\epsilon/t)$，换为 $(0,1)$ 的误差积分有界。由 $\int_0^1 u(1-u)\,du=1/6$ 即得 (3)。

因此 $\mathcal A>0$ 时，即使先固定有限的切向支撑，也不能直接把这些截断向量当作有界二阶乘子。式 (1) 是对两端预测及一次触面乘法的弱表示；(3) 单独不给出 (2) 的消失。
