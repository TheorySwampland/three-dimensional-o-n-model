# 磁化球面上的电荷代价

取[联合压强及其凸对偶](charge-direction.md)的三维模型、整数 $N\ge2$，固定有序温度。写 $m>0$ 为最大磁化，$A$ 为单个横向的牛顿核系数，$\rho=m^2/A,\ \lambda=A/m=m/\rho$。$P_j$ 表示相互正交的荷平面投影，化学势列本页改记为 $u$。记
$$
      I(x,b)=\sup_{u,H}\{u\cdot x+H\cdot b-\mathcal P(u,H)\}.
$$
这始终是体压强的凸对偶。约束在 $b=mn,\ |n|=1$，定义
$$
        J=\{j:P_j n=0\},\qquad r(x)=\sum_{j\in J}|x_j|,
             \qquad C_N=\frac{4\sqrt\pi}{3\sqrt{N-1}} .
$$
以下为研究证明，待复核。

## 结论

对每个固定 $x$，当 $t\downarrow0$ 时，
$$
 \boxed{\begin{aligned}
   r(x)=0:\qquad&
   \frac{I(tx,mn)}{t^2}\longrightarrow
            \frac1{2\rho}\sum_{j\notin J}\frac{x_j^2}{|P_j n|^2},\\
   r(x)>0:\qquad&
   \frac{I(tx,mn)}{t^2}\longrightarrow\infty,\qquad
   \limsup\frac{I(tx,mn)}{t^{3/2}}\le C_N r(x)^{3/2}.
 \end{aligned}}                                                       \tag{1}
$$
第二行的系数不含温度。对任意一组 $r(x)>0$，该行的上界按**全极限**取等，当且仅当下列两式同时成立。记 $p(h)$ 为齐次实场增压，$g_{hn}$ 为一个垂直于 $n$ 的平面在背景场 $hn$ 上的化学势增压，$h\downarrow0$。
$$
 \boxed{\begin{aligned}
        D(h):=p(h)-mh &\sim B h^{3/2},
              & B&=\frac{N-1}{12\pi}\lambda^{3/2},\\
        g_{hn}(v\sqrt h)&=o(h^{3/2})
              &&(0\le v<\sqrt\lambda\ \text{固定}).
 \end{aligned}}                                                       \tag{2}
$$
因此只要一组取等就有所有组取等，并且纵向的下一阶极限恰为横向自由场的 Wick 平方之和乘 $-1/(2m)$。未证明 (2) 或这个上界实际取等。

## 一　场垂直于荷平面时

先看一个平面，$n$ 垂直于它，$N\ge3$。由[联合压强 (1)、(3)](charge-direction.md#定理)，有局部一致的极限
$$
      \frac{g_{hn}(v\sqrt h)}h\longrightarrow
       G(v):=\frac\rho2\left(|v|-\frac{\lambda}{|v|}\right)_+^2,
                 \qquad G(0)=0 .                                     \tag{3}
$$
由 $g_{hn}(u)\ge \rho u^2/2-p(h)$，取一维凸对偶可将有界密度参数的最优 $v$ 限制到公共紧集，所以也有
$$
     \frac{e_{hn}(y\sqrt h)}h\longrightarrow
          G^*(y)=\sup_v\{vy-G(v)\}.
$$
右导数 $(G^*)'(0+)=\sqrt\lambda$。同时由[轴向质量公式 (1)](charge-mass.md#定理)知
$$
       \limsup_{h\downarrow0}\frac{\tau_{hn}}{\sqrt h}
        \le\lim_{y\downarrow0}\lim_{h\downarrow0}
                     \frac{e_{hn}(y\sqrt h)}{h y}
        =\sqrt\lambda .                                             \tag{4}
$$
未将后两个极限交换。若已知 $\tau_{hn}/\sqrt h\to\sqrt\lambda$，则 (2) 第二式中的压强对各个指定 $v$ 最终恒为零。(3) 单独只给 $o(h)$。

对任意个荷平面均垂直于 $n$ 的情形，记 $s=\|x\|_1$。将任一 $H$ 在固定 $n$ 且保持各平面转动的群下平均，可在 $I$ 中只取 $H=hn,\ h\ge0$。具体地，各平面旋转平均去掉平面分量，剩余正交补中用固定 $n$ 的正交群平均，再用实场反号。由[正交荷合并 (2)](charge-sum.md#定理)，
$$
       I(x,mn)=J_0(s),\qquad
       J_0(s)=\sup_{h\ge0,u\ge0}\{su-D(h)-g_{hn}(u)\}.                \tag{5}
$$
$g_{hn}$ 在此只需一个平面。

## 二　约束球面的二次型

对一般方向，在对偶中取 $t u,t^2H$ 后只让给定参数趋于极限，[联合公式的凸对偶 (6)](charge-direction.md#三体电荷能量及联合凸对偶)给 $t^{-2} I(tx,mn)$ 的下极限至少为
$$
        (2\rho)^{-1}\sum_{j}\frac{x_j^2}{|P_j n|^2}.
$$
该文的双共轭计算在闭球上成立，边界上各权恰为 $|P_j n|^2$，非零除零为正无穷，零除零为零。此处仅用固定对偶测试作下界，未把该文的内点一致收敛用到边界。

若 $r(x)=0$，由对每个偏移坐标单独的反号对称性，可在上确界中令 $u_j=0$ 于 $J$。该对称性可用每个平面内固定 $P_j H$ 的反射得到。写 $H=ha,\ h\ge0, |a|=1$。固定小场 $h>0$ 时，[有限图二次下界及正场流谱](charge-direction.md#一有限体积及下界)给出
$$
        \mathcal P(u,ha)\ \ge\
          p(h)+\tfrac12 \rho(h)\sum_j u_j^2 |P_j a|^2.               \tag{6}
$$
这里 $\rho(h)$ 是实场所在平面的正场刚度。位于 $a$ 的稳定子中的基本转动在零频处曲率为零，包含 $a$ 的基本转动为 $\rho(h)$，混合项由反号消失。故 (6) 对 $a$ 一致，且 $\rho(h)\to\rho$。

只计对偶表达式非负的参数。由 $\mathcal P(u,H)\ge\max(p(h),\rho\|u\|_\infty^2/2)$，
$$
   \|u\|_\infty\le C_x(t+\sqrt h),\qquad
   D(h)+mh(1-n\cdot a)\le C_x t(t+\sqrt h).                          \tag{7}
$$
[纵向下界 (4)](next-square.md#结论)积分给
$\liminf_{h\downarrow0}D(h)/h^{3/2}\ge B$。因此 $D(h)>0$ 于 $h>0$，且在离零区间由凸性至少线性增长。(7) 迫使 $h\to0$。任取上极限列。若 $h/t^2$ 有界，则 $u/t$ 有界，用缩放压强在紧集上的收敛给所需上界。若 $h/t^2\to\infty$，则 $a\to n$，(6) 对所有使用的平面都给正的极限二次系数。舍弃 (7) 左端损失逐坐标优化，即得 (1) 第一行。

## 三　球面约束下的上界

回到 (5) 并令 $s\downarrow0$。同 (7) 有 $h=O(s),\ u=O(\sqrt s)$。确实当 $h\ge s^2$ 时 $h^{3/2}\lesssim s\sqrt h$，其余情况直接成立。若沿一列对偶表达式至少为 $c s^{3/2}$，还必有 $u\gtrsim\sqrt s$，由 (7) 便有 $h\gtrsim s$。于是 $g_{hn}(u)\le su=O(s^{3/2})=o(h)$。(3) 迫使
$$
              \limsup u/\sqrt h\le\sqrt\lambda.
$$
故
$$
    \limsup_{s\downarrow0}\frac{J_0(s)}{s^{3/2}}
       \le\max_{z\ge0}\big(\sqrt{\lambda z}-B z^{3/2}\big)
       =\frac{2\lambda^{3/4}}{3\sqrt{3B}}=C_N .                       \tag{8}
$$
唯一最大点是 $z_*=\sqrt\lambda/(3B)$，这里 $z$ 是 $h/s$ 的极限。

对同时有两类坐标的 $x$，按 $J$ 及其补集拆成 $x^0,x^1$。对偶上确界中只开 $J$ 中的化学势得下界，凸性给任意 $0<b<1$ 的上界，
$$
  J_0(t r(x))\le I(tx,mn)
    \le(1-b)J_0(t r(x)/(1-b))+ b I(t x^1/b,mn).
$$
第二项可用 (1) 已证的第一行。先固定 $b$ 再令 $b\downarrow0$ 得到上界。两边与 $J_0(t r(x))$ 之差还是 $o(t^{3/2})$，因为非负凸函数 $J_0(s)=O(s^{3/2})$ 的正半轴次梯度在小 $s>0$ 为 $O(\sqrt s)$，在 $2s$ 处取割线即可。因此 (1) 第二行全极限取等恰是 (8) 全极限取等。

## 四　取等判据

若 (2) 成立，在 (5) 取 $h=z_*s,\ u=v\sqrt h$，先送 $s\downarrow0$ 再送 $v\uparrow\sqrt\lambda$，即有 (8) 的反向下界。

反之，对所有小 $s>0$ 选取 (5) 中误差不超过 $s^2$ 的参数 $(h_s,u_s)$。若 (8) 按全极限取等，第三节中唯一最大点及两份非负损失给
$$
    h_s/s\to z_*,\qquad u_s/\sqrt{h_s}\to\sqrt\lambda,\qquad
    \frac{D(h_s)}{h_s^{3/2}}\to B,\qquad
    \frac{g_{h_s n}(u_s)}{h_s^{3/2}}\to0.                            \tag{9}
$$
要回到每个 $h$，固定 $v<\sqrt\lambda,\ v\ge0$。取充分小 $\delta>0$，使 $v<\sqrt{\lambda(1-\delta)}$，并取 $s_\pm=(1\pm\delta)h/z_*$。则对充分小的 $h$，
$$
       h_{s_-}<h<h_{s_+},\qquad u_{s_\pm}\ge v\sqrt h .
$$
在**同一个**偏移 $v\sqrt h$ 下，对
$H\mapsto\mathcal P(v\sqrt h,Hn)-mH$ 用两端凸插值。端点按 (9) 及偏移的单调性至多为
$(B+o(1))h_{s_\pm}^{3/2}$，故
$$
    \limsup_{h\downarrow0}
       \frac{D(h)+g_{hn}(v\sqrt h)}{h^{3/2}}\le B(1+\delta)^{3/2}.
$$
送 $\delta\downarrow0$，结合 $D$ 的下界即得 (2)。

由 $D$ 的凸性，在 $(1\pm\delta)h$ 上取割线再送 $\delta\downarrow0$，(2) 第一式等价于
$$
            M(h)-m\sim \frac{N-1}{8\pi}\lambda^{3/2}\sqrt h .
$$
由[严格零场及齐次弱场的取等结论 (4)](massless-square.md#结论)，沿全部 $R\to\infty,\ h_R R^2\to a\in[0,\infty)$，按真实均值中心化、用 $R^{-2}$ 定标的纵向窗就与横向场联合收敛到该 Wick 平方。这里仅给出了从体压强凸对偶取等到场极限的方向。
