# 四段转移中需要定量的两个读数

**研究推导，待复核。** 沿用[在普通桥上同时保留四个门槛](arrival.md)的记号和普通上纪录 $R$。此页在每个格距给出上界，允许 $\delta$ 和 $t$ 同时变化。仍假设 W、无纯接触。取某个小的固定 $a_0>0$，
$$
           R^{-a_0}\le\delta\le c_0,\qquad
           R^{-a_0}\le t\le1,\qquad
           Z_\delta=1+\frac{R^{3/2}b_R}
                {\lfloor\delta R\rfloor^{3/2}b_{\lfloor\delta R\rfloor}} .
$$
$P_R(t)$ 是固定八倍端距的四个实际时间同时快离概率，$W_{R,\delta}$ 是[一条普通桥的格点读数 (1)](arrival.md#一条桥上的四段)。分割仍用该页的 $x\in RU,\ y\in RV$、负根子胞 $D\subset RV$，$n=|D|$，$r\asymp \delta R$ 为子胞边长。

## 第二个读数

在 $D$ 上用原全格方差归一的磁窗 $M_D$，记其四阶亏损为 $d_D^0$。以 $K_{xy}=C(2x-2y)$，在删链图上相应记为 $K^p_{xy}$，带两端的平方半径。令 $\Gamma_j^D$ 是 $j$ 对普通磁腿的指定配对、两端均用 $M_D$，$p$ 为这些普通链用过的余半径。置
$$
 \mathcal D_{R,\delta}
    =\max_D d_D^0+
       \frac1{N^2 b_R^2}
        \sum_{x\in RU}\sum_D\sum_{y\in D}
                \sum_{j=1}^2
                  \int(K_{xy}-K^p_{xy})\,d\Gamma_j^D .
$$
这里去掉了快离筛选。对固定 $\delta$，$\mathcal D_{R,\delta}\to0$ 由[磁窗精度 (5)](stop.md#改图的磁窗精度)即得。以下并不假定它在变化的窗口中有相同结论。

## 有限尺度上界

有固定 $\xi>0$，对任意 $0<\gamma<1$、$\epsilon>0$ 有
$$
 \boxed{\quad
        P_R(t)^{1/\gamma}\lesssim_{\gamma,\epsilon}
            \delta^\xi+
            \delta^{-\epsilon} Z_\delta^3
                       \left(W_{R,\delta}(2t)+\frac{\delta^\xi}{t}\right)
                 +\delta^{-32}\mathcal D_{R,\delta}.
        \quad}                                                     \tag{1}
$$
因此若 $Z_{t^M}$ 有界，$M$ 足够大且固定，要在相应的 $t\ge R^{-a_0/M}$ 窗口取得超过二次的格点界，足够有某个 $\eta>0$ 满足
$$
      W_{R,t^M}(2t)\lesssim t^{2+\eta},
                      \qquad \mathcal D_{R,t^M}\lesssim t^{32M+2+\eta}.
$$
这些速度尚未取得。也可以把第二项条件换成只在有源图的快离首段上计算的例外质量，见下文。格点式在普通上纪录本身使用，应用[角流判据](../angular/threshold.md)还须覆盖附近半径。

## 证明

先按[迟返的格点上界 (2)](return.md#一个保留格距的上界)处理负根迟返。该式中的 $J_R(v)$ 由[上纪录幂界](record.md#结论)可取 $C v^\nu$。对平移后按窗平均的读数直接用该页定点插值以前的上界，变为固定正比例的出界半径只改常数。选 $v=\delta^{\kappa/4}$，$a_0$ 充分小，得到某个 $C\delta^\xi$。实际到达负根小盒后的两段直接用[剩余时间 (1)](after.md#两个相近磁端在抵达小盒后的剩余时间)，亦只须 $a_0$ 足够小，得到 $C\delta^\xi/t$，可减小 $\xi$。

余下用[分层比较](level.md#有限图结论)。先处理 $d(p)>\delta^{32}$ 的首段，其中 $d(p)$ 是到达 $\widehat D$ 以后未续行时，$D$ 上以改图实际方差归一的磁窗亏损。对原图单位方差窗，记改图中二阶矩为 $v$，四阶矩的一半为 $w$。由 $v\le1$ 有 $d(p)=1-w/v^2\le1-w$。原图的 $1-w$ 对应原亏损，在改图增加的部分用[删链换序](stop.md#改图的磁窗精度)上控。因此这些首段的有源质量按 $N^2 b_R^2$ 归一后至多 $C\delta^{-32}\mathcal D_{R,\delta}$。只须计[抵达以前的两个限制](arrival.md#停在负根小盒以前)都发生的例外首段，所以 (1) 最后一项也可直接换为这份例外质量。

在其它首段，说明分层估计的常数。取 $\eta<1/2$ 充分接近 $1/2$，$\theta=\eta/(1-\eta)$，大奇数 $p$ 及 $p'=p/(p-1)$。由[顶层损失 (5)](record.md#同点转移中的振幅损失)可用 $D_*=C Z_\delta\delta^{-\omega}$，$\omega>0$ 任意小，两个小集估计各付一次 $D_*$。故在 $R_x$ 介于 $u,2u$ 的一层，原来的 $u^{1-\theta}$ 换成 $D_*^{1+\theta}u^{1-\theta}$，因为该层体积至多 $C(D_*/u)^{1/(1-\eta)}$。例外位置项同样，每个格胞仍有[近链扩充 (5)](insert.md#把一次扩充的损失在全部标记点上求和)，这一式本身只用全区间常数。选择分层门槛 $K=\delta^{-4}$，由该证明在 $d(p)\le\delta^{32}$ 的图上有
$$
       H\lesssim D_*^{(1+\theta)p'}
          \left(K^{(1-\theta)p'} A+
                      (K^{-\theta}+ \delta^{8\eta})^{p'}B\right).
$$
此处 $A,H,B$ 是局部量。按[两端首达 (5)](arrival.md#停在负根小盒以前)恢复原单位，$A$ 项另乘 $q_r/q_R\lesssim_\omega\delta^{-\omega}$；$B$ 项另付 $(b_r/b_R)\sqrt\delta\lesssim_\omega\delta^{-1-\omega}$。最后一步用普通上纪录。先取 $\theta$ 充分接近一、$p$ 充分大，再令 $\omega$ 足够小，便有 $(1+\theta)p'<3$，$A$ 项的所有额外 $\delta$ 次幂至多损失 $\delta^{-\epsilon}$，$B$ 项剩余正幂至少为一。合并前述两种时间误差、用同一[定点插值](tail.md#一枚固定远端和远端窗口)，得到 (1)。

## 也可只用两条后段的 Wick 亏损

在 $x$ 至 $\widehat D$ 的两份停止前缀上仍用[抵达前的筛选](arrival.md#停在负根小盒以前) $F_D$，用 $\nu$ 为[共同测度](stop.md#首段的公共测度)。令 $f$ 是 $D$ 上的概率窗，$J$ 是到达后的当前图。记
$$
       \Delta_{R,\delta}(t)
         =\operatorname{Avg}_{x,D}
             \frac1{b_R g_R}
             \int F_D\left[
              2G^J_{w_1 f}G^J_{w_2 f}
                    -\langle z_{w_1} z_{w_2}\bar M_f^2\rangle_J
                     \right]\,d\nu .
$$
这里 $M_f=\sum_a f_a z_a$，外腿半径已计入 $\nu$，$x,D$ 用与前文相同的体积权。该差逐项非负，因两条真实链指定端点匹配后，各自揭示的一条链只会使另一条的总质量下降。则可将 (1) 改为
$$
 \boxed{\quad
      P_R(t)^{1/\gamma}
       \lesssim_{\gamma,\epsilon}
         \delta^{-\epsilon}Z_\delta^3
             \left(W_{R,\delta}(2t)+\Delta_{R,\delta}(t)
                                   +\frac{\delta^\xi}{t}\right) .
        \quad}                                                     \tag{2}
$$
两种上界可取小。特别是第二个读数不再需要比 $W_{R,\delta}$ 更快的精度，但要在两条首段已经筛选、相应的图已经削弱以后检验。

事实上，[分别求和的证明](product.md#不用磁窗亏损的近一次比较)只用 $R_1,R_2$ 的两份小集估计以及普通桥小集估计。仍把每个小集常数放大到 $D_*$，同一层的求和至多多付 $D_*^{1+\theta}$；高层只用 $D_*^{(1+\theta)p'}$。所以局部读数满足
$$
              H\lesssim D_*^{(1+\theta)p'}
                            (K^{1-\theta}P+K^{-\theta}B).
$$
按共同前缀积分并恢复原尺度，像证明 (1) 那样取 $K=\delta^{-4}$。所得两条后段分别求和的读数正好是一半真实后续磁窗项加一半 $\Delta_{R,\delta}(t)$。真实后续项仍由[到达后的剩余时间](after.md)及 $W_{R,\delta}(2t)$ 控制。其余参数同上即得 (2)。这里并未由原图的 W 推出 $\Delta_{R,\delta}(t)$ 所需的界。
