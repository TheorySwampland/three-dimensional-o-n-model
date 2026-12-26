# 固定边重数的横向响应与长圈条件均值

**研究推导，待复核。** 任意有限零场铁磁 XY 图。这里的固定重数是在[有色表示](../endpoint/signed.md#带外腿的有色表示)中两层 $\alpha,\delta$ 共用的物理边副本总数。允许保留有限个原端点。即使固定重数后角积分不是概率，横向两点在非负重叠场下仍逐项不增于零场值。

## 固定重图

固定每边重数 $m_e$、有限个位置标签 $x_j$，写
$$
 I(F)=\int F(\varphi)\prod_j\cos\varphi_{x_j}
         \prod_{e=uv}(2\cos(\varphi_u-\varphi_v))^{m_e}\,
                                    \prod_x\frac{d\varphi_x}{2\pi}.
$$
置 $C_i=\cos2\varphi_i$、$S_i=\sin2\varphi_i$。则对任意位置表 $D$，包括有重复者，均有
$$
 \boxed{\quad
      I(1) I\left(S_z S_w\prod_{i\in D} C_i\right)
       \le I(S_z S_w) I\left(\prod_{i\in D} C_i\right).
       \quad}                                                       \tag{1}
$$
不要求左侧为正。因而 $\lambda\ge0$ 时
$$
          \frac{I(S_z S_w e^{\lambda\cdot C})}{I(e^{\lambda\cdot C})}
                     \le\frac{I(S_z S_w)}{I(1)}                     \tag{2}
$$
当分母非零。以下只需 $I(1)>0$ 的重图。

**证明。** 取两份同一重图的角变量 $\varphi,\varphi'$，作 $u=\varphi+\varphi'$、$v=\varphi-\varphi'$。乘积 Haar 测度仍为乘积 Haar 测度。逐边与逐端都有
$$
 \cos a\cos a'=\tfrac12(\cos(a+a')+\cos(a-a')) .
$$
所以原重图的两个权相乘在换元后是分配每个边副本和每个端给 $u$ 或 $v$ 的非负系数和。再按实两色展开每边，所有系数非负。在 (1) 左边减右边，保留第一份的 $\prod C_i$，其余新插入为
$$
 \begin{aligned}
     &\sin2\varphi_z\sin2\varphi_w-
                          \sin2\varphi'_z\sin2\varphi'_w\\
     &\quad=2\sin u_z\cos v_z\cos u_w\sin v_w+
                     2\cos u_z\sin v_z\sin u_w\cos v_w.
 \end{aligned}
$$
这里 $u,v$ 各自恰有一枚正弦端。每个 $C_i=\cos u_i\cos v_i-\sin u_i\sin v_i$。因每条实色边都添零枚或两枚正弦端，要积分非零必须在 $D$ 中选奇数次负项。其余单点角积分皆非负，故差非正。对 $D$ 用正指数系数求和即得 (2)。此处 $I(e^{\lambda\cdot C})\ge I(1)$ 也可由复角非负系数直接得到。未用一般的横向场单调性来处理不是概率的条件角积分。

## 未取到剂量标记的圈

仍固定 $m$，用 $\delta$ 的实色无向配对。外腿为第一色，闭圈各自分配两种颜色。单纯形份额及正场测度按[有色表示 (1)](../endpoint/signed.md#带外腿的有色表示)，场为 $\lambda\ge0$。取不同的 $z,w$，不在场的支撑上。记 $L_i(\gamma)$ 为开迹或闭圈在 $i$ 的单纯形份额，$b_\gamma=\sum\lambda_i L_i(\gamma)$。条件于 $m$，按该正场归一后，
$$
 \begin{split}
    0\le \mathbb E_{m,\lambda}
       \sum_{\ell\text{ 闭圈}} L_z(\ell)L_w(\ell)\operatorname{sech} b_\ell
        &\le\frac{I(S_z S_w e^{\lambda\cdot C})}{I(e^{\lambda\cdot C})}\\
        &\le\frac{I(S_z S_w)}{I(1)}
         \le\frac{I(e^{2\mathrm i(\varphi_z-\varphi_w)})}{2I(1)} .
 \end{split}                                                       \tag{3}
$$
第一式左端是未带剂量标记的同圈读数，亦上界 $\operatorname{sech}^2$ 的条件协方差项。

为看第一行，将 $S_i=2\cos\varphi_i\sin\varphi_i$ 放到一个配对段上，颜色在这里交换。按[同一批切口](../endpoint/signed.md#与复荷切口的同一测度)，每枚位置标记的单纯形因子仍为原份额，二色变换把带标记的一段切成两段，段长先按单纯形条件比例均匀分配。两枚标记必须同处一条线。若位于一条开迹，则两标记间变为第二色，两侧仍第一色，指数因子始终正。若在一条闭圈，两段的剂量各为 $u,v$，两种颜色求和所得因子相对于未插入时为 $\cosh(u-v)/\cosh(u+v)\ge\operatorname{sech} b_\ell$。纯空位不可能连接两个不同点。也可以先展开全部剂量标签，在所选圈只保留两次变色之间的偶次及奇次带号指数和，再用 $\cosh(u-v)\ge1$。这给第一行。最后一式由正弦乘积及复 Fourier 系数非负得到。

## 条件均值的二阶无平方估计

设外端为[开迹证明](arc.md)中的单项式 $B$，$k$ 枚原腿的 $\alpha$ 符号固定为 $\sigma_j$，$A=\sum_j\sigma_j x_j$。用 $N_A(m)$ 表示对应 $\alpha$ 方向数。令
$$
 w(m)=Z_{\rm vac}^{-2}\prod_e\frac{(J_e/2)^{m_e}}{m_e!},\qquad
       d\pi(m)=w(m) N_A(m) I(e^{\lambda\cdot C}).
$$
此处 $Z_{\rm vac}$ 是单层零场配分。$m$ 依赖隐含在 $I$ 内。$N_A(m)\le 2^k I(1)$，因为 $\prod\cos\varphi_{x_j}$ 的正负号选择中包含指定的一项。

取互离的两窗 $F,G$ 在剂量区外，记
$$
         c(m)=\mathbb E_{m,\lambda}
          \sum_{\ell\text{ 闭圈}} D_F(\ell)D_G(\ell)\operatorname{sech}b_\ell.
$$
由 (3) 对 $c(m)$ 的一个因子用零场上界，对另一个用正场横向上界并丢弃同号相位的减项，逐图得到
$$
 \begin{split}
  \int c(m)^2\,d\pi(m)
   \le 2^{k-2}\sum_{z,a,w,b} F_z F_a G_w G_b\sum_m w(m)
          I(e^{2\mathrm i(\varphi_z-\varphi_w)})
          I(e^{2\mathrm i(\varphi_a-\varphi_b)} e^{\lambda\cdot C}).
 \end{split}                                                       \tag{4}
$$
这里所有 $I$ 都取相同 $m$、相同原端表。把第一份用 $\alpha$、第二份用 $\delta$ 还原，右侧相当于一次原重叠正场，原外端各有 $\cos\alpha_x\cos\delta_x$，两个探针成为
$$
           e^{2\mathrm i(\alpha_z-\alpha_w)+2\mathrm i(\delta_a-\delta_b)} .
$$
在第一物理层，$z,a$ 均正而 $w,b$ 均负。在第二物理层，$z,b$ 正而 $w,a$ 负。第一层没有同窗短边，第二层每窗至多一条。故[正图二点界](../endpoint/positive.md#在正图上估计短边)只须分别对每个窗用一次原格二点行和，不要求二点有更高的一致可积幂。剂量真空也只付一次。

(4) 有两处限制。它控制给定 $m$ 后的条件均值，并未直接控制单个实际闭圈的二阶矩。将 $N_A$ 放成所有方向时，同一原端中不同腿可能取反号，故若还要令原端点裂及其余尺度比趋零，这些位置的费用需要另行处理。尤其不能由 (4) 直接替代[互补两端的全部迭代极限](../endpoint/transfer.md)。
