# 光滑加权的实际散度在空盒内有任意矩主项

**研究推导，待复核。** 按[真实梯度消元](../extended/history.md#真实格点散度的闭性尾)和[实际高度误差](../extended/truncate.md)在一个无非磁三次正底的基点 $Q$ 附近取晚段。$R=e^t$，$M=M(t)$，$a(t)=H_\nu(t)+\sigma(t)$ 如[相对壁矩](wall.md)。本页保留完全未切开的矢量臂在一阶的指数小量。取 $\nu$ 充分小后，这个量可比 $a(t)$ 的任意预定幂还小。

## 结论

任取固定 $1<p<\infty$。存在 $c,\beta>0$，随后 $\nu>0$ 可任意充分小。令 $e^{-\beta M}\le\lambda\le e^{\beta M}$，$r=\lambda R$，$\mathcal V_R$ 为原细网的三分量散度。对支在 $Q_{1/2}$、$\|U\|_{C^1}\le1$ 的三分量权，取
$$
              Z=r^{-3}\sum_{z\in\mathbb Z^3}
                   U(z/r)\cdot\vartheta_z (\lambda^4\mathcal V_R).
$$
对最近格点中心的任何平移亦同。有该 $4r$ 壁上的分解
$$
 \boxed{\quad
       E_\mu[Z\mid S_{4r}]=G+E,\qquad
       m_{4r,p}(G)\le C_p a(t+\log\lambda),\qquad
       m_{4r,1}(E)\le C_p e^{-cM}.
       \quad}                                                       \tag{1}
$$
可使 $G,E$ 分别在全格真律 $\mu$ 下中心化。这里 $m$ 仍取四倍自由盒。故当外测与 $S_{4r}$ 分开时可在真角配对中用两项本身。外测可以有任意多的读数。也可把 (1) 保持到另一个包含 $Q_{16r}$ 的自由参考中，按[一次切口](../stress/volume.md#一张切口的代价)只增固定倍。

## 保留矢量余项的原始指数

令 $Y=\lambda^4\mathcal V_R$，$l_m=r B^{-m}$，$1\le m\le n=\lfloor\epsilon M\rfloor$。这里 $B$ 用[标量臂](pile.md)的整数倍率，先取 $\epsilon>0$ 充分小，再取 $\beta$ 充分小。写 $\mathscr R^\nabla_l$ 为[实际梯度的投影余项 (2)](../extended/filter.md#同一组模板的两种消元)。则
$$
     m_{r,1}\big(\mathscr R^\nabla_{l_1}\cdots
                     \mathscr R^\nabla_{l_n} Y\big)\le C e^{-cM},
     \qquad
           m_{l_m,1}(Y)\le C B^{4m} a(\log l_m) .                  \tag{2}
$$
第二式即[改变半径](wall.md#改变半径)，或将网距改到 $l_m$ 单位后用该层速度。各 $\log l_m$ 距访问端点足够远，$M(\log l_m)\ge M/2$。第一式由[未切开的散度臂](../extended/truncate.md#真实散度臂)，具体地先在 $r$ 单位把实际细网改成相对网距 $e^{-\eta M}$ 的粗网。各中间输入的二阶费用至多 $C\exp(C_0\eta M+C_1(\epsilon+\beta)M)$，即所引[实际高度](../extended/truncate.md#把一次额外误差传到末端)。先选 $\eta$ 小于高度率所容许的固定倍，再取 $\epsilon,\beta\ll\eta$。逐次消元不改变离散闭性误差，粗细网差在各壁一阶、原网的闭性误差及回到原网的费用，均由[不同网距的比较](../copy/stress.md#逐尺度的自由壁界)和[整壁的无散式](../extended/curl.md#结论)上盖为 $C\exp(-c_0\eta M+C_2(\epsilon+\beta)M)$。因而按[矢量收缩 (2)](../extended/height.md#在全部真实前向段上)从最细的 $l_n$ 层起，末端一阶费用至多
$$
          C B^{-6\delta n}a(\log l_n)+ C e^{-c_3 M}.
$$
这里梯度消元始终操作在原读数上，未对壁预测反复取导数。$a$ 有共同上盖，故 (2) 首式成立。以上 $c$ 不需随 $\nu\downarrow0$ 缩小。

## 先传梯度，再移给权

把 $Y$ 写成 (2) 中的未切项与各
$$
                \mathscr R^\nabla_{l_1}\cdots
                \mathscr R^\nabla_{l_{m-1}}
                           (1-\mathscr R^\nabla_{l_m})Y
                        \qquad (1\le m\le n)
$$
之和。令 $X_m$ 表[单臂 (2)](pile.md#单臂)的最终标量列，以 $l_m$ 为最细起点，至 $l_1$ 消元，共 $m-1$ 次。按[梯度穿过投影 (4)](../extended/history.md#不升高能带的精确恒等式)，第 $m$ 项正好是
$$
             (\partial_i^{[r]} X_m)_i\, B^{3m} v_m ,
       \qquad
          v_m^+=B^{-4m}(C_{l_m}^+)^{-1}
                          \sum_i E_\mu[g_{i,l_m}Y_i],\qquad v_m^0=0 .
$$
因为 $l_m$ 单位的整体格差等于 $B^{-m}$ 倍 $r$ 单位格差。$\|v_m\|\le C a(\log l_m)\le C B^{\nu m}a(\log r)$，由 (2) 及有界的外行。梯度前的常数项自行消失。

在 $Z$ 的定义中把 $\partial^{[r]}$ 移给 $U$，权变成负的离散散度，模长至多固定数，支在 $Q_r$。给 $S_{4r}$ 的预测后，每一项由[空间平均 (2)](pile.md#单臂)上盖为
$$
                   C_p e^{-c_p m} B^{\nu m} a(\log r)
$$
的 $p$ 阶费用。取 $\nu\log B<c_p/2$，求和得 $G$。未切项在每个 $z$ 先投到 $z+S_r$，再到 $S_{4r}$，用 (2) 与条件 Jensen 合计得 $E$。$Y$ 和各离散梯度均值为零，故两项各自中心化。这证明 (1)。在此只控制乘有光滑空间权的和，没有将一枚点散度按同样的任意 $p$ 阶范数估计。
