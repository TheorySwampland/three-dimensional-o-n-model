# 两团四根指定磁腿的双边界

**研究推导，待复核。** 采用[合并同号磁腿](fuse.md)的三维零场最近邻球面、任意固定有限整数 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)和先热力学后格距的次序。沿用其 $C,G,Q_r,g_r,a_r,b_r,d_r$，最大范数记为 $|\cdot|$。下文不假设 W。

## 结论

固定 $3/2<\rho<3,\ C_*<\infty$。称二进半径 $t$ 合格，若
$$
                 b_l\le C_*(t/l)^\rho b_t\qquad (1\le l\le t).
$$
固定 $0<c<1<C_1$。给定三个充分大的合格半径 $r,s\le R$。若
$$
 \begin{gathered}
       cr\le |x-x'|\le C_1r,\qquad
       cs\le |y-y'|\le C_1s,\\
       cR\le |u-v|\le C_1R
        \qquad(u\in\{x,x'\},\ v\in\{y,y'\}),
 \end{gathered}
$$
则有
$$
 \boxed{\qquad C(x+x'-y-y')\asymp
                        \frac{b_R^2}{d_r d_s} .\qquad}              \tag{1}
$$
某团若两点合一，删去对该团宽度的条件，在右边将相应 $d$ 换为一，仍有双边界。仅求上界时，两团的宽度都只要上界，分母仍保留相应 $d$。常数只依赖模型和固定参数，特别不依赖宽度比、方向和四点在各自区域内的位置。普通两点和真二荷二点的轴值比较均只用合格半径。

取合格 $t$，任何固定二进倍率 $\lambda$ 下 $\lambda t$ 仍合格，允许改变纪录常数，且
$$
       a_{\lambda t}\asymp g_{\lambda t}\asymp g_t,\qquad
       b_{\lambda t}\asymp b_t,\qquad d_{\lambda t}\asymp d_t .
$$
这用[固定倍率比较](../twoplane/envelope.md#二荷纪录处的普通轴值)和[普通增长](../twoplane/regular.md#结论)。在 $|u-v|\asymp t$ 时 $G(u,v)\asymp g_t$，由普通核的一范数下界与最大范数上界成立。下文不预设真二荷二点也有非轴位置的下界。

## 有向核在外部移动终点

对 $|u-v|\asymp R$ 定义
$$
      A_{uv}(p,q)=\frac{C(u+p-v-q)}{G(u,v)} .
$$
用到两式，均对同点标号也成立，
$$
 \begin{aligned}
 &\left(\sqrt{G(k,i)}-
       \sqrt{G(u,i)G(k,v)/G(u,v)}\right)^2
                    \le A_{uv}(k,i)
                    \le 2G(k,i)+2G(u,i)G(k,v)/G(u,v),\\
 &A_{uv}(w,i)\gtrsim
     \left(\max_{k\in E}
       \frac{\operatorname{av}_{l\in E} A_{uv}(k,l)}
            {A_{uv}(k,i)}\right)^{-1}
                  \operatorname{av}_{k\in E} A_{uv}(w,k).
 \end{aligned}                                                       \tag{2}
$$
第一式是[四标签三角](../../large-charge/labelexchange.md#三角不等式)，第二式是[有向传递 (3)](fuse.md#两个方向)，只在分母正时使用。

先证三处互距均与 $R$ 可比时
$$
                         A_{uv}(u,i)\gtrsim b_R .                  \tag{3}
$$
取 $t=\lambda R$，$\lambda>0$ 为充分小的固定二进比例，使得以 $u$ 为心的 $t$ 级厚壳 $S$ 离 $v$ 至少 $|u-v|/2$。由[一访与厚壳 (4)](fuse.md#两个方向)，
$$
                    \operatorname{av}_{k\in S}A_{uv}(u,k)
                              \gtrsim b_t\asymp b_R .
$$
故只需从厚壳走到 $i$，途中和 $u,v$ 均保持正比例的距离。

具体地，在实空间中选定足够小的固定 $\tau>0$，使壳和目标点到两个锚点的距离都大于 $4\tau R$，且两个以锚点为心、半径 $2\tau R$ 的立方体不交。壳上任一点都可用一条长度 $O(R)$ 的折线连到目标点，离锚点至少 $2\tau R$。可将直线段进入上述小立方体的部分沿相应表面绕过。沿这条折线，取以格点为心、半径 $h=\lfloor\eta R\rfloor$ 的盒，$\eta\ll\tau$ 固定。盒心到两锚点的距离与 $R$ 可比。

若两盒的中心距至多 $2h$，则第一盒 $E$ 中的 $k$ 和另一盒中的 $j$ 满足
$$
    \frac{G(u,j)G(k,v)}{G(u,v)}\lesssim_\tau g_R,\qquad
                        G(k,j)\gtrsim \eta^{-1}g_R .
$$

第二式用[轴值尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，常数不随 $\eta$ 变。先定足够小的 $\eta$，由 (2) 得
$$
   A_{uv}(k,j)\gtrsim g_R,\qquad
          \operatorname{av}_{l\in E} A_{uv}(k,l)\lesssim_{\eta,\tau} g_R .
$$
后一式由固定倍率的普通盒和成立。故从一盒的平均到下一盒的任一点只损失固定常数。用固定有限个这样的第一盒覆盖厚壳，选出平均有下界的一盒。沿折线取 $O_{\eta,\tau}(1)$ 步到 $i$，由 (2) 得 (3)。

现在 $|u-v|\asymp R$，在 $v$ 为心、$t=\lambda R$ 的尺度使用[反向传递 (2)](fuse.md#一枚固定远腿)，远点取两份 $u$。仍可将 $\lambda$ 预先缩小。保留小盒中的外半壳，(3) 对其中全部 $i$ 给 $C(2u-v-i)\gtrsim g_R b_R$。故
$$
          C(2u-2v)\gtrsim d_t g_R b_R\asymp b_R^2 .
$$
上界由最大坐标反射和固定倍率比较成立，这证明
$$
              \boxed{\quad C(2u-2v)\asymp b_R^2\quad
                                 (|u-v|\asymp R).\quad}             \tag{4}
$$
此处不需二荷相对旋转的误差估计。

## 从指定两腿到真二荷

保持 $x,x'$ 不动，令
$$
         U(i,j)=C(x+x'-i-j),\qquad K_i=U(i,i).
$$
先处理 $cs\le |y-y'|\le C_1s$ 的下界。选足够小的固定二进比例 $\lambda$，取 $t=\lambda s$，$E=y+Q_{3t}$。设 $k\in E$。由 $G(x,y')/G(x,y)\asymp1$ 和 $G(k,y')\lesssim a_s$，而 $G(k,y)\gtrsim a_s/\lambda$，在 (2) 中可以让第二个根号占优，得到
$$
   A_{xy}(k,y')\gtrsim G(k,y),\qquad
        \operatorname{av}_{l\in E} A_{xy}(k,l)\lesssim_\lambda G(k,y).
$$
后一式用 $G(x,l)\asymp g_R$ 及 $a_t\lesssim_\lambda a_s$。因此取起点 $x'$，
$$
  U(y,y')\gtrsim \operatorname{av}_{k\in E} U(y,k)
                \gtrsim\operatorname{av}_{k,l\in E} U(k,l).
$$
末步用[固定远锚的三角式](fuse.md#团平均与逐点界)，把 $y$ 放在两点之间。现在对右端用[保留两枚远腿的裂腿下界 (1)](../../xy-cft/endpoint/two.md#一端替换)于 $t,R$。两远腿距 $E$ 均与 $R$ 可比，且在四倍小盒内各自的普通二点与 $a_R$ 可比，故有某个固定 $\epsilon>0$ 使
$$
         U(y,y')\gtrsim \frac1{d_s}
                  \operatorname{av}_{i\in y+Q_{\epsilon s}}K_i .    \tag{5}
$$
可将 $\epsilon$ 继续缩小，非负性只损失固定体积比。这里没有把两枚远腿合并或对它们取平均。

为给出同一局部形式的上界，只要求 $|y-y'|\le C_1s$。可用长 $O(s)$ 的折线连两点，沿途到 $x,x'$ 的距离仍与 $R$ 可比。若 $C_1s\le cR/2$ 直接连线即可。其余情形按 $R$ 缩放，指定四点在平移后属于紧集。每份极限配置都能在去掉两枚远点的空间内选折线。其正间隙在邻域内仍有一半，端点处补短线即可，用有限覆盖得统一结论。取 $t=\lambda s$，$\lambda$ 充分小且固定，在折线上各格点近似 $a$ 的 $(C_0+1)t$ 邻域都可用 $G(x,k)\asymp g_R$。这里 $C_0$ 是[厚壳](fuse.md#一枚固定远腿)的外径倍数。因而有统一的 $\delta>0$ 可在这些点用该文 (2)。

沿折线取格点链 $y=y_0,\dots,y_m=y'$，步长至多 $\delta t/2$，步数有固定上界，允许 $y=y'$ 时用一步。对相邻两点 $a,b$，在两座 $\delta t$ 盒的交集中均匀取 $k$，由三角式与上述反向传递，
$$
        U(a,b)\lesssim
            \operatorname{av}_k\big(U(a,k)+U(b,k)\big)
                        \lesssim (K_a+K_b)/d_s .
$$
沿链再用有限次三角式，得
$$
               U(y,y')\lesssim\frac1{d_s}\sum_{j=0}^m K_{y_j} .     \tag{6}
$$
所有新位置到 $x,x'$ 的距离均与 $R$ 可比。

在 (5) 或 (6) 后，把两团交换并共轭，对 $x,x'$ 也用相同的不等式。若某团本就两点合一，可跳过对应步骤且不产生分母。所得只余 (4) 的真二荷二点，证明 (1)。

## 指定端点的真桥

取一条普通桥从 $v$ 走到 $w$，以总质量 $G(v,w)$ 归一。写 $\mathcal V$ 为访问集，$T_u$ 为 $u$ 上的全部实际时间。对合格 $s\le R$ 有
$$
 \Pr\{u\in\mathcal V\}\ \asymp\ \mathbb E T_u\ \asymp\
  \begin{cases}
     b_R^2/b_s,& |u-v|,|u-w|\asymp R,\quad |v-w|\asymp s,\\
     b_s,& |u-v|\asymp s,\quad |u-w|,|v-w|\asymp R .
  \end{cases}                                                       \tag{7}
$$
确实[访问公式](../../large-charge/universalwire.md)与[实际时间切口](../traceaxis/active.md#普通链的绝对时间)给出两者均为 $C(2u-v-w)/G(v,w)$ 的固定倍数。第一种用 (1) 在 $u$ 合点。第二种在 $s/R$ 有正底时也用 (1)。余下 $s/R$ 充分小时，用[真二荷的一近一远下界 (1)](fuse.md#一枚固定远腿)，尺度取 $s$ 的充分大固定倍使 $v$ 落在小盒内，普通锚点用 $w$。上界由[壳上一访 (3)](../twoplane/regular.md#结论)和 $s$ 的纪录给出。这里的概率和期望均可先在有限偶周期图计算再取极限，两者只涉及几个固定的磁矩。
