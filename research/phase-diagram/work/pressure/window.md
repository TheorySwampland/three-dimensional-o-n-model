# 从零场的局部增压逼近到最近邻响应的小阶

**研究推导，待复核。** 三维最近邻各向同性单位球面，固定 $N\ge3$，记号与[比热余量](remainder.md)相同。固定 $m=0$ 的逆温度时，$\pi_\beta$ 是唯一零场平移不变态。下文只使用偶周期极限。写
$$
       R=(h M_\beta(h))^{-1/3},\qquad
       B=B_{h,b}=\{0,\ldots,\lfloor b R\rfloor-1\}^3 ,
       \qquad
       L_{\beta,b}(h)=\frac1{|B|}
            \log\pi_\beta\exp\left(h\sum_{i\in B}Y_i\right),
$$
其中 $Y$ 是任一单位坐标。由[反射铺满 (9)](../../../ising-to-o-n/work/continuity/massless-square.md#四每点压强与大盒)，$0\le L_{\beta,b}(h)\le P_\beta(h)$。令
$$
    \Delta(\beta)=\liminf_{b\to\infty,\ b\in\mathbb N}
         \limsup_{h\downarrow0}
                \frac{P_\beta(h)-L_{\beta,b}(h)}{P_\beta(h)} .
$$

## 结论

在几乎处处 $m=0$ 的逆温度，令 $v$ 为零场压强曲率的密度，$n=v-H_0\ge0$ 为[零场能量和未读出的余量](remainder.md#结论)。则
$$
   \boxed{\qquad
      \limsup_{h\downarrow0}
          \frac{3|d(\beta,h)|}{\sqrt{P_\beta(h)}}
          \le \sqrt{2n}\min\left(1,\frac{\sqrt{\Delta(2-\Delta)}}{1-\Delta}\right) .
             \qquad}                                              \tag{1}
$$
$\Delta=1$ 时用第一项。尤其，$\Delta=0$ 处 $d=o(\sqrt P)$，即使 $n>0$。若要在[负部积分 (7)](remainder.md#哪些温度能达到负部积分上界)达到 $h^{-8/11}$ 的阶，则右侧集合还可交上 $\{\Delta>0\}$。

一个实际正场的充分条件是
$$
   \limsup_{h\downarrow0}Q(h)<\infty,\qquad
   Q=hM\xi^3,
                                                                    \tag{2}
$$
其中 $\xi$ 是[一根横轴的二阶矩长度](../response/scale.md)。事实上 (2) 蕴涵 $\Delta=0$，见[局部场逼近](fill.md)。在发散点尚未证明 (2) 恒成立。下文的零场结论和 (1) 不需要 (2)。

## 零场立方体能量与磁窗

取 $m=0$、$v<\infty$、$H_0\le v$ 且[立方体能量和 (1)](remainder.md#零场的实际格点和)绝对收敛的温度，另要求零场压强有二阶展开，二阶系数 $v$。这些条件只舍去零测集。定义
$$
   E_R(f)=R^{-3/2}\sum_x f(x/R)(U_x-p'(\beta)),
                \qquad  Z_R(g)=h\sum_x g(x/R)Y_x.
$$
在磁窗有联合极限的每个子列，$E_R$ 趋于**独立**的中心高斯白噪声，协方差为 $H_0\int f g$。对固定紧支有界 Riemann 可积测试，允许全部矩以及任意固定实系数的联合指数矩。这里给出从[角流与能量的白噪声论证](../../../ising-to-o-n/work/infrared/noise.md)转用到任意 $N$ 的条件。

* 立方体能量的二点结论由绝对可和性与 Riemann 和直接得到。任意有限实表 $|t_x|\le t_0$ 有
  $$
       \log\pi_\beta e^{\sum_x t_x(U_x-p'(\beta))}
           \le\sum_x[p(\beta+t_x)-p(\beta)-t_x p'(\beta)]
           \le C_\beta\sum_x t_x^2 .
  $$
  这是[按立方体反射](../thermal/entropy.md#任意有限表的指数矩)直接用于自旋。每次铺满后总能量恰为 $\sum_x U_x$。所有反射面都过点，允许读数包含面上的自旋。
* 磁窗二点只需在每个固定紧集内有格胞 $L^2$ 范数上界。对 $|x|_\infty\le C R$ 的零场单轴二点求和至多 $C' M(h)/h$，由[零场盒子比较 (1)](../../../ising-to-o-n/work/periodic-threshold/field.md#盒子比较)及 $R^3 P\le1$ 即得。用[次高斯上界 (4)](../../../ising-to-o-n/work/continuity/response-volume.md#一同一探针和两种背景)给每个固定阶的矩。混合二点因反号对称为零。
* 因此这两种窗在任意边长 $l$ 的小立方内，测试上确界至多一时，各固定阶范数的上极限均为 $O_{p,\beta}(l^{3/2})$。测试移动一个格步的误差趋零，故反射 $U$ 时因最小顶点改变引起的格步移动可忽略。坐标面和面对角面的反射正性一起传到联合极限，立方能量作标量反射。半空间最大相关的输入来自[零场混合与反射](../../../ising-to-o-n/work/continuity/maximal.md#半空间与有限厚度观测)，这里 $m=0$ 且使用平移混合的周期极限。
* 现在用[按重合点消去累积量](../../../ising-to-o-n/work/infrared/noise.md#按重合点消去累积量)的归纳。含一条能量腿的三阶及以上累积量中，若这条腿单独处在分离的一端，用其白二点给出的反射零范数。若所在重合组有三条以上的腿，细分小格后由上节的矩界求和，若恰有两条，则对分离的旁观组多用小格到半空间的最大相关，得到额外 $O(\sqrt l)$。移动分离间隙的解析性只用同一组反射正性，故不要求角流或 XY 的场单调性。这样所有含能量腿的高阶联合累积量都消失。统一指数矩界保证矩确定性及指数矩的收敛。

特别取 $S_B=\sum_{x\in B}(U_x-p'(\beta))$。在每个固定的 $b$，只要 $|z|\le A\sqrt P$，有
$$
       |B|^{-1}\log\pi_\beta e^{z S_B+h\sum_{i\in B}Y_i}
              =L_{\beta,b}(h)+\tfrac12 H_0(\beta) z^2+o(P).
                                                                    \tag{3}
$$
误差对任意固定 $A$ 一致，因 $zR^{3/2}$ 有界，可在任一子列上再抽使该系数及两种窗联合收敛。这里不要求磁窗极限非退化。

## 小盒和变温同时铺满

在同一立方体上放 $z U_x+hY_x^\square$，$Y_x^\square$ 是八个角的均值。反射铺满后每点压强的变化是 $p(\beta+z,h)-p(\beta)$。边缘修改 $\sum_B Y_i$ 至 $\sum_B Y_i^\square$ 只用体积比例 $O_b(R^{-1})$ 的薄层，由前述二点界及指数矩控制，在 (3) 增加 $o(P)$。扣去同场零点 $p(\beta+z)$ 的二阶展开，得
$$
       P_{\beta+z}(h)\ge L_{\beta,b}(h)-\tfrac12 n(\beta) z^2-o(P).
                                                                    \tag{4}
$$
这一步从零场只给下界。下一步要在邻近的温度作反向使用，不能将 (4) 直接对 $z$ 求导。

## 在两个温度之间比较

先固定 $b$，记 $\Delta_b$ 为定义 $\Delta$ 时的内层上极限。可将上述温度的全集按零测集以外分为至多可数个紧集，使 $n$ 和 $\Delta_b$ 连续，且
$$
  P_{\gamma+z}(h)\ge
     (1-\Delta_b(\gamma)-o(1))P_\gamma(h)
                   -\tfrac12 n(\gamma) z^2,\qquad
         |z|\le A\sqrt{P_\gamma(h)}                                \tag{5}
$$
在每个紧集上一致。确实对 $A$ 取全体正整数，用 (4) 中超出所列误差的正部作上确界，再用 Egorov 和 Lusin。读 (5) 时左边的超额检验只用连续的 $P$、$n,\Delta_b$，可对可数稠密参数取上确界。定义 $\Delta_b$ 时盒边长的取整仅给单侧跳跃，场强的有理逼近也够用。

写 $u=P_\beta(h)$，固定 $a>0$。在所取紧集的密度点 $\beta$ 的两侧各取同一紧集的点 $\gamma$，使 $|\gamma-\beta|=(a+o(1))\sqrt u$。在 $\gamma$ 用 (5) 取 $z=\beta-\gamma$。只需处理 $P_\gamma(h)\ge u$，故可固定 $A>a+1$。若 $\Delta_b(\beta)<1$，即得
$$
       \frac{P_\gamma(h)-u}{u}\le
        \frac{\Delta_b(\beta)+n(\beta)a^2/2}{1-\Delta_b(\beta)}+o(1).
$$
再在 $\beta$ 用固定场的压强支撑面，同时在两点间保留[局部二阶型 (5)](remainder.md#立方体的全部线性组合)的联合下极限 $H_0(\beta)$，得到
$$
       3(\gamma-\beta)d(\beta,h)\le
              P_\gamma(h)-u+\tfrac12(n+o(1))|\gamma-\beta|^2 .
$$
确实，这一小段正场压强的二阶导数至少为 $H_0(\beta)-o(1)$，零场的二阶余项为 $(v+o(1))|\gamma-\beta|^2/2$。两侧同用并对 $a$ 优化，得
$$
     \limsup\frac{3|d|}{\sqrt u}
      \le \frac{\sqrt{2n\Delta_b(2-\Delta_b)}}{1-\Delta_b}.
$$
先取所有正整数 $b$ 的共同满测集，再令 $b$ 沿下极限趋于无穷。和[比热余量 (3)](remainder.md#在一个曲率密度点)给出的 $\sqrt{2n}$ 取小，得到 (1)。
