# 删圈后相同远端的两种局部位置律

**研究推导，待复核。** 采用[联合占用](jointtime.md)的记号和全部假设，固定有限 $N\ge3$。下面给出 $\ell<1$ 时必有的现象。两份位置律在完整删除历史和真点位置上渐近互相奇异，但仅在完整删除历史上有一致正的交叠。这里只得到必要条件。

## 定义及顺序

取固定非负光滑紧支磁窗 $f,g$，$m(f)=1,\ g\ne0$。另取非负光滑紧支位置窗 $v$，$\int v=1$。$p_R$ 为半径 $R$ 至 $2R$ 的光滑径向概率窗。各磁窗用 $r^{-3}g_r^{-1/2}$ 定标。置
$$
            A=\bar z_w^2 z_{p_R},\qquad
            P(x)=(G*g)(x),\qquad J=G(f,g),\qquad
            d\lambda_r(i)=r^{-3}v(i/r).
$$
取 $\psi\ge0$ 光滑，支于单位至二倍球壳，$\alpha\int\psi G=1$。所有 $f,g,v$ 的支撑位于第一壳内侧且留正间隙。具体选 $j_0$ 充分大，令
$$
            V_n(x)=n^{-1}\sum_{j=1}^n 4^{-2(j+j_0)}
                                   \psi(4^{-j-j_0}x).
$$
给定 $t>0$，在全图按 $t V_n(i/r)/(r^3 b_r)$ 做[全轴删除 (6)](../traceaxis/active.md#时间衰减)，历史为 $D$，其概率律记为 $\mathbb P$，末图矩记为 $\langle\cdot\rangle_D$。使用末图实际半径，定义
$$
 \begin{aligned}
     B_i &=\frac{\langle A z_i\rangle_D}{h\sqrt{g_r}},&
     C_i &=\frac{\langle A z_i^2\bar z_g\rangle_D}{h\alpha b_r},\\
     D_i'&=\frac{\langle A z_i z_f\bar z_g\rangle_D}{h\sqrt{g_r}},&
     E_i &=\frac{\langle A z_i^2 z_f\bar z_g^2\rangle_D}{h\alpha b_r}.
 \end{aligned}
$$
这四个量非负。用 $[B]=\int B_i\,d\lambda_r(i)$，其它同理。先送热力学极限，再取格距极限，再依次送 $R\to\infty$、$n\to\infty$，记合成极限为 $\lim_*$。最后一步才送 $t\to\infty$。可以一直在足够大有限周期图沿对角列使用，任一未说明存在的极限只取上极限或下极限。

## 两种交叠

令 $f=v$。若 $\ell<1$，有
$$
  \boxed{\begin{aligned}
   \lim_{t\to\infty}\lim_*\,\mathbb E[\sqrt{BE}] &=0,\\
   \liminf_{t\to\infty}\liminf_*\,\mathbb E\sqrt{[B][E]} &>0 .
  \end{aligned}}                                                     \tag{1}
$$
两行分别是 $\mathbb P(dD)d\lambda_r(i)$ 上以 $B_i,E_i$ 加权的两份测度，以及它们投影到 $D$ 后的亲和度。将各自除以总质量也成立。

第一行只需逐图不等式
$$
                         B_i E_i\le 2 C_i D_i'                     \tag{2}
$$
及后述均值。事实上冻结 $A z_i$，加负荷源 $e^{\mathrm i\bar z_g}$，对另外两枚正腿 $z_i,z_f$ 各留零、一次项。把各参数乘 $\mathrm i$ 后在上半平面读，得到实稳定式
$$
                       B_i+C_i x+D_i' y+\tfrac12 E_i xy ,
$$
其中第一枚可选腿的参数另按 $\sqrt{g_r}/(\alpha b_r)$ 放大，整式除以 $h\sqrt{g_r}$。这用[固定标号和多仿截断](charge.md#任意标号同时换表)，纯虚源用开域逼近。实稳定 Rayleigh 式给 (2)。

## 均值

记 $a_t=1-\ell+\ell e^{-t}$。有
$$
 \boxed{\begin{aligned}
     \lim_*\mathbb E[B] &= a_t,\\
     \lim_*\mathbb E[C] &= 2\ell e^{-t}\int v P,\\
     \lim_*\mathbb E[D'] &= a_t\int v(P+J),\\
     \lim_*\mathbb E[E] &= 2a_t\int vP^2+4\ell e^{-t}J\int vP .
 \end{aligned}}                                                     \tag{3}
$$
这里 $f,v$ 可不同。先按每种配对打开全部普通链。对 $D$ 的平均恰好是在原图上给每条链乘 $e^{-tL(V_n)}$。如果同一点的两个半端合成一枚时间，它们的两段指数也合并成同一份权。下面始终先固定 $t$。

对 $B$ 直接用[联合占用](jointtime.md#结论)。在 $R\to\infty$ 时到 $p_R$ 的臂在每个给定紧集上时间趋零。由[布朗壳平均](third.md#回到正测度)，随后 $n\to\infty$ 时到 $v$ 的臂的 $L(V_n)$ 在有时间格子趋一，在空格子为零，得到第一行。

对 $C$，两根外腿接到同一个 $i$ 的部分不加衰减时为直接桥上一枚时间乘余图 $p_R,g$ 的二点。按[直接一访 (2)](finite.md#结论)是 $O(1/R)$，故加衰减后亦可舍去。余项一臂接 $p_R$，另一臂沿 $w\to i\to g$ 合并。由[时间切口 (5)](../traceaxis/active.md#普通链的绝对时间)，两枚同号腿有两个接法，故恰为
$$
       \frac{2}{\alpha}\int L_2(v)
        \exp[-t(L_1+L_2)(V_n)]\,d\pi_{p_R g}.
$$
在所取极限中 $L_2(v)$ 已使第二臂必在有时间格子，得到第二行。

对 $D'$，先留一臂接 $p_R$，另一臂接 $f$ 或 $v$。余下分别是余图上一条 $v\to g$ 或 $f\to g$ 的普通链。若先不给这条链加衰减，由[接入余图](jointtime.md#结论)及布朗壳平均，所得极限正是第三行。对 $E$ 留两类项。

* 一臂接 $p_R$，另一臂接 $f$。把 $i$ 的两根腿和两根 $g$ 腿留在余图，先不给这两条链加衰减。由同一余图的 Wick 张量及磁窗极限，得到 $2a_t\int vP^2$。
* 一臂接 $p_R$，另一臂合并为 $w\to i\to g$。将余下的 $f\to g$ 一条链留在余图，先不给它加衰减。两枚 $g$ 的两种选择及 $C$ 的计算给出 $4\ell e^{-t}J\int vP$。

在 $t=0$ 时上述保留项已占满总量，因而未计的其它各项在 $R\to\infty$ 时消失。
确实 $D'$ 的总量由[普通磁源](source.md#任意有限图列)得 $\int v(P+J)+o_R(1)$。对 $E$，把 $p_R$ 作为对磁源正腿的微分。由[送远后的外势一次项](alive.md#先把一条臂读成一次系数)，再除以二以后，无磁去高斯表中一枚正真点的贡献是
$$
                    U V^2+2\ell V,\qquad
        U=\lambda\int f,\quad V=\mu P(x).
$$
乘 $e^{\lambda\mu J}$ 后取 $\partial_\lambda\partial_\mu^2$ 即得 $2P^2+4\ell JP$。所有被舍去的配对项非负，故加衰减也不影响结论。

## 余图几条链的衰减代价

用 $1-e^{-t x}\le t x$。在上节每一种情形，对尚未衰减的余图链取其总时间 $L(V_n)$。这笔代价在上述极限中为零。

取矩阵 $T=\operatorname{diag}(1,1,-2,0,\ldots)$。对余图的一条 $\phi\to g$ 普通链，其 $L(V_n)$ 积分恰是
$$
                      \langle z_\phi\bar z_g D_T(V_n)\rangle_q .
$$
对从 $i$ 到 $g$ 的两条链，含原有配对系数后的总时间积分是
$$
                      \langle z_i^2\bar z_g^2 D_T(V_n)\rangle_q .
$$
这是因为标记在平面上为单位阵，自成的一枚标记迹为零，故只有在所列链上的项。余图读数的归一与上节相同，第二式再对 $i$ 按 $d\lambda_r(i)/(\alpha b_r)$ 积分。可去掉接入臂的衰减作上界。此前若有接入臂上的一枚 $L_2(v)$，照样保留。

固定 $n,R$，先用[两臂余图极限](higher.md#结论)。余图一枚标记和两磁窗只给 $\alpha\int V_n(G*\phi)P$，余图上一枚真点及两个 $g$ 时给 $4\alpha\int v(x)P(x)\int G(x-y)V_n(y)P(y)\,dy\,dx$。这些都为 $O(1/n)$，因为第 $j$ 枚壳的总质量为 $O(4^{j+j_0}/n)$，两根从固定紧集到壳的核各付 $O(4^{-j-j_0})$。接入臂自身的质量及所需一访矩在 $R\to\infty$ 时有界。故余图的衰减可以撤去，(3) 证毕。

## 只看删除历史

现在取 $f=v$。逐个 $D$ 先开到 $p_R,f$ 的两条接入臂，余量为 $q$。其按 $2/h$ 除过的质量正好为 $[B]$。令
$$
           X(q)=\int\frac{\langle z_i^2\bar z_g^2\rangle_q}
                                  {\alpha b_r}\,d\lambda_r(i),
            \qquad Y(D)=\int X(q)\,d\pi^D_{p_R f} .
$$
按 $E$ 中的第一类配对，$0\le Y\le[E]$ 且
$$
                 \lim_*\mathbb E Y=2a_t\int vP^2 .
$$
另一方面有与 $t$ 无关的上界
$$
               \limsup_*\mathbb E\frac{Y^2}{[B]}\le C ,              \tag{4}
$$
在 $[B]=0$ 处取比值为零。先用 Cauchy，上式左边由
$$
     \mathbb E\int
          \left\langle\left|\int z_i^2\,d\lambda_r(i)/(\alpha b_r)\right|^2
                                   |z_g|^4\right\rangle_q
                                             d\pi^D_{p_R f}
$$
控制。
展开全为非负的平面荷配对，由时间衰减式可直接舍去 $D$。剩下原图两臂及其余图张量与磁窗的固定阶极限，在每个固定 $R$ 都是同一个有限的 Wick 矩，得到 (4)。

终于
$$
                 \mathbb E Y
                      \le\left(\mathbb E\sqrt{[B][E]}\right)^{2/3}
                                      \left(\mathbb E\frac{Y^2}{[B]}\right)^{1/3}.
$$
这就给出 (1) 的第二行。特别在假设 $\ell<1$ 下，障碍已可限制在**给定同一份历史之后真点位置的分配**，不必先证明删除历史相对于真空有密度矩。上面全部论证也允许将 $v=f$ 固定为任意更小的非零概率窗。这里尚未得到可随格距缩小的相对结论。
