# 两个普通端在停时留下的损失

**原格推导，待复核。** 沿用[余图时间](sparse.md)的有限大周期盒、齐次场和 $q\le1$。取两普通端 $a,b$，记 $\mu_{ab}$ 是指定实色桥，$\Pi_{ab}$ 是这两端分别接到实际场腿的两条共图路径。两者的质量分别是 $K(a,b)$、$H(a,b)$。$H$ 在这里表示同号磁矩。写
$$
       d_{ab}=\min(s,1\vee |a-b|_\infty),\qquad
       S_{ab}=\sin(\theta_a+\theta_b),\qquad
       \Theta_V=\frac{\lambda}{U^2}\sum_y \langle S_{00}S_{yy}\rangle .
$$
$\lambda,U$ 仍取未削弱的全格值。

## 两种停时

从 $a$ 出发，在任一到达步停下，不预读该次停留与是否终止。停时可以使用已读时间。用 $d\alpha$ 记已读前缀的传递权，$u$ 是当前点，$p$ 是留下的振幅。停下的事件不能区分后臂将去 $b$ 还是去实际场。没有停下的不计。令
$$
     K=K_p(u,b),\qquad H=H_p(u,b),\qquad
                 d\nu=\frac{(K+H)d\alpha}{B}.
$$
有两类应用。

* 普通两端取 $B=g_{d_{ab}}$，停时任意。
* 根圈取 $a=b$，$B=U$，要求停下前已经到达距 $a$ 至少 $s$ 的位置。

$Z_0,W_0$ 见[坏点体积](sparse.md#在任意余图上按坏点体积估计实际时间)。对某个 $c>0$，
$$
 \boxed{\begin{aligned}
     \int e^{c Z_0}\,d\nu&\lesssim1,\\
     \int W_0\,d\nu&\lesssim
           \begin{cases}
                1&\text{普通两端},\\
                1+\sqrt{\Theta_V}&\text{根圈}.
           \end{cases}
 \end{aligned}}                                                     \tag{1}
$$
上界在每个固定正场的充分大体积成立。这里 $\nu$ 不必为概率。

按[实色逐步削弱](../../lee/transverse.md#有限图证明)，$K\,d\alpha$ 恰是 $\mu_{ab}$ 已停下时的前缀测度，$H\,d\alpha$ 则是 $\Pi_{ab}$ 中从指定的 $a$ 出发的臂在同一规则下停下的前缀测度。确实每一已读步只改余振幅，未读标签都留下当前振幅。终点允许同址，按指定标签识别。若用单位自旋的核约定，活动端的一个当前振幅因子应转入 $d\alpha$ 或从中移出，本页取两条未读外腿都带振幅的核，在两种接法中相同。所有上界只需把余图量继续读到整条路或两臂读完，再舍去停时限制。

$\lambda$ 倍的低磁点数由[磁化损失 (3)](../conductance/duration.md#磁化损失的指数矩)逐路径控制。乘回 $e^Z$ 将实路上的场换成 $h/2$，对 $\Pi$ 多付四，对 $\mu$ 没有端点系数。普通情形下两种总质量之和由 $G$ 和[截断距离](exchange.md#固定数目标签的上界)给 $C B$。根圈下 $H(a,a)=U_V$，而 $\mu_{aa}$ 的出盒部分先逐路撤场，再用[同根触面 (4)](../../continuity/real-wick.md#反射图和二阶球谐)及六面并界，至多为 $C b_s\lesssim U$。具体在偶周期图取经过所需面及其对面的反射。零场的同根触面概率平方至多为两镜像点的二荷二点，距离 $2s$。可先用 Ginibre 补回正场，再用固定正场的周期极限和[三点与二荷上界 (3)](exchange.md#固定数目标签的上界)，不要求零场周期极限与自由极限相同。故 (1) 首行成立。

## 固定一对测试点

令 $i,j$ 任意，$C_{ij}=\cos(\theta_i-\theta_j)$。在以下两式中 $p'$ 表示整条或两条路读完后的振幅。有
$$
 \begin{aligned}
  \int(G(i,j)-G_{p'}(i,j))\,d\mu_{ab}
     &=-\operatorname{Cov}(Y_aY_b,C_{ij})
            + W(ai\mid bj)+W(aj\mid bi),\\
  \int(G(i,j)-G_{p'}(i,j))\,d\Pi_{ab}
     &\le C m^2 [K(a,i)+K(a,j)+K(b,i)+K(b,j)] .
 \end{aligned}                                                       \tag{2}
$$
首行在 $Y_aY_b C_{ij}$ 中按两枚 $Y$ 的实际配偶计算。$W$ 是[指定两对直接路](../arm/pairing.md#一次有号的横场检验)的质量。次行在 $z_a z_b z_i\bar z_j$ 及 $z_a z_b z_j\bar z_i$ 中保留 $a,b$ 各自到实际场的部分；剩余必有 $a,b$ 之一配到一枚指定负腿，另外两条路接场。先取指定直配，再在余图以 $m_V^2$ 上盖两条接场路，最后用 $\operatorname{Cov}(\cos(\theta_a+\theta_b),C_{ij})\ge0$。这也允许标签重合。

根圈时次行改用
$$
         \int(G(i,j)-G_{p'}(i,j))\,d\Pi_{aa}
                  \lesssim m [P_a(i)+P_a(j)],
            \qquad P_a(i)=\langle S_{aa}Y_i\rangle .
                                                                    \tag{3}
$$
这是先把 $a$ 的另一路一起读，见[二点损失 (9)](../conductance/duration.md#一对普通位置的损失)中的单个标记证明。

## 用横向响应控制协方差

记 $\tau_y$ 为平移。对任意相对位移 $c$，
$$
       \sum_y\langle S_{0c}\,\tau_y S_{0c}\rangle\lesssim m^2\chi .
                                                                    \tag{4}
$$
确实 $S_{0c}=X_0Y_c+Y_0X_c$。每一项先抽横路，余图两个纵腿由[异盒乘积 (2)](../conductance/block.md#一枚盒的两处标记)的证明至多付 $G(i,k)+m_V^2$，其中 $i,k$ 为这两枚纵腿的位置。用 $G=2K+H$ 和 $H\le m_V^2$ 后，固定一位移对平移求和，$K$ 的乘积用 Cauchy，$\sum_y K(0,y)^2\lesssim m^2\chi$ 由[近远平方和](../conductance/block.md#齐次场)，只需 $q\le1$。这是有限盒估计，正场下一致指数尾给任一固定场的周期极限。

对同样的平移和，$\cos(\theta_0+\theta_c)$ 的协方差至多为正弦的相关，由同号次乘。$\cos(\theta_0-\theta_c)$ 的平移和方差至多为前一余弦的平移和方差，直接用[两份差 (2)](../../lee/energy.md#两份的差)的带场版本并除以二。因此二者的平移和方差每单位体积都由 (4) 控制。$a=b$ 时，$Y_a^2=(1-\cos2\theta_a)/2$ 的相应方差每单位体积也至多为 $C\Theta_V U^2/\lambda$。

在 (2) 首行对 $(i,j)$ 作同步平移求和。两直配项由 $\langle S_{ab}S_{ij}\rangle$ 的固定倍数上盖，直接取两种有色配偶即可。对这项及协方差项，均先把同步平移和写成两个全体积和的配对除以体积，再用 Cauchy。普通两端下由 $Y_aY_b=[C_{ab}-\cos(\theta_a+\theta_b)]/2$ 及 (4) 付 $C m^2\chi$。根圈下改用另一端的真实 $\Theta_V$，付 $C \sqrt{\Theta_V}\, U m^2/\lambda$。次行和 (3) 分别用 $h\sum_i K(a,i)=m_V$ 及 $h\sum_i P_a(i)=2U_V$ 即可。故两种情形对任一固定位移的损失同步平移和，除以 $B$ 分别至多为 $C m^2/\lambda$ 和 $C (1+\sqrt{\Theta_V})m^2/\lambda$。

最后未削弱图在半径 $t$ 的环带有 $G(y,f_{y,t})\gtrsim g_t$。因点积随删弱而不增，停时坏点数可用末态同一位置的损失除以 $c g_t$ 上盖。乘 $\lambda$ 后只剩 $m^2/g_t\lesssim t/s$。乘 $W_0$ 的各档权并对二幂求和即得 (1)。
