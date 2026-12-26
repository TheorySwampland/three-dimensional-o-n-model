# 同一凸输运中优先匹配互远区域

**有限维估计及条件应用，待复核。** 设几只互远盒内各有一组带噪声的有限磁窗，另有辅助读数，允许辅助读数穿过盒间空隙。将前面几组在二次输运代价中的权重放大，可比较送到这些位置的高斯坐标与逐盒算出的独立最优坐标。估计测的是普通真实概率。本节尚未把它提升到[第四外幂一阶矩](slice.md#输运一阶矩在稀有集上的质量)下的比较。

## 有限维形式

给定一份联合读数 $(X,Y)$，其中 $X=(X_1,\ldots,X_N)$ 总维数 $m$，$Y$ 维数 $n$，有二阶矩。每个 $X_i$ 是信号加方差 $\sigma^2 I$ 的独立高斯，且联合读数有光滑正密度。例如 $Y$ 也给独立高斯。令 $F_i$ 为将第 $i$ 个真实边缘送到标准高斯的凸梯度，$G_i$ 为逆。由[收缩性](../exit/monge.md#收缩及其逆)及线性换元，$\|DF_i\|\le1/\sigma$，$DG_i\ge\sigma I$。为使用所引增长界可取信号各坐标有某个正阶平方指数矩，常数不进入下面的估计。

对 $a>0$，把 $(aX,Y)$ 一并作标准高斯凸输运，得到 $(U,V)$，$U=(U_i)$ 对应放大的 $m$ 个坐标。记
$$
       d=W_2\left(\mathcal L(X),\bigotimes_i\mathcal L(X_i)\right).
$$
则
$$
 \boxed{\quad
   \sum_i E|U_i-F_i(X_i)|^2
     \le \frac{2}{\sigma}
          \left(\sqrt m\,d + \frac{\sqrt{n E|Y|^2}}{a}\right).
       \quad}                                                      \tag{1}
$$
除了高斯坐标的比较，同一实现也给
$$
        E\left|X-\big(G_i(U_i)\big)_i\right|
              \le C m^{1/2}
                  \left(\sum_i E|X_i|^2\right)^{1/2}
                   \left(\sum_i E|U_i-F_i(X_i)|^2\right)^{1/4}
                      \quad\text{当右端括号内的和不超过一}.          \tag{2}
$$

为证 (1)，写 $\nabla\psi_i=G_i$。强凸性给
$$
       \psi_i(U_i)-\psi_i(F_i(X_i))
          \ge X_i\cdot(U_i-F_i(X_i))
                             +\tfrac{\sigma}{2}|U_i-F_i(X_i)|^2.
$$
两项势的均值相同。任取运输 $X$ 到独立边缘乘积的最优耦合 $\widetilde X$。在给定 $X$ 后另行取 $Y$ 的原条件律。令 $\widetilde U_i=F_i(\widetilde X_i)$、$\widetilde V$ 为独立标准高斯。$(\widetilde U,\widetilde V)$ 是合格参考。由联合最优性，
$$
  E[aX\cdot U+Y\cdot V]
          \ge a E[X\cdot\widetilde U]
          \ge a\left(\sum_i E[X_i\cdot F_i(X_i)]-\sqrt m\,d\right).
$$
合并并对 $Y\cdot V$ 作 Cauchy 即得 (1)。

## 从高斯坐标回到原读数

下述论证对 $P=(F_i(X_i))_i$ 与 $U$ 只用各自分块的高斯边缘，不假定 $P$ 的各块独立。写 $G=(G_i)_i$，$W$ 为另加的独立标准高斯。卷积
$$
                    G_\epsilon(x)=E_W G(x+\epsilon W)
$$
未必在整个空间有统一梯度上盖。可改用 Ornstein–Uhlenbeck 平均
$$
             H_t(x)=E_W G(e^{-t}x+\sqrt{1-e^{-2t}}\,W)
$$
逐块计算。以下给出一项可直接控制两个端点的版本。记 $Z$ 是 $d_0$ 维标准高斯，$g$ 是该块的凸梯度，$r=(E|g(Z)|^2)^{1/2}$，有
$$
            E\operatorname{Tr}Dg(Z)
                      = E[Z\cdot g(Z)]\le \sqrt{d_0}\,r .
$$
积分分部可先用光滑大球截断，边界项由增长上盖趋零，左侧非负。将 $(Z,W)$ 正交旋转至角度 $\arccos(e^{-t})$，中间的高斯速度与当前位置独立。由 $Dg\ge0$，
$$
        E|g(Z)-H_t(Z)|\le C\sqrt t\,E\operatorname{Tr}Dg(Z)
                                 \le C\sqrt{td_0}\,r,\quad t\le1 .
$$
这里 $H_t$ 取该块。最后比较 $H_t(P_i)$ 与 $H_t(U_i)$ 时，不用在两点连线上取最坏梯度。两份高斯卷积核的 Hellinger 距离至多 $C|P_i-U_i|/\sqrt t$，把密度差写成平方根差乘和，再对 $g$ 作 Cauchy，得
$$
  E|H_t(P_i)-H_t(U_i)|\le
             C r\left(E|P_i-U_i|^2/t\right)^{1/2}.
$$
两个卷积核分别按各自真实边缘积分后皆是标准高斯。按块求和，记 $D=\sum E|P_i-U_i|^2$，取 $t=\sqrt D$，两端合计费用至多 $C\sqrt m\,\sqrt{E|X|^2}\,D^{1/4}$。$D=0$ 直接成立。

## 应用于磁窗

在[独立选位的真场上界 (2)](trajectory.md#同一真实场的远移)中取全部盒相同读法，半径为 $R_0$，间距至少 $4R$。记
$\delta=C N (R_0/R)^{1/2+\epsilon}$，取 $\delta\le1$。由该处的删边上盖，联合律和共同自由参考乘积的总变差至多 $C\delta$，真实边缘乘积与同一参考的差也至多 $C\delta$，后者对每处单独用一次删边比较。故
$$
         d\le C\left(E|X|^4\right)^{1/4}\delta^{1/4}.
$$
确实先作最大耦合，在不同事件上用 Cauchy，独立边缘的四阶矩至多 $E|X|^4$ 的固定倍数。于是当盒数、$m$、读数矩只由参数 $L$ 的固定幂控制时，先取 $R/R_0$ 充分大的固定幂，再按包括辅助报告在内的实际 $n,E|Y|^2$ 取 $a$，可将 (1)、(2) 压至任意预定负幂。辅助报告可读整条连接管道，只须在此几何下其费用仍为 $L$ 的固定幂。

上述次序允许 $a$ 很大，但(1) 的例外概率没有随 $a$ 无限变小。特别当 $a$ 本身被计入另一项输运估计的损失时，需要重新检查两个幂的先后。这里没有得到不同端盒在第四外幂测度下的同步分离。
