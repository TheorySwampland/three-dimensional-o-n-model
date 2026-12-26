# 一个端点方向固定的斜边

**研究推导，待复核。** 在[射线切点](../entropy/ray.md)、[两翼](../entropy/wing.md)的自由 XY 真空和热迹前提下，让一根射线始终是原坐标方向，只改变另一根的方向。由固定边的切向来平移，另一端的角可以是锐角。

## 结论

设 $v_\theta=(\cos\theta,\sin\theta)$，$0<\theta<\pi$。从 $v_\theta$ 左转到负横轴，开角为 $\beta=\pi-\theta$。沿第一根射线从顶点走 $t$ 的量子单点条件熵增量，条件取开角中距顶点小于 $r$ 的点，记作
$$
         p_\theta(t;r)=p_{v_\theta,\pi-\theta}(t;r),\qquad
         p_\theta(t)=p_\theta(t;\infty).
$$
对任意 $0<\epsilon<\pi/2$，
$$
 \boxed{\quad \int_1^M\int_\epsilon^{\pi-\epsilon}
         \int_0^{c_\epsilon r}
                [p_\theta(t;r)-p_\theta(t)]\,dt\,d\theta\,dr
                    \le C_\epsilon(1+\log M).\quad}                  \tag{1}
$$
亦可把内外方向同时反射或以直角转动。这个结论只对斜边上的点积分，未对原坐标边上的点作同样断言。

更精确地记 $q=\sin\theta$，有绝对常数 $c>0$ 使
$$
 \int_1^M\int_0^\pi q^2
         \int_0^{c r}[p_\theta(t;r)-p_\theta(t)]\,dt\,d\theta\,dr
                    \le C(1+\log M).                                \tag{2}
$$
因而角度接近轴向时也有一份带权界。

## 水平平移

给定 $\theta$，令 $u=\cot\theta$。用高度 $R$ 的梯形
$$
      0<y<R,\qquad -(|u|+3)R<x<u y+z.
$$
$T_R(z)$ 表格胞平移平均后的熵。两条水平线固定，推动斜边时两端都沿固定射线滑动。中间有完整的宽 $3R$ 直段，所以[直线接触](../../ising-ii/template.md#中央含完整矩形的任意两翼)给
$$
         s(R)\le T_R'(0+)\le s(R)+C(R,R) .                          \tag{3}
$$
即使 $|u|$ 很大也没有乘上翼宽，因为只有一翼。$C(R,R)$ 在 $[1,M]$ 上的积分为 $O(1+\log M)$，$s(R)\uparrow s_*$。小于一的 $R$ 区间可用单点熵上界。

沿斜边从两个端点分别读前半段，记该点条件熵增量为 $h_0(t,R),h_1(t,R)$，无穷角增量为 $p_0(t)=p_\theta(t),p_1(t)$。由[活动边公式](../entropy/wing.md#只从移动边读数)，对几乎所有角度及 $R$ 有
$$
          T_R'(0+)=q\sum_{i=0,1}\int_0^{R/(2q)}h_i(t,R)\,dt .
$$
在这个范围内
$$
                0\le p_i(t)\le h_i(t,R)\le b_v(q t/2),
$$
其中 $b_v$ 是斜边内侧半圆盘的切点增量。因为到上下边的距离都至少是 $qt$，左边至少距 $3R$。两端采用同一条有向内侧半圆盘。以任一端点为原点，图形随 $R$ 增大穷竭相应的无穷开角。

对几乎处处的 $v$，$b_v$ 可积，由[方向平均](../entropy/ray.md#切点)及单点界即知。因此固定这些方向，沿 (3) 右端收敛于 $s_*$ 的 $R$ 列用支配收敛，得到逐方向公式
$$
                 q\sum_{i=0,1}\int_0^\infty p_i(t)\,dt=s_* .
$$
回代并用 $s(R)\le s_*$ 得
$$
          q\int_0^{R/(2q)}[h_0(t,R)-p_\theta(t)]\,dt
                \le C(R,R)+4\int_{R/4}^\infty b_v(z)\,dz .           \tag{4}
$$
尾部仍以半圆盘控制，故没有小开角的常数。

取 $R= q r /16$，整个梯形在距下端点 $r$ 内，$p_\theta(t;r)\le h_0(t,R)$。在两个变量上积分，$dR=(q/16)\,dr$ 再带来一个 $q$。将 $R$ 的积分扩大到 $[0,M]$ 后，(4) 右端尾项按方向平均的贡献至多
$$
         C\int_0^{M} z b(z)\,dz+
         C M\int_{M/4}^{\infty} b(z)\,dz
                    \le C'(1+\log M)
$$
由[两翼 (1)](../entropy/wing.md#结论)和[切点 (1)](../entropy/ray.md#切点)。这给出 (2)，可取 $c=1/32$。

## 端点比较

对于两份嵌套图形沿同一活动斜边的熵增量，若在端点有共同内角、较小者在端点附近的固定比例邻域中恰为此角，且较大者全部包含在相应无限角内，则沿这端读一段的切点差可用 (1)。精确地说，设邻域半径 $\lambda r$，交换尺度 $r\to\lambda r$ 后，读 $t\le c\lambda r$，法向速度至多 $C r$，斜边方向分布有有界密度且落在 $[\epsilon,\pi-\epsilon]$ 内，则该段对熵增量差的 $dr/r$ 积分为 $O_{\epsilon,\lambda}(1+\log M)$。其余位于活动边内侧有固定比例半圆盘的中段，直接用 $b$ 的积分。这里比较的是两个实际增量之差，没有把变化的开角在差式中直接替换为一个固定角。
