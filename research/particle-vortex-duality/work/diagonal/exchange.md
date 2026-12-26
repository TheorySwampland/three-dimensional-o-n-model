# 一整段质量上的标量交换

**研究推导，待复核。** 取[质量半轴](segment.md#结论)的共同反项与子列。在原物理单位中记
$$
     \lambda=\sqrt{1-t/(4\kappa)},\qquad
     \mu=\sqrt{8\kappa},\quad
     G_a=(a^2-\Delta)^{-1},\quad
     B_h^\lambda=G_\lambda\operatorname{curl}h .
$$
以下推广[模长条件方差与三槽截肢](../gauge/amputation.md)到任意固定 $t<4\kappa$，同时允许 $t$ 在紧区间内变化。常数由[质量导数](segment.md#齐次响应的精度)直接给出，无须使用单独的反项有限部。

## 结论

对任意实 Schwartz 向量窗 $h,g$ 和实 $L^2$ 标量窗 $\varphi$，
$$
\boxed{\begin{aligned}
  -e^{-1}\operatorname{Cov}_t\big(Y(h)Y(g),T^\circ(\varphi)\big)
     &=4\lambda^2\big(B_h^\lambda\cdot B_g^\lambda,
                                    G_{\mu\lambda}\varphi\big)+o(1),\\
  e^{-2}\kappa_{4,t}(Y(h))
     &=12\lambda^2\big(|B_h^\lambda|^2,
                                   G_{\mu\lambda}|B_h^\lambda|^2\big)+o(1).
\end{aligned}}                                                       \tag{1}
$$
$e$ 表物理电荷。误差在任意固定 $t$ 紧区间、各允许聚点上一致。第二式可对四槽极化。第一式还可在 $\varphi$ 的 $L^2$ 单位球上一致取极限，见末节。

## 上界和子列

任给一列 $e\to0$，可再取 $\lambda\to\lambda_0>0$，允许停止高度 $i$ 固定。按[紧区间门槛](uniform.md)，[粗面的四阶展开](../gauge/classical.md#对真实聚点的推论)与[全实动量的四阶界](../gauge/harmonic.md#结论)均对这列一致。后者的谐波证明在新单位网格 $b=\lambda d_i$ 上，频率下界与帐篷密度只用 $b$ 的上下界。粗格相对位置带权求和用共同谱隙，交换核的指数尾由同一正质量的 Green 核及共同紧支窗保证。于是 $e^{-2}\kappa_{4,t}$ 的四线性型被固定 Schwartz 半范数控制。

对[网格原点平均](../gauge/envelope.md#按网格原点平均)，继续取任意固定步 $j$ 的较细高度。$b5^{-j}$ 仍在正紧区间，联合粗面公式误差对这列一致。平移网格原点、各分量作区间平均及两方向线性插值，再令 $j\to\infty$ 的证明不变。返回原单位时，$h_\lambda(x)=h(x/\lambda)$，
$$
     Y(h)=\lambda^{-3/2}Y'(h_\lambda),\qquad
     B_{h_\lambda}^{1}(x)=\lambda B_h^\lambda(x/\lambda),\qquad
                        (e')^2=e^2/\lambda .
$$
标量逆算子在相同伸缩下产生 $\lambda^2 G_{\mu\lambda}$。故
$$
       \limsup e^{-2}\kappa_{4,t}(Y(h))
          \le 12\lambda_0^2
            \big(|B_h^{\lambda_0}|^2,
                     G_{\mu\lambda_0}|B_h^{\lambda_0}|^2\big).
                                                                    \tag{2}
$$

记 (1) 第一行左端为 $K_{e,t}(h,g;\varphi)$。由[给定模长的正核 (3)–(5)](../gauge/amputation.md#模长固定后的正性)，它被固定 Schwartz 半范数及标量测试的 $L^2$ 范数控制。取一条共同弱子列得到三线性分布 $K$。其槽范数界为
$$
 |K(h,g;\varphi)|\le C
  \prod_{f=h,g}
     \big(|B_f^{\lambda_0}|^2,
                 G_{\mu\lambda_0}|B_f^{\lambda_0}|^2\big)^{1/4}
               \big(\varphi,G_{\mu\lambda_0}\varphi\big)^{1/2}.
                                                                    \tag{3}
$$
这里使用了[整段标量自由极限](segment.md#二阶响应给局部指数矩)。

## 支撑与齐次常数

在 (3) 取三个槽分别为 $(\lambda_0^2-\Delta)v,(\lambda_0^2-\Delta)w,(\mu^2\lambda_0^2-\Delta)u$，其中 $v,w,u$ 光滑紧支。为了在可变 $t$ 下用反射空间界，先在各个实际的 $K_{e,t}$ 中把这三个 $\lambda_0$ 全换成**该点的** $\lambda$。由上节的一致三线性型界，这不改变极限。

若任一矢量支撑可与另两槽由坐标面严格隔开，则该矢量槽的反射范数为 $O(e)$。由[二阶式 (9)](segment.md#齐次响应的精度)，自由部分在互离镜像上消失，反射范数平方只留 $O(e^2)$。另一个矢量与标量槽乘积的反射范数为 $o(1)$，因在独立自由极限中，矢量两侧的协方差为零，且联合四阶矩收敛。可用当前中心，普通均值无需另减。故 $K$ 在这个区域为零。

当标量在外，矢量乘积先扣均值，它的反射范数是 $O(e)$，用四阶界以及两种跨侧配对各有两个 $O(e^2)$ 的矢量二点。标量的反射范数为 $o(1)$，由其自由极限。故三槽截肢后只余全对角支撑。按[局部形式的伸缩证明](../gauge/amputation.md#局部形式)，(3) 在小尺度下给两矢量各付尺度的 $1/4$ 次，标量付 $1/2$ 次，大尺度下分别为 $-1/4,-1/4,3/2$。于是局部导数总次数恰为二。各矢量槽消去梯度，立方对称得
$$
         K(h,g;\varphi)
             =c\big(B_h^{\lambda_0}\cdot B_g^{\lambda_0},
                                         G_{\mu\lambda_0}\varphi\big).
                                                                    \tag{4}
$$

在两矢量均为上述截肢窗时，第一行的齐次积分 $\varphi=1$ 可逐盒取极限。对远盒，矢量中心化乘积的反射范数可关于紧邻两支撑的固定坐标面取 $O(e)$ 界。由共同隙传播到远盒，其余标量盒只用统一二阶界，故除以 $e$ 仍有统一指数尾。近盒用 (3) 之前的一致三线性界。取 $v=w$ 且旋度非零，由[齐次公式 (5)](segment.md#结论)，
$$
                   \frac c{\mu^2\lambda_0^2}
                           \|\operatorname{curl}v\|_2^2
                          =\frac1{2\kappa}\|\operatorname{curl}v\|_2^2 .
$$
于是 $c=4\lambda_0^2$。这一步不需沿所给 $\lambda$ 序列估计任何实际质量谱底。代回 (4) 给 (1) 第一行。对固定 $h$ 取 $\varphi=|B_h^{\lambda_0}|^2$，由[三倍方差下界](../gauge/amputation.md#三倍方差下界的饱和)和极限方差
$4\lambda_0^2(\varphi,G_{\mu\lambda_0}\varphi)$，得到恰与 (2) 相等的下界。旋度为零的情况由守恒直接成立。这样得到整段 (1)。

## 模长方向的二阶逼近

给定 $h$，写 $q=|B_h^\lambda|^2$，按实际 $\lambda$ 取值。记 $\mathcal R$ 为连续律中由 $T$ 生成的 $\sigma$ 代数。则
$$
   \boxed{\quad
      \left\|e^{-1}\left(
              \mathbb E_t[Y(h)^2\mid\mathcal R]-\mathbb E_t Y(h)^2
                    \right)+T^\circ(q)\right\|_2=o(1).
         \quad}                                                      \tag{5}
$$
这里仅条件于连续密度场。更直接地，对 $\mathcal R$ 中任意二阶变量 $F$，[模长条件不等式 (4)](../gauge/amputation.md#模长固定后的正性)由有界连续柱函数的稠密性给
$$
   |\operatorname{Cov}_t(Y(h)^2,F)|
             \le \sqrt{\kappa_{4,t}(Y(h))/3}\,\|F^\circ\|_2 .
$$
所以 (5) 第一项的范数平方上界为 $4\lambda^2(q,G_{\mu\lambda}q)+o(1)$。第二项的方差趋于同一值，内积趋于相反值，均由 (1) 和标量自由极限得到。$q$ 随 $\lambda$ 在 $L^2$ 连续，故移动测试也允许。展开平方即得 (5)。

极化后，任取 $\|\varphi\|_2\le1$，由 (5) 和标量统一二阶界，
$$
       K_{e,t}(h,g;\varphi)
          =\operatorname{Cov}_t
                \big(T^\circ(B_h^\lambda\cdot B_g^\lambda),
                                      T^\circ(\varphi)\big)+o(1).
$$
由[标量乘子的全轴一致收敛](radial.md#结论)及[移动网格的参数论证](segment.md#二阶响应给局部指数矩)，标量协方差在算子范数下趋向 $4\lambda^2G_{\mu\lambda}$。故 (1) 第一行对整个标量单位球一致。这里未将一个标量槽的此式替换成多个插入的逐项微扰展开。
