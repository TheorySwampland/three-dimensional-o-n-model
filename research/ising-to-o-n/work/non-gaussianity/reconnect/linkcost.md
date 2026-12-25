# 真点之间恰有一条直接连接时的无背景求和

**研究推导，待复核。** 针对[两处重复真点的直接连接](../larger/ordinary.md#两处重复时的直接连接)，这里处理六条外腿单独成表时，另外两个伙伴可以在任意胞中的情形。在原图上能恢复 $c^2$ 和轴向行和。**尚不能**在另有很长的普通表时先按指定的六腿配对剥出这一项。

## 六条外腿

采用[沿轴换端](../larger/axial.md#两个伙伴可以另选)的假设，$N\ge3$，偶周期磁化率端点的三维最近邻原态。记 $c=b_s/g_s$，真点 $P_i=\delta_{x_i}/\sqrt{g_s}$，本地普通体积窗 $F_i$ 取该文的规范。只考虑 $x_i$ 在同一坐标直线上、间距皆为 $A s$ 的情形，$A$ 充分大。写
$$
          d=|i-j|\ge1,\qquad W_{ii}=1,\qquad
          W_{il}=(A|i-l|)^{-1-\delta/2}\quad(i\ne l).
$$
以下隐去 $P$，以 $G_{ij}=G(P_i,P_j)$、$K_2=\langle z_{P_i}^2\bar z_{P_j}^2\rangle$ 等记定标读数。$A_a,B_b$ 为各自胞的普通腿，真点或体积窗均可。$a=i$ 时须用体积窗，$b=j$ 时也须用体积窗。$a=b$ 时两枚不同时为真点。记 $J_{ij}(a,b)$ 为指定连接 $i$ 到 $j$、$i$ 到 $A_a$、$j$ 到 $B_b$ 的三条链质量。所有标签均带编号。

若 $a,b$ 各到 $i,j$ 的指标距离都大于 $3d$，则
$$
  \boxed{\begin{aligned}
       J_{ij}(a,b)\lesssim c^2\big[&
           W_{ij}(W_{ia}W_{jb}+W_{ib}W_{ja})\\
           &+ W_{ij}^2\big(\min(W_{ia},W_{jb})
                           +\min(W_{ib},W_{ja})\big)\big].
  \end{aligned}}                                                   \tag{1}
$$
在任意长有限段上有
$$
   \boxed{\qquad
       \sum_{a,b} J_{ij}(a,b)\, W_{ab}
                               \lesssim c^2(1+d)W_{ij}^2 .
      \qquad}                                                      \tag{2}
$$
求和只取所列条件允许的标签，每胞用有界种选择即可。特别再对 $j\ne i$ 求和至多为 $C_\delta c^2 A^{-2-\delta}$。此处的 $W_{ab}$ 是给两伙伴间的普通返回路径预留的费用，允许 $a=b$。

## 不要求远处真点的下界

写 $g=G_{ij}>0$，缩记 $p_{ia}=G(P_i,A_a)$，带 $b$ 表 $B_b$。由沿轴位置及[二点的轴向单调](../../large-charge/tensorhardy.md#轴值和与盒内和)，在 (1) 的远处有
$$
            p_{ia}\lesssim\min(W_{ia},g)
$$
及其它三种写法。确实外端支撑至任一根的轴向距离都大于两根距离，且其总权至多 $C/\sqrt{g_s}$。另由[荷比换到外侧 (2)](../larger/axial.md#把荷比送至远处)，$K_2\lesssim c^2 W_{ij}^2$。

记 $H_i(j,a)=\langle z_{P_i}^2\bar z_{P_j}\bar z_{A_a}\rangle$。用[一访换端 (3)](../traceaxis/active.md#换端时的两项)经 $F_i$ 作中间腿，得到
$$
       H_i(j,a)\lesssim c(W_{ij}p_{ia}+g W_{ia}).
$$
这是因为 $G(P_i,F_i)$ 有正下界，而[净一荷的外传 (1)](../larger/axial.md#一根真点与本地磁窗合成的净一荷沿直线可和)给 $H_i(j,F_i)\lesssim c W_{ij}$ 以及 $H_i(a,F_i)\lesssim c W_{ia}$。

在[两个共点荷的四标签估计 (2)](through.md#只取四个新标签)取 $m=1$。改变两根的确定性定标不影响不等式，$L_2$ 包含所求配对，$L_1$ 用该文 (1)。因而
$$
  g J_{ij}(a,b)\lesssim
       K_2(p_{ia}p_{jb}+p_{ib}p_{ja})
                     +H_i(j,a)H_j(i,b)+H_i(j,b)H_j(i,a).
$$
除回 $g$，第一项用 $p_{ia}p_{jb}/g\lesssim\min(W_{ia},W_{jb})$。两项乘积展开后，含两个 $p$ 的部分同样处理，其余部分用 $g\lesssim W_{ij}$ 及 $p_{ia}\lesssim W_{ia}$ 等上界即得 (1)。

## 为一次返回求和

对不满足 (1) 距离条件的标签，用[一般六腿上界 (6)](../larger/axial.md#两个伙伴可以另选)直接读
$$
        J_{ij}(a,b)\lesssim c^2
                 (W_{ij} W_{ia} W_{jb}+W_{ij}^2 W_{ab}) .
$$
后项乘 $W_{ab}$ 再求和时，有 $a,b$ 之一至多 $C d$ 个选择，另一个按 $W$ 的有界行和即可。对满足 (1) 条件的部分，两个最小值乘 $W_{ab}$ 后求和均有界，例如先留 $W_{ia}$，再对 $b$ 求和。最后，不论两种分组，三个普通费用 $W_{ia}W_{ab}W_{bj}$ 的和至多 $C W_{ij}$，因为三步里总有一步的指标距离至少 $d/3$，去掉那一步后另两步各付一次行和。由此得 (2)。

这里在 (1) 中把两枚伙伴都取为同一个第三零方向，消掉了两枚伙伴间的直接配对。[有普通表时的两块剥离](../larger/ordinary.md#两处重复时的直接连接)给每一块的只有二维平面。把不加限制的六腿角矩直接用作上界会重新引入那一项，所以 (2) 本身没有给出带任意背景的逐行上界。
