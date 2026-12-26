# 单列弱场同阶时在真实邻温保留普通二点

研究推导，待复核。三维最近邻，固定 $N\ge3$。仅假定在一列 $t\downarrow0$ 上
$$
                 M_{\beta_*}(t)\le C_0 t^{5/11}.
$$
不要求[所有小场都有相同上指数](record.md)。写
$$
       M=t^{5/11},\qquad R=t^{-16/33},
       \qquad T_{\beta,h}(r)=\langle Y_0 Y_{r e_1}\rangle_{\beta,hX}
$$
为真实模型的一条横向轴值。$h=0$ 时指定偶周期极限。令 $\mu_{\beta,h}$ 为该轴值的指数衰减率，$X_l(\beta,h)$ 为同一单实分量在 $Q_l$ 的二点和。

## 两种场范围

任取固定 $B\ge1$。在所给列上，对全部 $|\beta-\beta_*|\le Bt$，$0\le h\le Bt$，以下任一情况可以使用。

* 若 $m_*(\beta)=0$，取 $D=\min\{1+\log_+(t/h),\log(2/t)\}$，在 $h=0$ 取第二项。
* 若 $h>0$，不限制零场磁化，取 $D=1+\log_+(t/h)$。

有常数 $c>0$ 及一枚 $s\asymp t$，对 $1\le r\le cR/D^2$ 的整数，
$$
 \boxed{\begin{aligned}
    T_{\beta,h}(r)&\asymp T_{\beta_*,s}(r)
                    \ \gtrsim\ (R/r) M^2,\\
    X_r(\beta,h)&\gtrsim (r/R)^2 R^{9/8},\qquad
                                  X_{\lceil R\rceil}(\beta,h)\lesssim R^{9/8},\\
    \mu_{\beta,h}&\lesssim D^2\log(2D)/R .
 \end{aligned}}                                                     \tag{1}
$$
$s$ 只随 $t$ 选择。最后一项在 $cR/D^2\ge8$ 时使用。因而在 $m_*(\beta)=0$ 时，包括左右两侧可能可和的温度，
$$
 \boxed{\qquad
     \frac{R^{9/8}}{\log^4 R}\ \lesssim X_{\lceil R\rceil}(\beta,0)
                    \ \lesssim R^{9/8},\qquad
        \mu_{\beta,0}\lesssim R^{-1}\log^2 R\log\log R .
      \qquad}                                                       \tag{2}
$$
若还知道 $\int_0^t M_\beta(u)\,du/u\le C_1 M$，则在该温度对全部场强可取 $D=1$。只假定单列同阶时没有使用这种积分条件。三、四分量在 $\beta_*$ 另有[零场三阶同窗](scale.md#三四分量的零场推论)。

## 压强半径内的真横向读数

由[弱场下界](../disorder/average.md)有 $M_{\beta_*}(t)\asymp M$。按[取样](shell.md#从热力学弱场取样)和[双端同阶 (2)、(8)](scale.md#选择两头)，对每个充分小的 $t$ 可在 $s\in[\alpha t,t]$ 找到至少 $c_1 R^3$ 个位移 $x$，$|x|_\infty\asymp R$，使
$$
             \langle\zeta_0^k\bar\zeta_x^k\rangle_{\beta_*,s}
                           \asymp M^{2k},\qquad k=1,2,3,             \tag{3}
$$
其中 $\zeta$ 由两根横轴组成。具体地，固定 $t$ 后有限周期上同时取场及位移集合；取子列使场收敛、集合不变。极限场严格正，局部收敛由正场唯一性得到。

取 (3) 中任一点，按最大坐标反射到轴，$T_{\beta_*,s}(\lfloor c_2 R\rfloor)\gtrsim M^2$。按[反射范数的尺度比较 (1)、(6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)向内传播，给
$$
          T_{\beta_*,s}(r)\ge c_3(R/r)M^2
                                      \qquad(1\le r\le c_2 R).
$$
这里有场态仍有全部空间反射正性、立方对称和[混合性](../sign/sharp.md#全自旋边缘的逐点比较保留横向指数率)，横向轴均值为零。谱锥只需用反射正性给出的统一常数。

由[两端传递](reach.md#两端都保留低阶荷)的方法，从 $s$ 到 $t$，再在 $t$ 处改温，最后变到 $h$，用 $k=1$ 得
$$
        \left|\sqrt{T_{\beta,h}(r)}-
                         \sqrt{T_{\beta_*,s}(r)}\right|\le C_B M D .
$$
中段可分成至多 $\lceil B\rceil$ 段，每段起点的 $M_\beta(t)\le C_B M$。前后变场可直接用[场速度](speed.md#齐次场的用法)，末段按两种场范围分别积分。取 (1) 中 $c$ 足够小就得到首行。

对 (3) 还可只移动小段，不向内缩。在 $|\beta-\beta_*|+|h-s|\le c_4 t$ 的真实正场，(3) **同一组位移**上的三阶双边界同时成立。确实 (1) 的卷积传递式，见[固定正场版本](reach.md#不截断的温度比较)，此时场和键两次合计的卷积参数至多 $C c_4 M$。先得各阶 $O(M^{2k})$ 上界，再反向用同一式，除主项外各项合计至多 $C c_4 M^k$。缩小 $c_4$ 即可。这里不对 $k\ge2$ 直接撤场。

## 盒和及轴质量

由[轴值与盒平均](../../../ising-to-o-n/work/large-charge/tensorhardy.md#轴值和与盒内和)，$X_r(\beta,h)\gtrsim r^3 T_{\beta,h}(r)$。这一步在正场使用单实轴的证明，见[正场条带](../pressure/strip.md#沿一条等增压线)。首行下界给 (1) 第二行左式。右式可同时覆盖两种场范围，甚至不需 $D$ 的控制。由增压 $P_\beta(Bt)\le Bt M_\beta(Bt)\le C_B tM$。对正场 $h$，在 $Q_{2\lceil R\rceil}$ 内另沿横轴加 $t$，以有场态作基准，[逐点棋盘](../sampling/sparse.md#在指定位置加场)给
$$
  1+c t^2 R^3 X_{\lceil R\rceil}(\beta,h)
        \le \left\langle\exp\left(t\sum_{Q_{2\lceil R\rceil}}Y_i\right)
                                                    \right\rangle_{\beta,h}
        \le \exp\!\left(C R^3[P_\beta(\sqrt{h^2+t^2})-P_\beta(h)]\right)
        \le C_B' .
$$
第一步用横向反射和非负性。中间在有场周期图上反射盒内新加入的单点权，铺满后的总场模为 $\sqrt{h^2+t^2}$。末步用 $R^3tM=1$ 和 $M_\beta(Ct)\lesssim_{B,C} M$，后者由对数比较及 $M_\beta(u)/u$ 不增。零场取同一个棋盘式即可。这样得到 $X_{\lceil R\rceil}\lesssim M/t=R^{9/8}$。

最后取 $r=\lfloor cR/D^2\rfloor$，轴向对数凸给
$$
      \mu_{\beta,h}
            \le \frac{\log(T_{\beta,h}(\lfloor r/2\rfloor)/
                                    T_{\beta,h}(r))}{r-\lfloor r/2\rfloor}
            \le \frac Cr\log\big(C'(R/r)^2\big),
$$
末步仍是轴值与盒平均及 (1) 首行。取 $h=0$ 并用普通盒和不减得 (2)。
