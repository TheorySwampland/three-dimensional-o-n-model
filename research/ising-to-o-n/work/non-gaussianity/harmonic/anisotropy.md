# 固定总方差的高斯实场在极点处须有指数大的压强差

**研究推导，待复核。** 接[去主模的全色报告](unseen.md)。这里比较两张相互作用相同的真实铁磁图，外场在各颜色上的强度不同。没有使用未接场核。各颜色都可以有非零实场。所得差值是 W 的必要条件，尚未取得排除它的上界。

## 结论

用[有限图列](unseen.md#设定)的 $Y_i=w_i s_i,K,v,M,P,d,\delta,\lambda,t,\gamma$，固定有限整数 $N\ge3$。特别 $Kv=v>0$，$\|v\|=1$，$\|K\|_{\rm HS}$ 有界，$d\to0$，
$$
     \sqrt{d\log(1/d)}\ll\delta\ll d^{1/3},\qquad
                         \gamma=1+(t-1)\delta .
$$
$t>0$ 固定。取任意固定实半正定色阵 $Q$，记 $u=\lambda_{\min}(Q)$，$\bar q=\operatorname{tr}Q/N$。对每个格点及颜色取独立标准高斯组成一张表 $\xi$。写
$$
  Z_Q(\xi)=\left\langle\exp\left\{
    \frac\gamma2 |M|^2+\sqrt\delta \,\xi:(P Y Q^{1/2})
             -\frac{\delta\bar q}2\sum_i w_i^2
                                  \right\}\right\rangle_0 .
$$
$Y$ 的每行是相应颜色行向量。下标零只在原图取期望。以 $c_N=N/(N+2)$ 记单点上界。则
$$
 \boxed{\qquad
  \frac d{\delta^2}\log\frac{Z_Q(\xi)}{Z_{tI}(\xi)}
       \ \ge\
       \frac12\big[t-1-u-c_N(\bar q-u)\big]_+^2-o_{\Pr}(1).
 \qquad}                                                          \tag{1}
$$
这里 $Z_{tI}(\xi)/\delta^{-N/2}\to1$ 依概率成立。比较也可用独立噪声，因为两个结论分别以概率趋一成立。$c_N$ 可在 (1) 中换成该张原图的
$$
       c_*=\frac18\sum_i w_i^2
                     \langle z_i^2\bar z_F^2\rangle_0\in[0,c_N],
                  \qquad z_i=s_i^1+\mathrm i s_i^2 .               \tag{2}
$$

例如取
$$
    Q=\operatorname{diag}\left(t-l,\ t+\frac l{N-1},\ldots,
                                             t+\frac l{N-1}\right),
                \qquad (N+2)/2<l<t .
$$
这时两图的减项完全相同，外场在每点各色的总方差相等。右边有严格正底 $\frac12(2l/(N+2)-1)^2$。可以先将 $t$ 取得任意大，使每个方向相对方差的改变量任意小，再固定 $t$ 取极限。另一个选择是保留 $r<N$ 根轴，每轴方差参数仍为 $t$，此时 (1) 右端在 $t>(N+2)/(N+2-r)$ 即为正，但要保留各自的减项。三维最近邻在偶周期磁化率端点、指定周期热力学极限、W 与可积二荷纪录下，可取盒里主特征向量，使用[前页结论](unseen.md#结论)的相同极限。

## 大场下要控制的二次式

整体转动后设 $Q$ 对角，首轴取最小特征值。加 $hM_1$ 的原图记为 $\langle\cdot\rangle_h$。取任意固定 $b>0$，记
$$
  a=h^2/2=b\delta/d,\qquad T=\sum_i w_i^2/N,\qquad
  V_Q=\operatorname{tr}(Q Y^{\mathsf T} P Y)-T\operatorname{tr}Q .
$$
有
$$
   \langle V_Q\rangle_h
         \ge -2a [u+c_*(\bar q-u)]-C_Q,\qquad
                         \|V_Q\|_{L^2(h)}\le C_Q a .               \tag{3}
$$
确实令 $D_j=\sum_i (Y_i^j)^2$，横轴均等，且
$0\le\langle D_1-D_2\rangle_h\le 2a c_*$ 由[两枚同号腿的比值及 (4)](unseen.md#原图实场)的证明。故
$$
    \sum_j Q_{jj}\langle D_j-T\rangle_h
                       =(u-\bar q)\langle D_1-D_2\rangle_h .
$$
再扣 $\sum Q_{jj}\langle M_j^2\rangle_h$。横轴二矩为 $\langle M_1\rangle_h/h\le1$，由共同转动；纵轴中心方差不超过横轴二矩，由[留有空轴的比较](../../continuity/real-wick.md#被标记的一条路)。这给出首式。

说明二阶控制，尤其不能用 $T$ 直接支付。记 $m_i=\langle Y_i^1\rangle_h$、$G_h$ 为横轴二点，(3) 所用范围内有
$$
       \|m\|^2\le h^2,\qquad
       \|G_h\|_{\rm HS}\lesssim (1+a\sqrt d)^2=o(a).
$$
第二项用[实场估计 (3)](unseen.md#原图实场)。先比较首轴与横轴 $j$，写
$$
    Z_i=Y_i^1-m_i+\mathrm iY_i^j,\qquad
    r_i=-\langle Z_i^2\rangle_h .
$$
$0\le r_i\le m_i^2$，由纵横协方差比较及未中心化的平方差非负。由[中心化单腿的实稳定式](../largefield/center.md#中心化单腿)，对两处 $i,k$ 有
$$
      |\langle Z_i^2\bar Z_k^2\rangle_h|
                          \le C(r_i r_k+G_h(i,k)^2) .              \tag{4}
$$
具体地用两枚 $Z_i$ 和两枚 $-\bar Z_k$ 的一次截取，各组同乘正权 $s$ 和 $s^{-1}$。所得实根多项式常数一，一次项零，二次项的绝对值至多
$s^2r_i+s^{-2}r_k+8G_h(i,k)$。比较四根负倒数的乘积与平方和即可，再对 $s$ 取下确界。两处同点也成立。对两根横轴用同样的复组合，两次自配都是零，原场在这平面外，仍有同样的稳定逼近。

将 (4) 求和，得 $\|\sum_i Z_i^2\|_{L^2(h)}\lesssim a$。把 $m_i$ 加回，只需 $\|\sum m_i Z_i\|_{L^2(h)}^2\le C\|G_h\|_{\rm HS}\|m\|^2$。故每一对 $D_j-D_k$ 以及每个 $D_j-T$ 的二阶范数为 $O(a)$。再用[中心腿的线性式 (3)](../largefield/center.md#同一图或两份独立图上的重叠)控制 $M$ 的四阶范数，即得 (3)。

## 在同一份噪声下换场

在 $h M_1$ 律上写
$$
      W_\xi=\exp\left(\sqrt\delta\,\xi:(PYQ^{1/2})
                     -\tfrac\delta2\|PYQ^{1/2}\|_{\rm F}^2\right).
$$
对 $A=1$ 和 $A=V_Q/a$ 都有
$$
          \langle A W_\xi\rangle_h-\langle A\rangle_h
                                         =o_{\Pr}(1) .             \tag{5}
$$
事实上左侧的二阶矩为
$$
   \left\langle A A'
           [\exp(\delta\operatorname{tr}(Q Y^{\mathsf T}P Y'))-1]
                                                \right\rangle_{h,h}
$$
其中撇号取独立同律副本。方括号在二阶范数趋零。将两层都居中时，[重叠估计](../largefield/center.md#同一图或两份独立图上的重叠)和 $P=I-vv^{\mathsf T}$ 给内积的 $p$ 阶范数至多 $C_Q p\|G_h\|_{\rm HS}$。同时
$$
       \delta\|G_h\|_{\rm HS}\to0,\qquad
       \delta\|P m\|^2\le 2\delta a^2 d\to0
$$
均由 $\delta^3/d\to0$。仅有一层的均值时用所引页的线性式，同样得到乘上 $\delta$ 后至多 $p\,o(1)$。按指数级数求和再用 (3) 和 Cauchy，得 (5)。

最后 $\gamma|M|^2/2\ge h M_1-a/\gamma$，故
$$
  \log Z_Q(\xi)
      \ge \log L(a)-a/\gamma
          +\log\langle W_\xi\rangle_h+
             \frac\delta2\,
                \frac{\langle V_Q W_\xi\rangle_h}{\langle W_\xi\rangle_h}.
$$
这里 $L(a)=\langle e^{hM_1}\rangle_0$，只用正实权的 Jensen。(3)、(5) 及 $\log L(a)\ge a-a^2d/2$ 使乘上 $d/\delta^2$ 后的下界为
$$
                 b[t-1-u-c_*(\bar q-u)]-b^2/2-o_{\Pr}(1).
$$
分母的结论由[极点先验报告](unseen.md#两个趋于纯噪声的试验)得出，$\log(1/\delta)=o(\delta^2/d)$。对 $b>0$ 优化，允许最后送 $b\downarrow0$。$c_*$ 随图变化时在任一收敛子列上优化即可。由此得到 (1)。
