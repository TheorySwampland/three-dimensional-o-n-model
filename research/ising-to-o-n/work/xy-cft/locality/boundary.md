# 非零最优表的球面临界正则性

**研究推导，待复核。** 在[最优表的 Hessian](hessian.md)的设定中，假设 $D=B_1(0)$ 的正预算 $A$ 处有非零特殊共形信息，取达到最高值的有限表 $F$。记
$$
       J=J_e(F)>0,\qquad C=F^*F,\qquad
       \lambda=\|B_F\|>0,\qquad W=F(I+C)^{1/2}.
$$
取 $b\in\overline D$，$t>0$，$r=e^{-t}$。记 $U_{t,b}$ 为以 $b$ 为心缩小的二点等距作用，
$$
        (U_{t,b}f)(x)=r^{\Delta-3}f((x-(1-r)b)/r).
$$
则有精确的一阶尖点
$$
       \boxed{\qquad
          \lim_{t\downarrow0}
          \frac{\|U_{t,b}W-W\|_{\rm HS}^2}{t}=\frac{2J}{\lambda}.
          \qquad}                                                  \tag{1}
$$
收敛关于 $b$ 一致。若在左侧差分的每一枚窗上再乘一枚固定 $a\in C_c^\infty(D)$，所得极限为零。也就是说，(1) 的能量只留在球面边界。特别任何非零最优表都不能在真实二点空间中多具有半阶平移导数。这里的结论依赖于最优表的存在和正值，尚未由这些边界限制排除正值。

## 尖点系数

设 $E=U_{t,b}F-F$。真二点范数下 $U_{t,b}$ 是等距映射，且 $\operatorname{ran}U_{t,b}$ 仍支在原球内。由[相似变换下的信息](finite.md#零值及几何)，有
$$
         J_e(F+E)=e^{-2t}J,\qquad
                       2\langle F,E\rangle_{\rm HS}=-\|E\|_{\rm HS}^2 .
$$
$E$ 在范数中趋零，对 $b$ 一致，先用固定光滑窗再逼近即可。在 $F$ 上梯度为 $2\lambda F$，二阶导数有界。故
$$
                    (1-e^{-2t})J\le C\|E\|_{\rm HS}^2 .
$$
特别 $\|E\|_{\rm HS}\ge c\sqrt t$。另一方面 $E$ 与每个固定光滑窗表的配对至多 $O(t)$，可将等距作用的逆放到固定的光滑窗上。故 $E/\|E\|_{\rm HS}\rightharpoonup0$，即使 $b$ 随 $t$ 变化也成立。

再按[Hessian (1)](hessian.md)用到二次 Taylor 项，紧余项在上述弱零列上给 $o(\|E\|_{\rm HS}^2)$，且 $\Sigma=\lambda C$。于是
$$
          (1-e^{-2t})J
              =\lambda\operatorname{Tr}[(I+C)E^*E]
                                           +o(\|E\|_{\rm HS}^2).
$$
右侧主项至少为 $\lambda\|E\|_{\rm HS}^2$，先得 $\|E\|_{\rm HS}=O(\sqrt t)$，再得 (1)。

## 边界以外

对每个 $H$ 支在一个固定的球内紧集上，都可在 $t$ 充分小时写成 $U_{t,b}H'$，$H'$ 仍支在 $D$ 内。对窗表变量微分恒等式 $J_e(U_{t,b}F')=e^{-2t}J_e(F')$，得
$$
      \langle\nabla J_e(F+E),H\rangle_{\rm HS}
                           =2\lambda e^{-2t}\langle F+E,H\rangle_{\rm HS}.
$$
再减原点处的一阶方程，展开梯度。因 $E/\sqrt t$ 有界弱趋零，紧余项在范数中为 $o(\sqrt t)$，由此
$$
           |\langle E(I+C)/\sqrt t,H\rangle_{\rm HS}|
                                      \le o(1)\|H\|_{\rm HS}.
$$
取实 $a\in C_c^\infty(D)$，代入 $H=a^2 E(I+C)/\sqrt t$，由局部乘子界该表有界。对 $V=E(I+C)/\sqrt t$，用[二点范数的紧交换子](compact.md#一列弱趋零的磁窗)，有
$\langle V,a^2 V\rangle_{\rm HS}=\|a V\|_{\rm HS}^2+o(1)$。
因此 $\|a E\|_{\rm HS}=o(\sqrt t)$，亦得到 $W$ 的同一结论。按局部二点质量的表示，(1) 中的全部质量极限均支在 $\partial D$，见[局部二点质量](diffuse.md#局部二点质量)。

## 平移及高频端

令 $\tau_h$ 为平移 $h$，范数取全空间真实二点单位。取 $b=h/|h|$、$1-r=|h|$，则
$$
   \|\tau_h F-F\|_{\rm HS}\le
            \|U_{t,0}F-F\|_{\rm HS}+\|U_{t,b}F-F\|_{\rm HS}
                            \le C\sqrt{|h|}.
$$
且有
$$
          \limsup_{h\to0}\frac{\|\tau_h F-F\|_{\rm HS}}{\sqrt{|h|}}>0 . \tag{2}
$$
否则取光滑紧支的近似恒等核 $\varphi_t$，$F_t=\varphi_t*F$，有
$$
        \|F-F_t\|_{\rm HS}=o(\sqrt t),\qquad
                           \|\nabla F_t\|_{\rm HS}=o(t^{-1/2}).
$$
后一式用 $\int\nabla\varphi_t=0$。$F_t$ 支在同一固定球内，故伸缩生成元的范数由 $C(\|F_t\|_{\rm HS}+\|\nabla F_t\|_{\rm HS})$ 控制，乘 $x_i$ 时只需加固定局部截断。沿等距伸缩积分 $t$ 长度，得 $\|U_{t,0}F-F\|_{\rm HS}=o(\sqrt t)$，违反 (1)。

记 $P_j$ 为真二点范数中的光滑二进环带分割。等价地，
$$
          0<\limsup_{j\to\infty}2^{j/2}\|P_j F\|_{\rm HS}<\infty .
$$
上界用环带乘子的逆变换积分为零及平移估计。若上极限为零，沿各频层用 $C\min(1,2^j|h|)\|P_j F\|_{\rm HS}$ 再求和，即违反 (2)。特别至少一枚窗不属于 $\dot H^{1/2-s}$，$s=3/2-\Delta$。这一结论与[所有角向导数存在](hessian.md#旋转作用)同时成立。
