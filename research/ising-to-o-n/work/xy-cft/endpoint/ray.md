# 一次跳跃内实走位置与两张切面的偏移

**研究推导，待复核。** 沿用[平方倒数磁高斯备选](flight.md)的所有假设和取限次序。将普通桥的实际格路与按可见时钟取得的轨迹共同取极限。对可见过程从 $x$ 到 $y$ 的一枚跳跃，取[紧集条件律](../../non-gaussianity/passage/shape.md#一次求和) $\mathcal P_{xy}(dL)$，$L$ 含这次跳跃内实走位置的极限，紧且连通。下述界对这一条件律适用，未要求不同跳跃的附加位置条件独立。

## 两面外推

记 $\pi_d=\{z:z_1=d\}$，$z'=(z_2,z_3)$。给定两座紧盒 $K_\pm$，在第一坐标上 $\max_{K_-}x_1<\min_{K_+}y_1$。若 $0<h<h_0$，$h_0$ 为固定且充分小的数，置
$$
   a=h\big(\lfloor y_1/h\rfloor-1\big),\qquad h\le y_1-a<2h .
$$
用两面的交点外推到 $y$ 的高度，记
$$
     E_h(L,y)=
          \sup_{\substack{u\in L\cap\pi_a\\v\in L\cap\pi_{a-h}}}
                  \left|y'-u'-\frac{y_1-a}{h}(u'-v')\right|.
$$
两面在 $x,y$ 之间，故交集非空。在 $x\in K_-,y\in K_+$ 上有
$$
 \boxed{\qquad
       \iint \mathcal P_{xy}\{E_h(L,y)\le r h\}\,dx\,dy
                 \lesssim r^2[1+\log(1/(rh))]^2
                         \qquad (0<r<1/2).
         \qquad}                                                    \tag{1}
$$
常数可依赖两座盒及所取极限。与[按直段补跳](../../non-gaussianity/passage/segment.md)的对照不同，这里的估计还使用实走首越的反射范数。

特别，以下结论均对几乎所有端点及条件律几乎处处的跳跃成立。

* $L$ 不是直段。更定量地，把 $h$ 取成一个固定小数，$L$ 全在 $[x,y]$ 的 $\epsilon$ 邻域内的平均概率为 $O(\epsilon^2[1+\log(1/\epsilon)]^2)$。因为线段在第一坐标的斜率有统一界，落在两层上的点各距线段在该层的交点至多 $C\epsilon$。
* 若 $y$ 是 $L$ 在第一坐标的**唯一**最高点，$L$ 不能在 $y$ 附近满足
$$
      |z'-y'-(z_1-y_1)v|\le C |z_1-y_1|^{1+\delta}
              \qquad(z\in L,\ |z-y|<c)
$$
   对某个 $v\in\mathbb R^2$ 及 $C,c,\delta>0$ 成立。事实上紧性和唯一最高点使两层全部交点都趋向 $y$，此时 $E_h(L,y)\lesssim_C h^{1+\delta}$。对有理 $0<\delta'<\delta$ 和二进 $h$ 在 (1) 取 $r=h^{\delta'}$ 就得到可和上界。甚至可取 $r=|\log h|^{-b}$，$b>3/2$。坐标反射、置换及反读给出其它方向和初点的相同结论。

这些限制没有排除一般的连续补路，也没有推出可见跳跃不存在。

## 同一枚跳时通过两面

取两座第一坐标仍有严格间隙的开盒 $D_\pm\supset K_\pm$，及分别支在其中的光滑紧支非负窗 $f,g$，在各自的 $K_\pm$ 上为一。要求 $\sup_{D_-}z_1$ 严格小于上文所有 $a-h$，可缩小 $h_0$。在 $\mathbb M_{fg}$ 上，$S_-,S_+$ 指从两端读到首次实际离开各自开盒以前的时间。记 $\Delta=T-S_--S_+$。对小 $t>0$，
$$
    \mathbb M_{fg}\{T\le t\}\asymp t^2,\qquad
              \mathbb M_{fg}\{T\le t,\ \Delta>0\}\lesssim t^3 .
                                                                    \tag{2}
$$
前者是[短桥的总质量](../../non-gaussianity/branch/short.md)，后者用[两端同步 (1)](../../non-gaussianity/passage/instant.md#结论)及[指数二的代入](flight.md#时钟在指数二的代入)。

记 $N$ 为全部从 $K_-$ 跳到 $K_+$ 且满足 (1) 左边事件的跳跃数。按[紧集条件律](../../non-gaussianity/passage/shape.md#一次求和)和 Lévy 补偿，
$$
 \mathbb M_{fg}[\mathbf1_{\{T\le t\}}N]
  =\frac1\alpha\int_{s,v>0,\ s+v\le t}\!\!ds\,dv
       \iint_{K_-\times K_+}
          (P_s f)(x)(P_v g)(y)\,
              \mathcal P_{xy}\{E_h(L,y)\le r h\}\, J(y-x)\,dx\,dy .
                                                                    \tag{3}
$$
在跳时以前及以后分别留下 $s,v$；对称性使初窗一侧给 $P_s f$。$J$ 是[跳强度密度](flight.md#不预先清掉负侧的位置)，在这里有正下界，因为是非零的正 Yukawa 混合。这两枚转移窗在所在紧盒上一致趋于一。所以右侧至少是 (1) 的左侧乘 $c t^2$。此外按固定正跳幅的 Poisson 计数，
$\mathbb M_{fg}[\mathbf1_{\{T\le t\}}N(N-1)]\lesssim t^3$，只用 $\|f\|_1,\|g\|_\infty$ 及两盒间隙。故由 (2)，$\Delta>0$ 的部分对 (3) 至多贡献 $O(t^3)$。

在 $\Delta=0$ 上，严格早于 $S_-$ 的实走点都在 $\overline D_-$ 内，严格晚于它的实走点都在 $\overline D_+$ 内。计入 $N$ 的跳跃只能在 $s=S_-$。若该跳跃存在，记 $x=X_{s-}$、$y=X_s$。对上文选出的两面，首次到达的实际格步在定标后的时刻都趋向 $s$。确实不可能更早，而若某面首次到达的极限时刻大于 $s$，则 $s$ 后一段的可见位置在该面下方，与 $y$ 严格在上方及右连续矛盾。实际两处到达点的极限 $U,V$ 都在 $L_s$。这些论证可以先固定 $h$，将有穷多个候选面都取入共同聚点。格点面向最近整数取整即可。$E_h$ 的条件由紧集上的最大值给出，按有限个可能的 $a$ 分开为 Borel 条件，无需把此条件从格点连续传递。

## 在较高面停止时还不知道跳到哪里

固定一枚候选 $a$，在首次到达 $\pi_a$ 时停下，把此前资料和两处入步位置 $U\in\pi_a,V\in\pi_{a-h}$ 放进报告。只有 $a$ 由外部先给定时这才是停时；下面要对所有候选高度分别估计再相加。事件 $\{N=1,\Delta=0,T\le t\}$ 中属于这枚 $a$ 的部分要求
$$
 \begin{gathered}
      S\le t,\quad B_1\le a-c,\quad Y\in K_+,\quad h\le Y_1-a<2h,\\
       \left|Y'-U'-\frac{Y_1-a}{h}(U'-V')\right|\le rh ,
 \end{gathered}
$$
其中 $S,B,Y$ 是[该面紧接的两个可见位置](flight.md#紧接的位置)所用记号，$c>0$ 依两开盒间距选取。末项在每一高度上是半径 $r h$ 的自选圆盘，使用上面取上确界的定义才知道这一对实际入步也符合它。

用 $O(h^{-2})$ 个边长 $c_3 h$ 的小立方体覆盖该高度带在 $K_+$ 内的部分，均在 $\pi_a$ 上方至少 $h$。逐盒用[前缀自选集合 (5)](flight.md#前缀自选的窄集)的截面版本，取 $d=h,\ v\lesssim r^2$。这枚面的质量至多 $C t^2 h r^2[1+\log(1/(th))]^2$。候选面至多 $C/h$ 枚。代入 (3) 再除以 $t^2$，得
$$
   \iint_{K_-\times K_+}
       \mathcal P_{xy}\{E_h(L,y)\le r h\}\,dx\,dy
        \lesssim t+r^2[1+\log(1/(th))]^2 .
$$
取 $t$ 为 $r^2$ 的充分小倍数即证。这里的位置精度始终在连续极限中选取，未断言可以让 $h,r$ 与格距以任意方式同时趋零。
