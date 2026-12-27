# 原格正场盒推进一面的线性代价

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，无 W。以 $Z(u)=E_0\exp X(u)$ 表全格自由零场的第一色矩母函数。先对有限支撑及有限非负场强计算，硬钉取极限。记
$$
            I(u,v)=\log\frac{Z(u+v)}{Z(u)Z(v)} .
$$
所需的两点输入是 Ginibre 的增量正关联及[分离改动 (2)](../twoleg/pillar.md#分离改动的费用)。具体地，对非负 $u,v,w$，
$$
    0\le I(w+u,v)-I(w,v)
       =\log\frac{Z(w+u+v)Z(w)}{Z(w+u)Z(w+v)}
                             \le C T_0(\operatorname{supp}u,\operatorname{supp}v).
                                                                    \tag{1}
$$
$T_0$ 为在全格零场上两组各接成一端的硬钉曲率。$u$ 支撑直径至多 $C_0R$ 且离 $v$ 至少 $c_0R$ 时，右端有共同常数界。$w$ 的几何和强度均无限制。

## 结论

取三边长在 $[c_0R,C_0R]$ 内的轴向格盒 $B$，增大其中一面 $s$ 格，得 $B'$，$1\le s\le c_0R/8$。$v$ 为任意非负场，距 $B'$ 至少 $c_0 R$。对任意 $\lambda\ge0$ 有
$$
          \boxed{\quad
           0\le I(\lambda\mathbf1_{B'},v)-I(\lambda\mathbf1_B,v)
                        \le C_{c_0,C_0}\,s/R .
          \quad}                                                    \tag{2}
$$
允许 $\lambda=\infty$，此时在两次比值中用同向硬钉。常数与 $v$ 的大小无关。这给[多盒钉扎](pin.md)中的半径连续性一份原格模量，无需对极限场作伸缩。

## 两个相反面

设向 $e_1$ 方向增大。用 $B(x,y)$ 表右、左端分别向外推进 $x,y$ 格的盒，允许负数。取
$$
         m=\left\lfloor\frac{c_0R}{4s}\right\rfloor,\qquad a=ms .
$$
在矩形 $0\le x\le a$、$-a\le y\le0$ 上，所有格盒共有 $B(0,-a)$ 作内核，两端变化条带相隔至少 $c_0R/2$。令 $v^*$ 为 $v$ 沿 $0,s e_1,\ldots,(m-1)s e_1$ 的全部平移之和。每份平移都离矩形内的任一盒至少 $c_0R/2$。置
$$
 \begin{aligned}
       F(x,y)&=\log Z(\lambda\mathbf1_{B(x,y)}),\\
       G(x,y)&=\log Z(\lambda\mathbf1_{B(x,y)}+v^*),\\
       H(x,y)&=G(x,y)-F(x,y)-\log Z(v^*) .
 \end{aligned}
$$
$\Delta_x$ 表向右作步长 $s$ 的前差。由 (1)，$\Delta_x F$、$\Delta_x G$ 分别关于 $y$ 非减，故
$$
       \Delta_x H(x,y)\le
           \Delta_x H(x,0)+\Delta_x F(x,0)-\Delta_x F(x,-a).
                                                                    \tag{3}
$$
不要求三组场的混合三阶导数有符号。

取 $x=is,\ y=-is$，$0\le i<m$。每个 $B(x,y)$ 都恰为原盒的平移。以 (1) 的非负性将 $v^*$ 降至其中与该盒同步平移的那一份，知每项 $\Delta_x H(x,y)$ 至少为 (2) 中待估计的差。将 (3) 求和得
$$
 \begin{aligned}
        m\left(I(\lambda\mathbf1_{B'},v)-I(\lambda\mathbf1_B,v)\right)
        &\le H(a,0)-H(0,0)\\
        &\quad+F(a,0)-F(0,0)-F(a,-a)+F(0,-a).
 \end{aligned}
$$
首行由右端条带与 $v^*$ 分离，按 (1) 为 $O(1)$。次行由左右条带分离，内核上的场保留为 $w$，同样为 $O(1)$。$m\gtrsim R/s$，即得 (2)。这里确实用到了全格平移不变，两端的条带混合项都可在有限自由穷竭上先作界。

## 对完整远端真角和已有场

若另有非负场 $w$，连同所读的全部真角集合 $E$ 都离 $B'$ 至少 $c_0R$，记在场 $w+\lambda\mathbf1_B$ 下的 $E$ 边缘为 $\mu_B$。则
$$
               \frac{d\mu_{B'}}{d\mu_B}\le e^{Cs/R},
             \qquad
               \|\mu_{B'}-\mu_B\|_{\rm TV}\le C's/R .              \tag{4}
$$
确实外部相对密度在 $E$ 全正时最大，见[全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。此处对数为
$$
       I(\lambda\mathbf1_{B'},w+v)-I(\lambda\mathbf1_B,w+v)
            -I(\lambda\mathbf1_{B'},w)+I(\lambda\mathbf1_B,w),
$$
其中 $v$ 在 $E$ 上全钉。最后两项之和非正，前两项用 (2)。先对有限子记录取极限，再穷尽即可。若增加的薄层上只给一部分点场或只增到 $\lambda$ 以下，按 (1) 以整层的全增量上盖亦成立。这个论证没有对任意未对齐的角给出相反方向的密度比上界。

对一处离各源均有正比例间距的点读数，可先投到其自身周围固定比例的真壁，按[完整内壁上界](../aperture/kernel.md#两阶接线)有上确界 $C A_R$。因此 (4) 给磁化除以 $A_R$ 后的同阶 $O(s/R)$ 误差。多个互离盒逐个移面可用 (4)，其余各盒放入 $w$。

## 任意磁聚点

[固定盒的极限 (2)](pin.md#结论)以及[一盒强预测 (6)](pin.md#一盒强预测)由此对**任一磁聚点**均成立，连续场用实际列的 $A_R$ 单位，不要求伸缩不动。确实该文只在半径连续性 (4) 用到伸缩不变。对非负紧支外窗 $f$，固定有限 $t$，令 (2) 中的 $\lambda=t/(R^3 A_R)$，$v$ 为 $f$ 的原格逼近。对六面逐个移动，送格距到零，得到
$$
  \left|\log E_{P,t\mathbf1_{Q_r}} e^{X(f)}
           -\log E_{P,t\mathbf1_{Q_{r'}}} e^{X(f)}\right|
                  \le C |r-r'| .
$$
两盒及外窗间隙在同一固定几何范围内。送 $t$ 到无穷即得半径连续性，余下的壳上盖、双色 Fourier 比较及有界预测拼合逐步照用。更一般的长方体只须在放大时采用长方壳的对应屏蔽，本文关于连续极限只取立方体。
