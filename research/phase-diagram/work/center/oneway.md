# 只为半径向不利方向的移动付费

**研究推导，待复核。** 本页将[投影输运](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md)用于平方根坐标的单侧费用。半径在赤道处的奇性用单点磁化的二次上界和凹性分别消去。以下不要求有化学偏移的半径律本身满足 FKG 格条件。

## 单侧对偶测试

在有限维欧氏空间上记 $c(d)=|(d)_+|^2$，正部逐坐标取。$\mu,\nu$ 紧支，记
$$
       H=\min_{\pi\in\Pi(\mu,\nu)}\int c(y-x)\,d\pi(x,y) .
$$
则有逐坐标不减的一次连续可微函数 $U$，梯度有绝对 Lipschitz 常数，且
$$
               \nu U-\mu U\ge H,\qquad
               \mu|\nabla U|^2\le C H .                            \tag{1}
$$
由紧集上的 Kantorovich 对偶，取连续 $f,g$，满足 $g(y)-f(x)\le c(y-x)$，在最优计划上几乎处处取等。也可先在有限支撑的线性规划中取，再用代价变换和一致等度连续性取极限。写
$$
      B(z)=\inf_{x\in\operatorname{supp}\mu}
                  \left\{f(x)+\tfrac43 c(z-x)\right\},
        \qquad
      U(z)=\sup_w\{B(w)-4|w-z|^2\}.
$$
两个函数都逐坐标不减，$U$ 中可写 $w=z+d$ 来看出这一点。$U(z)\ge B(z)\ge g(z)$ 于 $\nu$ 的支撑上。在任意 $x\in\operatorname{supp}\mu$ 处有
$$
               U(z)\le f(x)+2c(z-x).
$$
确实逐坐标对 $\tfrac43 c(w-x)-4|w-z|^2$ 取上确界即得。$B(z)-(4/3)|z|^2$ 为凹函数，因此上确界在唯一点达到，且依赖 $z$ 的 Lipschitz 常数不超过 $3/2$，这是将凹函数的超梯度单调性用于两极大点得到的。故 $U$ 一次连续可微，梯度有绝对 Lipschitz 常数，亦有 $U(z)+4|z|^2$ 凸。在最优计划内的 $(x,y)$ 上，
$$
       U(x)\ge B(x)\ge g(y)-4c(y-x)=f(x)-3c(y-x).
$$
第二个不等式将 $g(y)-f(x')\le c(y-x')$ 与平方三角不等式 $c(y-x')\le \tfrac43c(x-x')+4c(y-x)$ 合并即可。因此
$$
    \nabla U(x)\cdot v\le 3c(y-x)+6|v|^2
$$
对所有 $v$ 成立，(1) 随即得到。

## 正实场中的投影

取有限四分量球面图，坐标为 $(X,W,Y,Z)$，各点单位长度。边强及每点总强度有共同上界。给定固定 $0<r_i\le1$，使用真实场 $h r_i X_i$，$0<h\le1$。在记录
$$
       R_i(z_i)=r_i\big(\sqrt{1-Y_i^2-Z_i^2},-\sqrt{Y_i^2+Z_i^2}\big),
          \qquad z_i=(W_i,Y_i,Z_i)
$$
上记有场、无场的边缘分别为 $\mu_h,\mu_0$。这里两个坐标分别为实际第一平面半径和第二平面半径的负值。对于记录上的任意概率律 $\nu$，有
$$
       \boxed{\qquad
       \min_{\pi\in\Pi(\mu_h,\nu)}
                 \int |(y-x)_+|^2\,d\pi
             \le \frac C h D(\nu\Vert\mu_0).
              \qquad}                                              \tag{2}
$$
右边也可以改用 $D(\nu\Vert\mu_h)$。$r_i=0$ 的点若没有相接的边则直接去掉。这里不用 $\mu_h$ 的任何体极限。

按[隐一符号后的平方恒等式](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)及[真实场版](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md)，在整个 $z$ 表上，$m_i$ 指给定 $z$ 后的 $X_i$ 条件均值，$M_{ij}$ 是两根腿分别到场的权。将 $X$ 符号的 Ising 单点条件律写出，有
$$
          0\le m_i\le C (1-|z_i|^2),\quad
             M_{ii}\le m_i^2,\quad
             m m^{\mathsf T}-M\succeq0 .
$$
第一式用单点条件场至多是 $C |X_i|$，乘回 $|X_i|$。为了光滑，先在 $R$ 两处根号内都加 $\epsilon>0$，写为 $R^\epsilon$。两个分量在 $z_i$ 的单位球上都是凹函数，并且
$$
                 m_i\|\partial_i R_i^\epsilon\|_{\rm op}^2
                       \le C r_i^2 .
$$

给任意光滑逐坐标不减 $U$，$\|\nabla^2 U\|_{\rm op}\le C_0$。把 $\mu_h$ 的原图权乘 $e^{\tau U(R^\epsilon)}$ 后归一。用[小曲率扰动的证明](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)，平方恒等式中多出的项为
$$
 -\tau\sum_{ij}M_{ij}
       [\partial_i R_i^\epsilon w_i]^{\mathsf T} U_{ij}''
                                      [\partial_j R_j^\epsilon w_j]
 -\tau\sum_{i,k} M_{ii} U'_{ik}
                       (\partial_i^2 R_{ik}^\epsilon)[w_i,w_i].
$$
对 $\tau\ge0$ 末项非负。首项用 $M=mm^{\mathsf T}-(mm^{\mathsf T}-M)$ 的两份 Gram 界，绝对值不超过
$$
               C \tau C_0\sum_i r_i^2 m_i |w_i|^2 .
$$
故在 $0\le\tau\le c h$ 上能被质量项 $\sum_i h r_i m_i |w_i|^2$ 的一半吸收。$c>0$ 只须按固定模型常数及 $C_0$ 选。在所引文的像稠密及方差证明中，对 $G(R^\epsilon)$ 用链式求导，得到新概率下
$$
             \operatorname{Var}_\tau G(R^\epsilon)
                 \le\frac C h\mathbb E_\tau|\nabla G(R^\epsilon)|^2 .
$$
以 $R^\epsilon$ 的律作底数，按[沿倾斜曲线的估计](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#二一个沿倾斜曲线的估计)应用于 $G=U$ 和 $G=|\nabla U|^2$。取充分小的 $c$ 就有
$$
           \log \mu_h\exp\{c h (U-\mu_h U)\}
                           \le C c^2 h\,\mu_h|\nabla U|^2 .           \tag{3}
$$
这里已令 $\epsilon\downarrow0$。对 (1) 的 $U$ 先作光滑卷积，保持坐标单调及梯度 Lipschitz 常数，极限恢复 (3)。

在两张平面半径上，$\mu_h$ 随机支配 $\mu_0$，其方向按所记的 $R$ 坐标。确实按[两平面分割](exchange.md#两个不同平面的倾斜)，无场律满足 FKG 格条件，且加场的密度比随第一平面半径逐点不减，由圆周图对实场和普通键的余弦比较得到。故 (3) 左边外面的期望可直接改作 $\mu_0$。用熵变分与 (1)，
$$
        c h H\le D(\nu\Vert\mu_0)+C' c^2 h H .
$$
再减小 $c$ 就得到 (2)。这个用法只要求无场到有场的支配，没有对 $\nu$ 另加场。

## 两份真实偏移

回到[两平面实场旋转](turn.md)中的物理坐标及[交换](exchange.md)的记录。任取两个正交平面 $P,Q$，记 $\lambda_P,\lambda_Q$ 为分别在其中一张平面作偏移 $t$ 后的真实半径表律。两平面外全部资料及各点两平面半径平方之和的共同边缘记为 $\gamma_t$。给定这张资料 $D$，每处四轴总半径为 $r_i(D)$，在四轴方向归一后是普通 $O(4)$ 图，边强为 $\beta_{ij}r_i r_j$。令 $A_i(D,h)$ 是这张条件图中沿 $P$ 内一根轴 $X$ 加场 $h r_i X_i$ 后的**单位方向**二次谐波 $X_i^2-W_i^2$ 的均值。

则有一份 $\lambda_P,\lambda_Q$ 的耦合保持全部 $D$，且
$$
 \boxed{\begin{aligned}
      \frac1V\mathbb E\sum_i\big[
         (\sqrt{x^P_{iP}}-\sqrt{x^Q_{iP}})_+^2
            &+(\sqrt{x^Q_{iQ}}-\sqrt{x^P_{iQ}})_+^2\big]\\
           &\le C\left[\frac{t^2}h+\frac1V\mathbb E_{\gamma_t}
                              \sum_i r_i^2 A_i(D,h)^{4/3}\right]
                         \qquad(0<h\le1).
 \end{aligned}}                                                      \tag{4}
$$
确实给定 $D$ 后，两份偏移记录对无场分割记录的熵各至多为 $CVt^2$，因角增压逐记录在 $[0,CVt^2]$ 内。将 (2) 分别用于 $P,Q$ 的两份律。中间两份实场律以[旋转费用 (2)](turn.md#平方半径与半径的两种代价)的半径版本接合。给定本点总半径后，中间那一步每处费用应乘 $r_i^2$。三份计划按中间记录的条件核粘合，逐项用正部三角不等式即得 (4)。可以先逐处选择最优计划再平均 $D$，因为有限图的条件分布在所有正半径上连续依赖 $D$，最优集合非空紧且有闭图，可用可测选择。这里的方向与 (2) 的两个坐标恰好一致。

在全部平面的交换中可固定 $P$，把其余各 $Q$ 的这份计划按共同的 $\lambda_P$ 粘合。如此不改变 $Q$ 自身两平面以外的记录，故 $\lambda_P$ 在第 $Q$ 张表上相对于 $\lambda_Q$ 的**半径下降**都有 (4) 的控制。待处理的是条件谐波的高矩和仅有半径下降二次费用时角增压的比较。
