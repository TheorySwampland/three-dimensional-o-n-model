# 可积二荷纪录到普通磁端的跨距下界

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先送热力学极限。沿用[一色团簇的一访比较](../reconnect/cluster.md#结论)的 $z,V,\mu,A,B,D$，其中 $X=\sqrt2\,s^1,\ z=s^2+\mathrm i s^3$。写
$$
    g_r=V(0,r e_1),\qquad b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle,\qquad
    X_r=\sum_{Q_r}V(0,x),\qquad Y_r=\sum_{x\in Q_r}\langle z_0^2\bar z_x^2\rangle.
$$
下标为窗的 $X_f$ 指实色磁窗，下标为半径的 $X_r$ 指上式的和。无需 W。

## 结论

固定 $C_0<\infty$，取充分大的二进半径 $r\le s$，假设
$$
   Y_r\le C_0 r^3 b_r^2,\qquad X_s\le C_0 s^3 g_s .
$$
则对任意固定偶数 $p\ge4$ 有
$$
          \boxed{\qquad
              b_s\gtrsim_p b_r
                       \left(\frac {g_s}{g_r}\right)^{2(p-1)/(p-2)} .
                \qquad}                                            \tag{1}
$$
例如 $p=6$ 给出指数 $5/2$。中间各半径无要求。内端的第一个条件包含所有可积二荷纪录 $b_l\lesssim(r/l)^\rho b_r,\ 1\le l\le r,\ 1<\rho<3/2$。由[轴值和与盒内和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)，第一个条件也反过来给出 $b_l\lesssim(r/l)^{3/2}b_r$，因此可以在 $r$ 使用[宽纪录的普通比较 (1) 与一访下界 (2)](../twoplane/regular.md#结论)。

## 内外磁窗

$s/r$ 有固定上界时，由[宽纪录的固定倍率比较 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)即有结论。以下设 $s/r$ 足够大。取 $\lambda$ 为 $Q_r$ 上的均匀概率，取 $f$ 为 $Q_{C r}$ 上的均匀概率，$C$ 固定充分大。记
$$
            H_i(q,h)=\langle z_i^2\bar z_q\bar z_h\rangle .
$$
将上引一访下界中的厚壳平移到每个 $i\in Q_r$，并用普通比较，有
$$
      H_i(f,f)\gtrsim b_r g_r,\qquad V(i,f)\asymp g_r,\qquad
                            V(f,f)\lesssim g_r .                    \tag{2}
$$
普通项的下界只需在一枚以 $i$ 为心的 $r$ 级盒中求和。

取 $W$ 为 $3s e_1+Q_{\delta s}$ 上的均匀概率除以 $\sqrt{g_s}$，$\delta>0$ 固定充分小。由 $X_s$ 的假设及前引轴值和比较，$g_{\lfloor s/2\rfloor}\lesssim g_s$，再由轴向对数凸性得 $g_{3s}\asymp g_s$。于是
$$
             V(W,W)\lesssim1,\qquad V(i,W)\asymp\sqrt{g_s}
                            \quad(i\in Q_r).
$$
后者在轴点附近由[分离平移的反射差](../reconnect/product.md#任意两尺度的二荷下界)得到，取 $\delta$ 和 $r/s$ 充分小。该处普通二点的估计仅用正转移和轴值比较。

由[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)，在固定 $i$ 时 $V(i,\cdot)V(i,\cdot)-H_i/2$ 半正定。对 $f,W$ 用 Cauchy 及 $H_i(W,W)\ge0$，得到
$$
      \frac{H_i(f,W)}{2V(i,f)V(i,W)}
          \ge 1-\sqrt{1-\frac{H_i(f,f)}{2V(i,f)^2}}
          \ge \frac{H_i(f,f)}{4V(i,f)^2}.
$$
因此[一色团簇比较 (1)](../reconnect/cluster.md#结论)中的 $A\gtrsim b_r\sqrt{g_s}$，$B\lesssim b_r^2$ 由 $Y_r$ 的假设及固定倍率盒和比较。代入该式得
$$
             D=\tfrac12\int T(\lambda)^2\,d\mu_{WW}
                           \gtrsim b_r^2(g_s/g_r)^2 .               \tag{3}
$$

## 一访与固定高矩

同一条桥的两端都取 $W$。一访按外尺度估计，
$$
             \int T(\lambda)\,d\mu_{WW}
                  =\tfrac12\sum_i\lambda_i H_i(W,W)
                           \lesssim b_s .                          \tag{4}
$$
确实关于距 $i$ 恰为 $s/2$ 的第一坐标镜面作反射 Cauchy，内侧的二荷反射范数就是 $b_s$，外侧两枚 $W$ 的反射范数由普通四阶矩控制。这里没有要求 $b_{s/2}\lesssim b_s$。

任意固定偶数 $p\ge2$ 还有
$$
                      \int T(\lambda)^p\,d\mu_{WW}\lesssim_p b_r^p . \tag{5}
$$
令 $T_*=\operatorname{diag}(1,-1,0,\ldots,0)$，$Q=\sum_i\lambda_i s_i^{\mathsf T}T_*s_i$。在有限图按[原格点矩阵切口](../tensor/cut.md#原格点恒等式)的配对展开，
$$
               \int T(\lambda)^p\,d\mu_{WW}
                                  \le \langle X_W^2 Q^p\rangle .
$$
每个进入开路的标记给方向 $e_1$ 上的系数一，圈上有 $h$ 枚标记则给 $\operatorname{tr}T_*^h\ge0$。只留全部标记在开路上的项即可。说明同点标记的计数。全部标记有编号，即使位置相同也分别保留。缩回到原开路后，若在同一段时长 $t$ 的停留中要插入 $k$ 个指定标记，则每个次序的切口体积 $t^k/k!$，另有 $k!$ 种次序。每个插入又有两种槽口方向，正好抵消局部积分新增一对的 $1/2$。因此在每段仍给 $t^k$，对各次停留和标记位置求和就是 $T(\lambda)^p$。若有标记缩回成无边的圈，同样由迹知非负。这里只在有限图计算，沿偶周期取上极限即可。

最后用 Cauchy、[实轴磁窗的普通四阶界](../../continuity/real-wick.md)及[二荷自身的高矩 (1)](../../large-charge/tensorhardy.md#结论)，有
$$
        \langle X_W^2 Q^p\rangle
             \lesssim_p V(W,W)\big(\sqrt{Y_r}\|\lambda\|_2\big)^p
                    \lesssim_p b_r^p ,
$$
得到 (5)。令 $\delta_p=(p-2)/(p-1)$，(4) 与 (5) 的 Hölder 插值给
$$
                         D\lesssim_p b_s^{\delta_p} b_r^{2-\delta_p}.
$$
与 (3) 合并即为 (1)。
