# 改用荷二根处两条臂中较慢的一条

**研究推导，待复核。** 在[两次真空访问](root.md)的同一图和概率规范下，前一版的短段论证只要求两条臂中有一条早出界。这里反复将段缩到空间中部，允许改用两条臂的**较大**出界步数。得到一个不含角流谱的充分条件及其在 W 下的必要发散。

## 根的逆矩

$d$ 取二的非负整数次幂，考虑 $d\le |x-y|<2d$。记 $b_d^2=\langle z_0^2\bar z_{de_1}^2\rangle$ 为无限全格读数，记
$$
     d\lambda_{xy}=b_d^{-2} d_xd_y\,d\mathcal M_{xy},\qquad
                         M(r,d)=(r d)^{3/2}b_d .
$$
$\mathcal M_{xy}$ 是 $2x-2y$ 的两条有标签开链，半度因子和总质量界见[根步数低尾](root.md#一个根步数的低尾)，$\lambda_{xy}(1)\lesssim1$。对 $r\le d$，令 $H_x(r)$ 是两条链从 $x$ 到首次达到 $x+\partial Q_r$ 的步数之**大者**，$H_y(t)$ 在 $y$ 反读定义。$p>1$ 任意固定。置
$$
 \mathcal B_p(r,t,d)=
    \limsup_{\rm box}
       \sup_{x,y}
       \int\left(1+\frac{M(r,d)}{H_x(r)}\right)^p
           \left(1+\frac{M(t,d)}{H_y(t)}\right)^p d\lambda_{xy}.      \tag{1}
$$
上确界按上述端距，可限于 $x,y\in Q_{C R}$，与下文所测半径 $R$ 相配。$C$ 是足够大的固定常数。$r,t$ 同样取二的非负整数次幂。

假设 $b_d\lesssim b_{2d}$ 对所有正整数 $d$ 成立，这在 W 且无纯接触子列时由[两荷比较](../spectrum/transfer.md#普通二点与荷二的区间比较)给出。对任意固定 $0<\epsilon<1$，有
$$
 \boxed{\quad
   R b(R)\lesssim_{p,\epsilon} 1+
     \max_{1\le r,t\le d\le C R}
         \left(\frac{\min(r,t)}R\right)^\epsilon
                       \mathcal B_p(r,t,d).
       \quad}                                                       \tag{2}
$$
$b(R)$ 是[角流谱](amplitude.md)的量。若 W 且无纯接触子列，在[同一列上纪录](../spectrum/rank.md)上，由[角流电荷](charge.md)右边必须趋于无穷。这个结论同时允许下文[靠近原尺度的限制](#只看靠近原尺度的根)。

## 弦端中部的再选择

在[逐尺度多边形](polygon.md)的一个完整 $s$ 步内，对起点或终点仍取[端点短段](root.md#由两个短段控制弦数)，长距离 $s/8$，暂设 $s\ge32$。先固定对应另一个完整步的选段，使两短段中各取任一点，距离都至少为 $s/4$。还可以在选段之前，按两个完整步起点的距离加 $s$ 确定一个二进量 $D\ge s$，使任意两所选位置相距均在 $[c D,C_1 D]$。确实，起点相距至少 $4s$ 时取其距离的向上二进取整，否则取 $D=s$。因此实际端距所落的二进壳 $d$ 与 $D$ 只差固定倍率。

令 $M=M(s,D)$。在短段中固定一个坐标，必要时翻向，使两端该坐标差为 $s/8$。设初段为 $I_0$，$|I|$ 表其中按次序算的位置个数，包括两端。若 $|I_0|>M$，在整段每处放权 $1/M$，所得总权至少一。否则按下述规则递归。

第 $k$ 段 $I_k$ 两端的所选坐标差为 $4r_k$，$r_k=2^{-k}s/32\ge1$。取该坐标从左端值增加 $3r_k$ 的首次位置，再取此前最后一次增加 $r_k$ 的位置，截出二者之间的子段 $I_{k+1}$。这段两端的坐标差减半，且每个位置与 $I_k$ 的两端分别至少相距 $r_k$。写 $H_i(r)$ 为沿原圈从位置 $i$ 双向走出半径 $r$ 的两个步数之大者。若
$$
                       |I_{k+1}|\ge\delta |I_k| ,
$$
则在 $I_{k+1}$ 上每处放权 $1/H_i(r_k)$。这里 $0<\delta<1/4$ 是稍后选的小常数。每个 $H_i(r_k)\le |I_k|\le\delta^k M$，所以总权至少 $\delta$。若比较失败则继续。到 $r_k=1$ 时，即使比较失败，也有 $\delta^k M\ge1$，在 $I_k$ 上取任一点，以 $H_i(1)=1$ 支付。

因此短段费用可由圈上各位置的下列读数支付，
$$
    W(i;M)=\frac1M+
        \sum_{k:\ r_k\ge1}
             \frac{\mathbf1_{\{H_i(r_k)\le\delta^k M\}}}{H_i(r_k)} .
                                                                    \tag{3}
$$
取 $s<32$ 时只用一个端点及 $r_0=1$，$1/M$ 和 $\mathbf1_{H_i(1)\le M}/H_i(1)$ 至少有一项不小于一。这个分段法容许步列的驻留极不均匀。若空间中间部分只用了两端附近时间的极小比例，下一步的半径虽减半，允许的短时间却乘的是可任取很小的 $\delta$。

## 求和

将 (3) 用在两个选段上，按位置对求和。与[两次切开 (2)](root.md#两条同号开链)相同，只是此时取双向步数之大者，切开以后就是 (1) 的两个较慢步数。对给定 $D$，每一对位置只属于有界个步对。设
$$
             B=\max_{r,t\le d\le CR}
                     (\min(r,t)/R)^\epsilon\mathcal B_p(r,t,d).
$$
在一个实际端距壳 $d\asymp D$，有 $M(s,D)\asymp M(s,d)$，此处用固定倍率的荷二比较。由
$$
  M\frac{\mathbf1_{\{H_i(r_k)\le\delta^k M\}}}{H_i(r_k)}
       \le C\,\delta^{k(p-1)}2^{3kp/2}
                          \left(\frac{M(r_k,d)}{H_i(r_k)}\right)^p
$$
和 (1)，有
$$
 \int W(x;M) W(y;M)\,d\lambda_{xy}
              \lesssim_{p,\epsilon} M^{-2}\,B\,(R/s)^\epsilon .     \tag{4}
$$
这里及下式按格点盒上极限使用。事实上两个和按 $k,l$ 展开，$r_k,r_l$ 至少为 $c s 2^{-\max(k,l)}$。常数项可借用 $r_0$ 的一加型矩。选 $\delta$ 使 $\delta^{p-1}2^{3p/2+\epsilon}<1/2$ 即可求和。所有 $r_k$ 都不超过实际端距壳 $d$。

对 $x,y$ 求和，代入 $b_d^2/M^2\lesssim 1/(s^3 d^3)$，每个 $D$ 只对应有界个 $d$，得到
$$
   \limsup_{\rm box}\mathbb E_0\sum_\gamma N_s(\gamma)^2
       \lesssim B (R/s)^{3+\epsilon}(1+\log(R/s)).
$$
按[线积分 (4)](polygon.md#线积分)对平方根乘 $(s/R)^2$ 后求和，$\epsilon<1$ 保证几何可和，得到 (2)。

## 只看靠近原尺度的根

在 W 且无纯接触时，令 $A$ 如[八次幂上界](amplitude.md)，则 (2) 右边最大值的必要发散只需考察
$$
          \min(r,t)\ge R/(A\log(2+R))^{C_{p,\epsilon}} .
$$
事实上全格 $b_d\lesssim A d^{-3/2}$，且 $b_d\gtrsim (1+d)^{-C}$，后者由[两荷比较](../spectrum/transfer.md)给出。令 $Y=M(r,d)/H_x(r)$。由[根的低尾 (4)](root.md#一个根步数的低尾)和半度二次矩，对 $v\ge1$，
$$
             \lambda_{xy}\{Y\ge v\}
                    \le C\min(1,(2+R)^C e^{-c v^2/A^8}).
$$
只要取其中一条臂的短时间上界即可，$y$ 端同理。积分及 Cauchy–Schwarz 给
$\mathcal B_p\lesssim_p (1+A^4\sqrt{\log(2+R)})^{2p}$。故取充分大的 $C_{p,\epsilon}$ 即证。特别地所有尺度都至少为 $R^{1-o(1)}$。

这一页的条件只需稍高于一次的**联合**逆矩。比如若对 (1) 两个比值同时超过 $a,b\ge1$ 的质量有 $C(ab)^{-1-\eta}$ 上界，另有对应的单端上界，取 $1<p<1+\eta$ 即够。控制其中某条臂有时慢，或只证单端同样的幂次，均没有给出这里的联合界。
