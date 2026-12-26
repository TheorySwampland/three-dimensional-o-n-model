# 从两团平均到任意同号点位

**研究推导，待复核。** 取[两团比较](upper.md)的模型、三个近纪录半径 $r,s,R$ 和 $2\le N\le4$。记 $P=x+x', Q=y+y'$，$F(P,Q)=C(P-Q)$。只要求
$$
        |x-x'|\le r,\quad |y-y'|\le s,\quad |x-y|\ge R,\qquad
                               r,s\le R/10 .
$$
则
$$
         \boxed{\qquad
               F(P,Q)\lesssim \frac{b_R^2}{d_r d_s}.
         \qquad}                                                    \tag{1}
$$
即使两团内任意一团的两点重合亦可。此处没有全历史增长的附加假设。所用有限分量额外输入只有[平面角内积 (4)](angle.md#两枚同号腿作中介)。在没有这一输入的模型，以下论证仍把同样的单团平均上界转成逐点上界。

## 一个反射平方范数

先设两团宽度都至多 $r$。令 $\sigma$ 反转第一坐标，$t\ge4r$ 是整数，置
$$
 N_r(t)=\max_{|p|\le r}
       F\big(0+p,\ te_1+(te_1+\sigma p)\big).
$$
$0+p$ 是原点和 $p$ 的两枚标签。$N_r$ 递减，因为固定 $p$ 后，关于 $x_1=r$ 作反射，所得是同一态向量对轴向正收缩的 $t-2r$ 次幂的矩。一般两团第一枚标签相距至少 $t$ 时，关于这两标签最大位移坐标的中垂面用反射 Cauchy–Schwarz 得
$$
                     F(P,Q)\le \sqrt{N_r(t)N_s(t)}
                     \qquad(t\ge4\max(r,s)).                        \tag{2}
$$
故只需证 $N_r(R)\lesssim b_R^2/d_r^2$。

在 $t\ge 256r$ 处，取定义 $N_r(t)$ 的两团 $P,Q$，把两团分别共同平移 $u,v\in Q_r$，则
$$
  |F(P+u,Q+v)-F(P,Q)|\lesssim (r/t)N_r(\lfloor t/32\rfloor).          \tag{3}
$$
这里 $P+u$ 表示平移整团，$Q+v$ 同。用[三向反射差](../../large-charge/oddchannel.md#普通二点的交换项有固定大小)处理两枚标签的乘积。沿 $e_1,e_1+e_2,e_1+e_3$ 分解 $v-u$，共 $O(r)$ 个单位步。每一段法向 $n$ 上两团基点的投影差至少 $t-O(r)$。把第一团基点移至零，取 $n\cdot z=\lfloor t/4\rfloor$ 作镜面，第二团留出 $\lfloor t/8\rfloor$ 步正转移。两个反射平方范数中的基点与其镜像的距离均至少 $t/16$，镜像保持团宽，故由 (2) 至多为 $N_r(\lfloor t/32\rfloor)$。再用 $\sup_{0\le\lambda\le1}\lambda^{\lfloor t/8\rfloor}(1-\lambda)\lesssim1/t$，累加即得 (3)。正转移的构造只用坐标和面对角反射，见[面对角反射控制误差](../../large-charge/pointprediction.md#用面对角反射控制误差)。

## 哪些距离需要保留普通锚点

令 $D_r=(r R^\rho)^{1/(1+\rho)}$。对 $K D_r\le t\le R$，$K$ 为充分大的固定数，及任意 $|w|\le C_2r$，有
$$
                         G(te_1+w)\asymp g_t .                       \tag{4}
$$
这里 $C_2$ 预先固定，足够覆盖[单团平均证明](upper.md#一枚真二荷控制一个普通双窗)中用到的所有盒，$K$ 可依赖 $C_2$。事实上，在 (3) 的证明改用单腿，代入普通轴值上界，得到
$$
     |G(te_1+w)-g_t|
          \lesssim_{C_2}(r/t)g_{\lfloor t/32\rfloor}
          \lesssim_{C_2} (r/t)(R/t)^\rho g_R .
$$
末步由[外纪录的普通增长 (1)](../../non-gaussianity/twoplane/regular.md#结论)。因 $g_t\ge g_R$，选大 $K$ 即可。

固定这种 $t$ 以及 $N_r(t)$ 中的任意两团，独立均匀抽 $u,v\in Q_r$。则
$$
         \mathbb E_{u,v} F(P+u,Q+v)
                      \lesssim (R/t)^{2\rho} b_R^2/d_r^2.             \tag{5}
$$
先固定一团。另一团在平移后两点各自的边缘由 $Q_{2r}$ 上的均匀律乘常数支配，位置可以相关。用 (4) 和[单团的四标签三角](upper.md#一枚真二荷控制一个普通双窗)，添入独立均匀第三点，把这对相关位置的均值控制为两次独立均匀平均的常数倍。于是可以按该文 (3) 及其后的有限和形式，把这一团的两根腿替换为固定有限个真二荷读数，支付 $C/d_r$。这里锚点单位 $A$ 取 $g_t$ 即可，它只出现在三角式的分母比。另一团重复同一论证。末项的真二荷二点至多为 $b_{\lfloor t/2\rfloor}^2\lesssim (R/t)^{2\rho}b_R^2$，最后一步只用 $B(R)\lesssim b_R$。这就得到 (5)。

## 反射差吸收

取固定大数 $m$ 使 $m-2\rho\ge2\rho(1+\rho)$，令
$$
                   L=\max_{4r\le t\le R}(t/R)^m N_r(t).
$$
若最大点 $t<KD_r$，由四标签上界和外纪录的普通增长，
$$
   L\lesssim (t/R)^{m-2\rho}g_R^2
            \lesssim_K (r/R)^{2\rho}g_R^2
            \lesssim b_R^2/d_r^2 .
$$
末步用 $b_R\gtrsim (r/R)^\rho b_r$ 和 $a_r\gtrsim g_r\ge g_R$。若最大点 $t\ge KD_r$，由 (3) 和 (5) 得
$$
                     L\lesssim b_R^2/d_r^2
                          + (r/t)\,64^m L .
$$
预先取 $K\ge256$，再使之足够大，因 $D_r\ge r$，后一项可以吸收。这里 (3) 的常数与 $K$ 无关。故 $N_r(R)\le L\lesssim b_R^2/d_r^2$。换 $r$ 为 $s$ 后用 (2)，证得 (1)。
