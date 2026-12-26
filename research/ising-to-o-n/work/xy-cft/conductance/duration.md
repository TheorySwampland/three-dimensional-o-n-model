# 全场实色开路按时间取样的总时间

**原格推导，待复核。** 考虑三维最近邻临界自由 XY，假设[非零磁场全格距极限](../normalization.md)。齐次正场 $h$，记
$$
    m=M(h),\qquad U=\langle\cos 2\theta_0\rangle_h,\qquad
    c_*a_s\le m\le\epsilon_0 a_s,
    \qquad b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle_0,
    \qquad d_r=b_r/a_r^2 .
$$
$a_r^2$ 为零场复二点轴值。常数 $c_*>0$ 固定，$\epsilon_0$ 如[整层定标](../arm/calibrate.md)，故 $U\asymp b_s\asymp m^2d_s$。

在有限等边环面以 $\mu_h=\mu_{hh,h}$ 记[两端均取全场的实色横向开路](../arm/pairing.md#一枚访问点)，包含两份场强。写 $T_x$ 为开路消耗的绝对时间，$D=\sum_x T_x$，$p_x=\sqrt{1-T_x}$。在余图读数、场与边中都计入振幅 $p$。按总时间取样的概率记为
$$
                d\pi_h=\frac{D\,d\mu_h}{2V U_V},
$$
$V$ 是点数，下标 $V$ 表有限图磁矩。归一因子由 $\int T_x d\mu_h=2U_V$。下文先对固定场和尺度送体积，再取场列。无需 $hms^3$ 的下界。

## 结论

对任意 $0<\zeta<(D_2-2\Delta)/D_2$，
$$
      \boxed{\qquad
         \limsup_V E_{\pi_h}
              \left(\frac{hmD}{U}\right)^\zeta\le C_\zeta .
                  \qquad}                                         \tag{1}
$$
这里 $\Delta,D_2$ 是[磁和二荷的指数](../pole/harmonic.md)。同一结论在按 $T_x$ 取样的路上成立，只要读数仍为总时间。事实上平移平均不改变 $D$。本页只用一个分数阶矩，不声称 (1) 可取 $\zeta=1$。

## 磁化损失的指数矩

以 $m_i^p(v)$ 记给定路的余图在场 $v$ 的磁化，$m_V(v)$ 为未削弱时的磁化，记
$$
        Z=\int_{1/2}^1 h\sum_i
                       (m_V(th)-m_i^p(th))\,dt\ge0 .
$$
则
$$
       E_{\pi_h}e^Z=4\frac{U_V(h/2)}{U_V(h)}\le4.                  \tag{2}
$$
确实在[实色路积分](../../lee/screen.md#正场统一衰减)中，把 $h$ 改成 $h/2$，两端给 $1/4$，余图配分比除以全图配分比给 $e^Z$。把 $D$ 乘在两种路的权上即可。末式由 Ginibre。

由 $m_V(th)\ge t m_V(h)$、$m_i^p(th)\le m_i^p(h)$ 及 $m_i^p(th)\le p_i m_V(th)$，有
$$
    Z\ge c h m_V(h)\max\left(
        D,\ \#\{i:m_i^p(h)\le m_V(h)/4\}\right) .                 \tag{3}
$$
第一项用 $1-p_i\ge T_i/2$。磁化的比值单调见[正场响应](../../lee/response.md)。

## 一枚标记附近的磁化

有限图上，对任一普通点 $u$，
$$
       \int T_x m_u^p(h)\,d\mu_h
               =2\langle z_x^2 z_u\rangle_h
               \le 2 U_V\,\frac{\langle z_xz_u\rangle_h}{m_V(h)}.
                                                                    \tag{4}
$$
等号是[切开一枚场路标记](../pressure/marked.md)后保留余图中的一枚普通腿。同号三腿都只能接到场端，指定 $x$ 两腿的路先取出，接回 $x$ 后就是所标的全场路。系数同 $\int T_x d\mu_h=2U_V$。不等式由[单腿反转](return.md#从场端到场端的开迹)，取 $A=2x,B=x$ 比较添加 $u$ 的两个配分比。

对 $1\le l\le s$，设 $Q$ 为边长 $l$ 的盒，$D_Q=\sum_{x\in Q}T_x$。称磁化下降到 $m_V(h)/4$ 以下的点为低点。若 $Q$ 中低点不足半数，记此事为 $E_Q$。由 (4) 和[同号二点上界](../antibubble/split.md)，
$$
    \limsup_V\int D_Q\mathbf1_{E_Q}\,d\mu_h
                          \lesssim l^3 U d_s/d_l .                 \tag{5}
$$
因为在该事件上 $Q$ 中的余图平均磁化至少为 $m_V(h)/8$，且 $d_s/d_j\lesssim d_s/d_l$ 对 $j\le l$ 一致。

另外对任意固定整数 $k\ge1$，
$$
    \limsup_V\int D_Q^k\,d\mu_h
                         \lesssim_k l^3 U(l^3 b_l)^{k-1} .         \tag{6}
$$
这是[奇数枚切口的局部时间矩](../pressure/visit.md#用奇数枚切口)的三维版。其证明中有场磁矩先在固定位置送体积，所以同样适用于环面，见[周期极限](frequency.md#扣除场端的电阻)。具体地，奇数个互距正比于 $l$ 的切口成本至多 $C_k U b_l^{k-1}$，因为交替号最后留两单位净荷。按原文的子盒细分吸收小距离组即可。偶数阶由邻近的两个奇数阶插值。

## 全图的求和

以边长 $l$ 的盒划分大环面，分不尽时边长取 $[l,2l]$ 的各整数。以下只用 $l\le s/4$。令 $H,z\ge1$。由 (5)、(6)，不论是低点不足半数或是 $D_Q>H l^3 b_l$ 的盒，它们合计时间在 $\mu_h$ 下的积分除以 $2V U_V$ 后，上极限至多
$$
                     C\,d_s/d_l + C_k H^{1-k}.                    \tag{7}
$$
余盒数至多为 $C Z/(h m_V l^3)$，用 (3)。故在 $Z\le z$ 时，余盒时间总和至多 $C H z b_l/(h m_V)$。若 $D$ 超过此界两倍，(7) 内时间已占 $D$ 的一半。由 (2) 可取固定 $C_0$ 使
$$
      \limsup_V \pi_h\{hmD>C_0 H z b_l\}
           \lesssim_k d_s/d_l + H^{1-k}+e^{-z}.                   \tag{8}
$$

选 $\nu>D_2$、$0<\alpha<D_2-2\Delta$ 和 $\omega>0$，满足
$\omega\nu<1$、$\omega\alpha>\zeta$。取小 $\varepsilon>0$ 使 $\omega\nu+2\varepsilon<1$。对充分大 $t$，若 $s t^{-\omega}\ge1$，在 (8) 用
$$
           l=\lfloor s t^{-\omega}\rfloor,\qquad H=z=t^\varepsilon .
$$
则 $d_s/d_l\lesssim t^{-\omega\alpha}$ 且 $b_l/U\lesssim t^{\omega\nu}$。取 $k$ 足够大，得到 $hmD/U>t$ 的概率至多 $C t^{-\omega\alpha}$。若 $s t^{-\omega}<1$，则 $t U\gtrsim t s^{-\nu}\ge t^{1-\omega\nu}$，用 (2)、(3) 即得更快的上尾。对每个固定 $h,s$，后两式还给出体积一致的指数尾，故可先在矩积分中取体积上极限。最后用 $\omega\alpha>\zeta$ 得 (1)。

## 一对普通位置的损失

上面使用磁化，也可以保留真实二点。写 $G(u,v)=\langle z_u\bar z_v\rangle_h$，$G^p$ 为余图中的同一读数，令 $P(x,v)=\langle\sin2\theta_x\sin\theta_v\rangle_h$。有限平移不变环面上
$$
     \boxed{\quad
        \int D\,[G(u,v)-G^p(u,v)]\,d\mu_h
                 \le 8\,m_V U_V/h .
             \quad}                                                \tag{9}
$$

固定 $x$。在 $\langle z_x^2 z_u\bar z_v\rangle_h$ 取出两枚 $x$ 标签都接场的部分，正给 $\int T_x G^p(u,v)d\mu_h/2$。余项只有一枚 $x$ 配 $v$，另一枚 $x$ 与 $u$ 配场的情形。先取 $x$ 的两条路，恢复 $u$ 的磁化至多为 $m_V$。合计两种指定方式和一对异号腿的系数二，得到余项至多 $4m_V B_x(v,h)=2m_V P(x,v)$，其中 $B_x$ 同[一枚访问点](../arm/pairing.md#一枚访问点)。再对调 $u,v$ 取平均，两份完整磁矩的平均由 Ginibre 下界为 $U_V G(u,v)$，故
$$
    \int T_x [G(u,v)-G^p(u,v)]\,d\mu_h
                  \le 2m_V[P(x,u)+P(x,v)].
$$
在 $x$ 求和后用平移不变性及整体旋转 Ward 公式 $h\sum_xP(x,v)=2U_V$，即得 (9)。
