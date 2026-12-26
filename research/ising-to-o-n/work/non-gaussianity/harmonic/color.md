# 各色重叠可以保留不同的虚相位

**研究推导，待复核。** 采用[补偿磁场的频率估计](frequency.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录及共同子列。在 $1\le k\le N$ 根轴上，写
$$
     x_j=\eta(M_j+M'_j)/2,\qquad H_j=\langle Y^j,(Y')^j\rangle,
     \qquad \mathcal C_j=H_j-x_j^2/\tau,\qquad W_k=\sum_{j\le k}H_j .
$$
对 $z\in\mathbb C^k,\ \xi\in\mathbb R^k$ 设
$$
     A(z,\xi)=\eta^k\mathbb E
              e^{W_k-\sum_j z_j\mathcal C_j+\mathrm i\xi\cdot x} .
$$

## 结论

每个固定 $D<\infty$ 都有 $c_*>0$，使每个固定 $p<\infty$ 满足
$$
 \boxed{\quad
   |A(\mathrm i\tau\zeta,\xi)|\lesssim_{D,p}(1+|\xi|)^{-p}
   \qquad (\zeta\in\mathbb R^k,\ |\zeta|\le D|\xi|,
                          \quad |\xi|\le c_*/\tau).
        \quad}                                                      \tag{1}
$$
这使得[径向整数定位](total.md)可以在每个颜色块单独进行，还能同时定位剩余轴的主磁读数。困难在于各色竖边强度不等时，沿任意一轴的 Lee–Yang 根乘积不能直接使用。以下只沿最强的轴移线。

## 不同补偿宽度的实轴夹逼

逐色应用[闭带估计 (2)](frequency.md#闭带上的边界导数)的张量平方和与差模式证明，可得
$$
                |A(z,\xi)|\lesssim1\qquad(0\le\Re z_j\le1).
                                                                    \tag{2}
$$
共同报告的主模式耦合仍是一，正交补的耦合分别是 $1-\Re z_j$。

取 $2\tau\le s=\min_j s_j,\ s\le s_j\le2s\le1/2$。定义
$$
 \begin{aligned}
    J_{\mathbf s}(u)
       &=\Big(\prod_j\sqrt{s_j}\Big)\mathbb E
             \exp\left\{\sum_j (1-s_j)H_j+
                       \sum_j s_j(2u_j x_j-u_j^2)/\tau\right\}.
 \end{aligned}
$$
全部宽度同为 $s$ 时写 $J_s$。对所有实 $u$ 有
$$
       2^{-k/2} J_{2s}(u)\le J_{\mathbf s}(u)
                  \le 2^{k/2}J_s(u),\qquad J_{2s}(u)\gtrsim J_s(u)^3 .
                                                                    \tag{3}
$$
取 $h=u/\eta$，先按 $h\cdot M$ 独立倾斜两层，层间作用为
$\sum_j(1-s_j)\langle Y^j-v h_j,(Y')^j-v h_j\rangle$。各系数的幂级数为同一张量的平方，其余因子除去前面的根号均不含 $\mathbf s$，故得两侧。又 $\log(J_s/s^{k/2})$ 关于 $s$ 凸，用 $s/2,2s$ 的弦及 $J_{s/2}\lesssim1$ 得最后一式。后者来自[同参复带 (4)](frequency.md#实耦合的复磁带)。

固定 $u$，置 $R_0=1+|u|$。按同参根乘积，写
$$
      \log J_s(v_0)=b_0+b_1 |v_0|^2-\sum_l d(\lambda_l |v_0|^2),
           \qquad d(t)=t-\log(1+t),
$$
其中 $|b_0|+|b_1|+\sum_l\lambda_l^2\lesssim1$。定义
$$
             L=R_0^2+\sum_l d(\lambda_l R_0^2).
$$
对实向量 $v_0$ 有
$$
 \begin{aligned}
           |\log J_{\mathbf s}(v_0)|&\lesssim L
                                        &&(|v_0|\le4R_0),\\
             \log J_{\mathbf s}(v_0)&\le C-c L
                                        &&(|v_0-u|\le R_0/4).
 \end{aligned}                                                       \tag{4}
$$
确实在正轴，$d(t)$ 不减而 $d(t)/t^2$ 不增。由 (3) 及根乘积给第一行。第二行在 $R_0\le2$ 时直接成立。否则 $|v_0|\ge R_0/4$，故有上界
$C+C R_0^2-c\sum_l d(\lambda_l R_0^2)$。与同参的实高斯上界 $C-c'R_0^2$ 按固定小比例平均即得。

## 只沿最强轴取复参数

取 $s_i=s$，固定其它实参数。定义一元函数
$$
               P(z)=J_{\mathbf s}(u+(R_0 z-u_i)e_i).
$$
所有竖边的第 $i$ 色系数均不小于其它色，真实作用满足[实铁磁图的锥条件](../../continuity/cone-source.md#实铁磁图)，其余轴可带实场。第 $i$ 轴同时反号不变，故
$$
        P(z)=P(0)e^{-\alpha z^2}\prod_l(1+\beta_l z^2),
                              \qquad \beta_l\ge0 .
$$
确实去掉补偿因子后是有界读数的一阶指数型偶整函数，零点在虚轴。记 $f(t)=\log P(\sqrt t)$。在 $|z|\le3$ 上有
$$
       \log |P(z)|\le f(0)+\Re(z^2)(f(1)-f(0))
                                   +C(2 f(1)-f(0)-f(2))\lesssim L .
                                                                    \tag{5}
$$
为证第一步，对每个 $b\ge0$ 用
$$
       \log |1+b z^2|-\Re(z^2)\log(1+b)
                \le C\log(1+b^2/(1+2b)).
$$
$b\le1$ 时左边至多 $C b^2$，用 $\log|1+v|\le\Re v+|v|^2/2$。更大的 $b$ 只需用 $C\log(1+b)$。逐根相加即得，最后用 (4) 第一行。

以 $u_i/R_0$ 为圆心，半径 $1/4$，取上半圆盘。直径上用 (4) 第二行，圆弧用 (5)。将半圆盘平移缩放成单位上半圆盘，在其中用调和函数
$$
                        h(z)=\Im\frac{2z}{1-z^2}.
$$
它非负，在直径内部为零，在圆弧上至少为一，且 $h(\mathrm i t)\le2t$。最大值原理给出在圆心向上固定充分小比例的半径内，$\log|P|$ 仍至多 $C-cL/2$。直径两端可取边界上极限，因 $P$ 连续且 $h\ge0$。下半圆盘相同。于是存在固定 $a>0$ 使
$$
        |J_{\mathbf s}(u+\mathrm i t e_i)|
                       \le C e^{-c' |u|^2}\qquad(|t|\le a).
                                                                    \tag{6}
$$
上界不依赖其它实场的取值。

## 虚偏移分开作，最后共同外推

记 $H=|\xi|$，取 $|\xi_i|\ge H/\sqrt k$，只需处理 $H$ 充分大。配方与移线给
$$
       |A(\mathbf s,\xi)|
         \lesssim\exp\!\left(-a H/\sqrt k+
                             \tau\sum_j\xi_j^2/(4s_j)\right)
                      \qquad(s_i=\min_j s_j).
$$
令 $d_*=L_0\tau H$，$L_0$ 固定充分大，$c_*$ 充分小使 $8d_*\le1/4$。取 $a_i=1,\ a_j=3/2$ 对 $j\ne i$。对任意 $d_*\le t\le 2d_*$，在实矩形
$$
                         |s_j-a_j t|\le t/16
$$
内满足上面的宽度和次序条件，故 $|A|\lesssim e^{-c H}$。

要给矩形中心加上各自的 $\mathrm i\tau\zeta_j$，逐个变量使用前节的半圆盘原理。每次取当前实区间为直径，圆弧上用 (2)，直径上已有指数小界。因 $\tau|\zeta_j|\le t D/L_0$，可令 $L_0\ge 128(D+1)$，每次传播至少保留一半的指数。逐个处理时其它尚未处理的变量仍可遍历各自实区间。经过固定 $k$ 次，有
$$
             |A(t\mathbf a+\mathrm i\tau\zeta,\xi)|
                          \lesssim e^{-c''H}
                        \qquad (d_*\le t\le2d_*).
$$
现在只把 $t$ 看成复变量。 $0\le\Re t\le1/4$ 有一致上界，并有[边界导数 (2)](frequency.md#闭带上的边界导数)同样的估计。确实 $\mathcal C$ 换成 $\sum a_j\mathcal C_j$，每项仍有任意固定阶同幂界，负半轴改用 $\Re t=1/2$ 的 (2) 付费。虚偏移不改变绝对值。应用[实缝与最后一段差分](frequency.md#在耦合变量开一条实缝)于这个 $t$，按 $d_*$ 缩放后从实段 $[1,2]$ 外推到零，即得 (1)。最后一步只做一次共同外推，避免每个变量分别支付靠近虚轴的损失。
