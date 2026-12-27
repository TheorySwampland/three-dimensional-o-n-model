# 同一张远切面要求整面每一条横带上的条件恢复

**原格推导，待复核。** 用[一张远切面](remote.md#结论)及[两端联合真表的横移](../twoleg/pass.md#在空带内移动)。本页把不相容的真角集中到完整中面上。固定同一张远切面，同时对任意小但固定正宽的横带操作，不必随带宽改换远切面。检验在单份图上，所读一侧还可包含原盒附近的三维角表。

## 只在一侧读小盒

设全格零场有[远盒异常](../twoleg/space.md#只在一张壁上检验)。把内删盒 $I$ 的中心置于原点，关于 $t=0$ 对称。$K$ 是包住所读指标 $F$ 及 $I$ 的有界坐标盒，取 $|t|,|x|,|z|\le R$，$F$ 只读原来 $I$ 旁的壳。在 $t>R+1$ 固定一张远矩形，法向是 $x$，记其跨面删边为 $W$。先按[一张远切面 (1)](remote.md#结论)取得这张切面的正下界，再在 $z=\pm H$ 加充分远的正壁，$H$ 固定。$q$ 是此板中删 $I$ 的律，$\nu=q^{-W}$。由远墙变差及增场上盖，
$$
                     q(F)\to0,\qquad \liminf_n\nu(F)>0 .           \tag{1}
$$
记 $\Pi=\{t=0\}$ 在板内的全部真角，$X=K\cap\{t\ge0\}$ 的真角，$\mathcal A=\sigma(X,\Pi)$。置
$$
              G=E_q[F\mid\mathcal A] .
$$
则 $G=E_\nu[F\mid\mathcal A]$。给整面后，负侧律不受正侧的 $W$ 影响。整面分隔可按[无界截面](surface.md#无界截面)在每个格距下验证，也可先用有限横向宽度及[板内指数分离](../pulserow/roof.md#只有一对正墙的母图)。因此 (1) 原样用于 $G$。

任取 $J\Subset(R,\infty)$ 或 $J\Subset(-\infty,-R)$ 为固定的正长开区间，记
$$
        \mathcal A_{\setminus J}
                 =\sigma(X,\Pi\cap\{x\notin J\}).
$$
这里省略真角表和位置的区别。对任意 $0\le g\le1$ 只读 $\mathcal A_{\setminus J}$ 都有
$$
              \boxed{\qquad q(g)\to0\quad\Longrightarrow\quad
                                      \nu(g)\to0 .\qquad}          \tag{2}
$$
宽度 $\lvert J\rvert$ 可任意给定，只要求在送格距到零以前固定。

## 过带时只移一层

记 $P$ 为仅有两道 $z$ 正壁的母板，$b_I,b_W$ 为分别对 $P$ 归一的删边权。考虑
$$
                  E_P[b_I g\, b_{W+v}]
$$
在以下各处的真值，$v$ 只沿 $t,x$。归一配分交比在正常数之间。先令移动切面的 $x$ 位置在 $J$ 中段任意取定，使其两边留正比例的带宽。其 $x$ 方向只占两个相邻格层，无需在 $t,z$ 方向另作分片。当切面在 $t<-R-1$ 的固定开段时，由 $q$ 关于 $t=0$ 的反射正性，
$$
      E_q[g b_{W+v}]^2
          \le q(g\ \rho g)\ E_q[b_{W+v}\ \rho b_{W+v}]
          \le C q(g)\longrightarrow0 .
$$
$\rho$ 翻转 $t$。反射平方中删边支撑与镜像及 $I$ 均正离。

保持切面在 $J$ 内，沿 $t$ 送回原来的高度。用[空带两端 Hilbert–Schmidt 界 (2)](../twoleg/pass.md#两个分开的端点)和[联合读数的全纯延长](../twoleg/pass.md#在空带内移动)。这里只补充联合读数中 $|t|\le R$ 的三维部分。该证明在 $x$ 法向切开两道真面后，相应端点与改动有固定正距。给切面上的计费点沿 $t$ 作分片，$|t|\le R+1$ 只是固定有界段，此外按板内指数分离求和。故参考律换成包含该端整个三维小盒读数的端边缘，所需联合上盖及 Hilbert–Schmidt 界完全相同。$I$ 和三维部分都在一端，其余角可无界。零极限传回正高度，关于 $x$ 的中段位置一致。

最后用 $t$ 作热时间，整个 $b_I g$ 在一端，移动的 $W$ 在另一端。两端有正余量，切向 $x$ 的平移按[板的谱锥](../pulserow/roof.md#只有一对正墙的母图)有共同全纯带宽，$g$ 及镜像直接以一上盖。由 $J$ 中段零极限，传到原来位置得 (2)。无界记录可按每格距有限张移动位置的律共同逼近，常数不依赖读取的长度。

## 恢复密度的共同零集

令
$$
         r=\frac{dq_{\mathcal A}}{d\nu_{\mathcal A}},\qquad
         r_J=E_\nu[r\mid\mathcal A_{\setminus J}],\qquad
         0\le r\le C .
$$
逐值上界只用恢复 $W$ 到完整 $\mathcal A$ 的固定正距，读数本身可无界。由 (2)，每个上述 $J$ 均有
$$
      \lim_{\delta\downarrow0}\limsup_n\nu(r_J\le\delta)=0.
                                                                    \tag{3}
$$
确实若取 $\delta_n\downarrow0$，事件 $\{r_J\le\delta_n\}$ 的 $q$ 概率至多 $\delta_n$。由 (1) 对 $G$ 的版本，取 $\epsilon_n\downarrow0$ 充分慢及 $a>0$ 充分小，有
$$
               \liminf_n\nu\{G\ge a,\ r\le\epsilon_n\}=c>0 .
$$
因此对于每一可数批 $J$ 都能各取 $\delta_J>0$，使任一有限子批同时满足
$$
   \boxed{\qquad
      \liminf_n\nu\{G\ge a,\ r\le\epsilon_n,\,
                            r_J>\delta_J\ \text{对该子批全部 }J\}
                            \ge c/2 .
         \qquad}                                                   \tag{4}
$$
按 (3) 分配可和的例外概率即可。取整使所有有理横带都在所列族中。每个 $J$ 上，给 $\mathcal A_{\setminus J}$ 后，$q$ 对 $\nu$ 的条件密度为 $r/r_J$，故在 (4) 的同一批样本上各条横带都给出趋零的条件密度。在联合极限里，完整表有正质量的恢复密度零集，漏掉任一正宽横带的表都没有这种零集。这里没有宣称条件密度下界 $\delta_J$ 随带宽一致。

另取 $G_J=E_q[F\mid\mathcal A_{\setminus J}]$，则 $q(G_J)=q(F)$，故由 (2) 有 $\nu(G_J)\to0$。因为 $\nu(F)$ 有正下界，在 $\nu$ 下完整预读同去掉任一横带后的 $q$ 预测之间有量级一的差。即使 $J$ 在极远处，也要区分用 $q$ 还是 $\nu$ 给余表后的条件平均。
