# 沿一条角桥扣去振幅，改进逐层首达所用的终窗平方和

**研究推导，待复核。** 固定有限整数 $N\ge3$。沿用[逐层首达](../predict/growth.md#结论)的三维最近邻球面模型、[磁化率阈值及偶周期态](../shift/README.md#临界设定)、两窗与记号。本文不用 W。要控制的是同一张条件 XY 图的二点平方。把其中一份二点写成一条实际时间桥，再把另一份二点沿这条桥的变化积分到末端。变化率中出现一份带两种不同负腿的二荷，求矩时仍可保留两种腿的尺度。

末节[按终点分别截断](#单独截断每个终点并控制全期望)给出更强的全期望结论。在 $x=1$ 的反设下，式 (1) 的总幂可以降到任意充分接近且大于 $31/21$ 的数。

## 改进

取
$$
   x<u<6/5,\quad p<v\le u,\quad v\ge1,\qquad
   \lambda=3-u,\quad \sigma=3-v,\qquad
   s_* =5-\frac{23\lambda+31\sigma}{24}
       =\frac{23u+31v-42}{24}.
$$
其中 $x=\limsup\log_R X_R$，$p=\limsup\log_R(R^3 b_R)$，$X_R$ 是普通二点的盒和，$b_R^2$ 是二荷的轴向二点。对[原稿的终窗](../predict/growth.md#单个终窗的平方和) $f$，用实际半径的角二点 $g_a$，$a_i=|z_i|^2$，$z_i=s_i^1+\mathrm i s_i^2$。则
$$
   \boxed{\quad
      \limsup_{\rm vol}\mathbb E_a\sum_{|h|\le R/4}
           \sum_{y\in\mathcal D_h}
           \left(\frac{g_a(y,f)}{a_y}\right)^2
                   \lesssim R^{1+s_*} .
   \quad}                                                         \tag{1}
$$
每个 $R$ 先送偶周期体积。故[逐层大偏离的 (1)、(7)](../predict/growth.md#同一终点上的检验)中可以取
$$
   s=\min\{(u+v)/3,s_*\},\qquad \gamma=2-u-s ,
$$
其它条件不变。确实原证明只在控制 $\sum_h T_h$ 时引入 $s$，以 (1) 代原来的 (3) 后，按原证明取 Markov 界、逐层 Cauchy、首个公共点拼合以及删小响应即可。

例如若 $x=1$，取 $v=u$ 向一逼近，$1+s_*$ 趋于 $3/2$，从而可迫使首个公共点以趋一的概率出现
$g_a(k,y)/a_k>R^\tau d(k,y)^{-2}$，对任意固定 $0<\tau<1/4$ 成立，终点选在原稿 (7) 所保证的承载首达质量的集合内。更一般地，$x<23/21$ 时可取 $v=u<23/21$ 和 $u-1<\tau<\gamma/2$，因这时 $2(u-1)<(15-13u)/4$。每对事先指定的点的异常概率仍趋零。

## 固定终点和一根活动腿

先在有限零场图上取非负窗 $f$，固定点 $y$。令
$$
  G_i=\langle z_i\bar z_f\rangle,\quad
  F_m(i)=\langle z_i^m\bar z_f^m\rangle,\quad
  D_i=G(i,y),\quad P_i=\langle z_i^2\bar z_y^2\rangle,\quad
  V=G(f,f).
$$
这里及下文 $G_y=G(y,f)$。取任意点集 $B$，$\mu_{fy}$ 是原物理图从 $f$ 到 $y$ 的未归一普通桥。我们有
$$
 \begin{aligned}
 \mathbb E_a g_a(y,f)^2
  &\lesssim F_2(y)+\|f\|_1\mu_{fy}(\text{访问 } B^c)\\
  &\quad+\sum_{i\in B} f_i G_i D_i\\
  &\quad+\sum_{i\in B}
     (G_iP_i)^{1/4}\big(D_i F_2(i)\big)^{2/3}
     \big(V D_i^2 F_3(i)+G_y D_i F_4(i)\big)^{1/12}.
 \end{aligned}                                                     \tag{2}
$$
常数允许依赖 $N$、最大度和正耦合的上下界。

给定 $a$，把平方的一份写成 $\mu^a_{fy}$ 积分，沿路扣去实际时间得到当前表 $r$。另一份 $g_a(y,f)$ 写成路终值加沿程下降。终值积分由[两块卷积](../decay/color.md#在同一张角图读整条路)换回原图两条指定桥，放开指定配法至多 $F_2(y)$。若路访问 $B^c$，原值至多 $\|f\|_1$，可单独用出盒项支付。留在 $B$ 的路在点 $i$ 的停留中标记当前时间，记
$$
 \begin{gathered}
    t=r_i,\quad
    g=g_r(i,y),\quad h=g_r(i,f),\\
    J=\langle z_i^2\bar z_y\bar z_f\rangle_{2,r}.
 \end{gathered}
$$
同一角图上有
$$
     0\le \partial_{r_i}g_r(y,f)
      \lesssim \mathbf1_{\{i=y\}}h/t+ f_i g/t+J/t^2 .               \tag{3}
$$
左侧用余弦 Ginibre。右侧是[角图上的方差导数](../decay/color.md#切成前臂后在当前角图上比较)的混合版。具体地，逐个固定 $f$ 内的点 $l$。取 $X=\sqrt2\,s^1$ 和 $Y=\sqrt2\,s^2$，给定各点 $X^2$ 后两个符号图为 Ising，振幅表满足格条件。故 $X_y X_l$ 与 $X_i X_j$ 的协方差非负，与 $Y_iY_j$ 的协方差非正。两者之差为 $\langle z_i z_j\bar z_y\bar z_l\rangle_{2,r}$，这是实色恒等式对两端极化。该差等于
$\langle X_iY_j(X_yY_l+X_lY_y)\rangle_{2,r}$，
对邻点 $j$ 按[移动一个实标签](../../twoplane/current.md#移动单个实标签)将 $Y_j$ 移至 $i$，上界损失 $C/t$。作用求导另付 $C/t$，显式端腿给前两项。以 $f_l$ 求和即得 (3)。

在标记处切开，后段质量是 $g$。前段及当前振幅的联合测度写成
$$
            d\Lambda_i=d\mu_{fi}(\omega')\,d\rho_q(r),
$$
$q$ 为物理图扣除前段实际占时后的表，$\rho_q$ 是该表下的平面振幅律。这里再次用了两块卷积。放开留盒条件后，(3) 右侧乘 $g$ 再按 $\Lambda_i$ 积分即可。当 $i=y$ 时 $g=t$，$\int h\,d\Lambda_y\le F_2(y)$。另一显式端腿用 $g/t\lesssim1$ 及 $\int g\,d\Lambda_i\lesssim G_iD_i$，前者由[删有向边](../shift/angle.md#一张角图上从首达到平方)，后者由接回前段后与真空抽对。

## 混合二荷的四阶矩

在同一张当前角图用[双角比较](../energy/window.md#单点上的两个不同阶荷)，得到
$$
   g^4\le t r_y\langle z_i^2\bar z_y^2\rangle_{2,r},\qquad
   J^4\le t^2 r_y
         \langle z_i^4\bar z_y^2\bar z_f^2 |z_f|^2\rangle_{2,r}.
$$
第二式在两份 $J$ 中分别固定窗腿，和荷为 $z_i^4\bar z_y^2\bar z_f^2$，差荷求和带出 $t^2 r_y\langle|z_f|^2\rangle_{2,r}$。先用 Cauchy 求和，继以余弦 Ginibre 合并 $|z_f|^2$，其两端互换等权。于是
$$
 \begin{aligned}
   \int g^4/t\,d\Lambda_i &\lesssim G_i P_i,\\
   \int J/t^2\,d\Lambda_i &\lesssim D_i F_2(i),\\
   \int J^4/t^5\,d\Lambda_i &\lesssim
                  V D_i^2 F_3(i)+G_y D_i F_4(i).
 \end{aligned}                                                    \tag{4}
$$
确实三行在当前角图分别剩下 $0,2,3$ 次逆幂，所用单表在 $i$ 分别有 $2,2,4$ 根同号腿。按[逆幂平均及前段拼回](../decay/color.md#在重新平均之前保留逆幂)，先将 $t$ 的逆幂转成 $q_i$ 的逆幂，再用剩余接合与空槽的 Dirichlet 矩及局部重数界吸收。把前段在 $i$ 染正、在 $f$ 染负，放开指定配法，前两行分别得到
$\langle z_i^3\bar z_y^2\bar z_f\rangle$ 和
$\langle z_i^3\bar z_y\bar z_f^2\rangle$，
分别抽掉 $\bar z_f$ 和 $\bar z_y$。第三行得到
$$
              \langle z_i^5 z_f\bar z_y^2\bar z_f^4\rangle .
$$
按[多标签与真空交换](../../../large-charge/labelexchange.md#多标签交换)先抽唯一的 $z_f$，可配到一枚 $\bar z_f$ 或一枚 $\bar z_y$。再抽剩余的所有 $\bar z_y$，就给 (4) 末行的两项。此处保留了第二种配法。

最后用
$$
      gJ/t^2=(g^4/t)^{1/4}(J/t^2)^{2/3}(J^4/t^5)^{1/12}.
$$
由 Hölder 和 (4) 证得 (2)。

## 终窗求和

回到三维，$y$ 允许在目标带及相邻一层内。先固定 $R$ 以及足够大的盒 $B=Q_M$，取热力学上极限再送 $M$ 趋于无穷。出盒项消失。事实上按[单点命中](../../traceaxis/slope.md#同一点的时间分布)和抽对，经过 $Q_M$ 内边界的质量在热力学上极限至多
$C\sum_{i\in\partial Q_M}G_iD_i\lesssim_R M^{2-2\lambda}$。
下文其余右端均在无限态估计。

记 $A=\sqrt{X_R/R^3}$。窗满足 $\|f\|_1=1/A$，$V\lesssim1$，$G_y\lesssim A$，$A\lesssim R^{-\lambda/2}$。设 $L=1+|i-y|_\infty$。按轴值比较，
$$
          D_i\lesssim L^{-\lambda},\qquad P_i\lesssim L^{-2\sigma}.
$$
取足够大固定 $C$。在 $L\le CR$ 内，由[盒窗一访](../../twoplane/average.md#结论)及 $X_R$ 的普通盒和比较，
$$
       G_i\lesssim A,\qquad F_2(i)\lesssim R^{-\sigma}.
$$
这里可用 $\max\{\sigma,3/2\}<\rho<3$ 的二荷包络。在 $L>CR$ 时，由[两根腿距中心可比的逐点界](../../twoplane/average.md#从近端换到一座可平均的盒)有
$$
       G_i\lesssim A^{-1} L^{-\lambda},\qquad
       F_2(i)\lesssim A^{-2}L^{-\lambda-\sigma}.
$$
还可用[逐点衰减](../../../continuity/prediction.md#逐点的尺度比较)
$G_i\lesssim A(R/L)$ 和 $F_2(i)\lesssim(R/L)L^{-\sigma}$，
因为距中心可比的逐点界中普通轴值因子至多 $C A^2(R/L)$。这两组界分别用于不同因子，避免把 $A$ 的上界用于它的倒数。

按[同号抽对与对数凹性](../energy/window.md#在实际停留时间内切开)有
$F_3(i)\lesssim F_2(i)^{3/2}$，$F_4(i)\lesssim F_2(i)^2$。
在近、远两区都成立
$$
       G_y\sqrt{F_2(i)}\lesssim L^{-\lambda},
$$
因 $\sigma\ge\lambda$，远区用带 $A^{-2}$ 的估计。因此 (2) 末行的每个被加项至多
$$
     C G_i^{1/4} F_2(i)^{19/24}\,L^{-5\lambda/6-\sigma/2}.
$$
在 $L\le CR$ 内求和，因 $5\lambda/6+\sigma/2<3$，得
$$
              C R^{3-(23\lambda+31\sigma)/24}.
$$
在远区的每个二进档，使用带 $R/L$ 的两界，得到
$$
 C R^{-\lambda/8}(R/L)^{25/24}
      L^{3-5\lambda/6-31\sigma/24}.
$$
这里 $3-5\lambda/6-31\sigma/24<0$，故求和也至多近区的界。(2) 中的 $F_2(y)$ 和显式窗腿项分别至多 $C R^{-\sigma}$ 和 $C R^{-\lambda}$，均被吸收。

最后在目标带上由 [删有向边](../shift/angle.md#一张角图上从首达到平方) 有
$g_a(y,f)/a_y\lesssim\sum_{j\sim y}g_a(j,f)$，因终窗与目标带分离。用刚才的逐点上界并求和 $O(R^3)$ 个点，得到 (1)。

这个估计控制了一端为宏观窗的条件角核。拼合回桥后，以时间标记选出的点 $k$ 和首达终点 $y$ 都可依赖振幅表，(2) 没有给出在这种选择下的异常概率上界。还未从中排除慢增长，也未建立截断四点的非零性。


## 在高概率振幅集上消去单点峰值

若还满足 $p<9/8$，在逐层大偏离结论中可让 $s$ 再与下式取小，
$$
     s_{**}=\max\left\{5-\frac{34}{15}\lambda,\
                       5-\frac94\lambda-\frac{\theta}{10}\right\},
     \qquad 0<\theta<\frac{9-8p}{20}.                              \tag{5}
$$
例如 $x=1$ 时可取任意充分接近但大于 $99/200$ 的 $s$，故允许任意 $0<\tau<101/400$。这里改进的是高概率集上的估计，未把 (5) 代入全期望 (1)。

固定 $a$，记
$$
   D_a(f)=g_a(f,f)^2-\langle(\sqrt2\,s_f^1)^4\rangle_{2,a}/3.
$$
在同一张角图上有
$$
            \sup_j g_a(j,f)\lesssim D_a(f)^{1/4}.
$$
确实以半径乘入窗权及边强后可用[实场下移动探针 (1)](../shift/field.md#范围和结论)，常数与图、边强和单点位置无关。给 $\sqrt2\,s_f^1$ 加大小 $b=D_a(f)^{-1/4}$ 的场，单点 $\sqrt2\,s_j^1$ 均值绝对值至多 $\sqrt2$，与 $b g_a(j,f)$ 的差至多 $C b^3 D_a(f)^{3/4}$。零亏损时令 $b$ 任意大。由[角图亏损与方差 (9)](../decay/color.md#临界后果)，
$$
    \limsup_{\rm vol}\mathbb E D_a(f)
       \lesssim_\epsilon R^{-(9-8p)/5+\epsilon}.
$$
这里期望恰等于物理四阶亏损加 $g_a(f,f)$ 的方差，二者按同一窗权计算。当前小盒窗与文献中标准化盒窗相差有界倍数。故事件 $\mathcal G=\{\sup_j g_a(j,f)\le R^{-\theta}\}$ 的概率趋一，且在其上对每一份扣量后的表 $r$ 仍有 $g_r(y,f)\le R^{-\theta}$，由角图单调性。

只在 $\mathcal G$ 上积分 (2) 的左侧。重复该式证明，切开以后可保留 $g_r(y,f)\le R^{-\theta}$，其它依赖整路的条件均可丢掉。沿用 (3) 的变量，写
$$
    K_{ab}=\langle z_i^3\bar z_y^a\bar z_f^b\rangle_{2,r}
             \quad(a+b=3),\qquad V_r=g_r(f,f).
$$
这里 $a,b$ 只是下标。两次双角比较给
$$
 \begin{aligned}
    J^2 g^2 &\le t K_{21} h,\\
    J^2 h^2 &\le t K_{12}\langle z_i\bar z_y |z_f|^2\rangle_{2,r}
             \lesssim t K_{12}(g V_r+h g_r(y,f)).
 \end{aligned}
$$
第一行舍去 $r_y\le1$，第二行末步在角图与真空抽对。若第二行括号第一项较大，把第一行平方后乘第二行，约去 $h^2g$，得 $J^6g^3\lesssim t^3 K_{21}^2K_{12} V_r$。若第二项较大，直接相乘约去 $h^2$，得 $J^4g^2\lesssim t^2 K_{21}K_{12} R^{-\theta}$。零值由 $J\lesssim gh$ 处理。因此
$$
 \begin{aligned}
 \frac{gJ}{t^2} \lesssim
  \left(\frac{J}{t^2}\right)^{3/5}
  \left(\frac{g^4}{t}\right)^{1/5}
     \left[
       \left(\frac{K_{21}}{t^3}\right)^{2/15}
       \left(\frac{K_{12} V_r}{t^3}\right)^{1/15}
       + R^{-\theta/10}
       \left(\frac{K_{21}}{t^3}\right)^{1/10}
       \left(\frac{K_{12}}{t^3}\right)^{1/10}
     \right].
 \end{aligned}                                                     \tag{6}
$$

为简洁，后文用普通指数控制全部二荷。设 $A_i=G_i$，$B_i=L^{-\lambda}$，这里 $L=1+|i-y|_\infty$。以下各积分上界写成其热力学上极限，右侧用无限态。由 (4) 及同号抽对，
$$
   \int J/t^2\,d\Lambda_i\lesssim A_i^2 B_i,\qquad
   \int g^4/t\,d\Lambda_i\lesssim A_i B_i^2 .
$$
同样有
$$
   \int K_{21}/t^3\,d\Lambda_i\lesssim A_i^2 B_i^2,\qquad
   \int K_{12}(1+V_r)/t^3\,d\Lambda_i\lesssim A_i^3 B_i.
$$
确实根点仍余三枚正腿以支付逆幂，拼回的 $K_{21},K_{12}$ 各剩四根正腿均在 $i$，逐对抽取即可。多出的 $V_r$ 先用角图余弦 Ginibre 并入同表，再拼回，额外的 $z_f$ 若配至 $\bar z_y$ 则至多 $C G_y A_i^4$。上文近、远两区分别用 $A_i\lesssim A$ 和 $A_i\lesssim A^{-1}L^{-\lambda}$ 给 $G_y A_i\lesssim B_i$。

用 Hölder 对 (6) 两项分别积分，至多
$$
         C A_i^{28/15} B_i^{4/3}
            + C R^{-\theta/10} A_i^{19/10} B_i^{13/10}.
$$
按上节的 $A_i\lesssim R^{-\lambda/2}\min(1,R/L)$ 在 $i$ 求和。两项的近区距离幂均小于三，远区加上 $A_i$ 的衰减幂后均大于三。再数 $O(R^3)$ 个目标点，得 $C R^{1+s_{**}}$。显式窗腿和 $F_2(y)$ 仍可吸收。最后用删有向边处理逆振幅，在 $\mathcal G$ 上作 Markov 界即可。这项加强仍保留了由回桥选出的两端同时依赖振幅的问题。



## 单独截断每个终点并控制全期望

实际上 (6) 允许按每个 $y$ 各取自己的事件。因此无需 $p<9/8$ 就可改进 (1)。保持开头的 $u,v,\lambda,\sigma$，令
$$
 s_{\rm end}=
     \max\left\{5-\frac{34}{15}\lambda,\
                     \frac{102-\sigma-45\lambda}{21}\right\}.
$$
则 (1) 的全期望上界可以用 $s_{\rm end}$ 替代 $s_*$，也可以在它们和 $(u+v)/3$ 中取最小值。

具体地，先不除 $a_y$，将目标带加厚一层。给每个 $y$ 分开考虑
$\{g_a(y,f)\le R^{-\theta}\}$ 和补集，其中 $\theta>0$。第一部分逐点重复 (6) 及之后的求和。所用的唯一峰值界是当前 $g_r(y,f)\le R^{-\theta}$，它由同一点的原表上界保证。第二部分由[双角及抽对](../predict/growth.md#单个终窗的平方和)直接给
$$
   \mathbb E_a\left[g_a(y,f)^2\mathbf1_{\{g_a(y,f)>R^{-\theta}\}}\right]
    \le R^{2\theta}\mathbb E_a g_a(y,f)^4
    \lesssim R^{2\theta} V F_2(y)
    \lesssim R^{2\theta-\sigma},
$$
最后一项按热力学上极限理解。先合并两部分，再对整份期望用删有向边，即不需在 $y$ 与邻点间转移任何事件。数 $O(R^3)$ 个点，(1) 中可用的指数是
$$
       \max\left\{5-\frac{34}{15}\lambda,\
                 5-\frac94\lambda-\frac{\theta}{10},\
                 2-\sigma+2\theta\right\}.
$$
取 $\theta=10(3+\sigma-9\lambda/4)/21$ 平衡后两项，因 $\lambda\le\sigma\le2$ 该数为正，即得结论。

特别取 $v=u$，有
$$
              s_{\rm end}=\max\{(34u-27)/15,(46u-36)/21\}.
$$
若 $x=1$，令 $u\downarrow1$，得到 $s_{\rm end}\to10/21$，全期望的幂趋于 $31/21$，因而[同一终点上的检验 (7)](../predict/growth.md#同一终点上的检验)可取任意固定 $0<\tau<11/42$。更一般地，$x<120/109$ 时可取 $x<u<120/109$ 且 $u>1$，两项均小于 $4-3u$。故仍可选
$$
           u-1<\tau<(2-u-s_{\rm end})/2 .
$$
这时每对预先指定的点的异常概率趋零，在逐层首达中按路径选出的公共点却必须频繁异常。尚缺对后一类选择的上界。
