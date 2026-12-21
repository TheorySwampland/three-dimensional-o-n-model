# 由最大相关界控制普通桥的小盒命中

三维临界零场自由 XY。这里只需已有的[块最大相关 (1)](../../continuity/maximal.md)、反射正性及[同号预测 (1)](../../continuity/predict-ward.md)。$G$ 为全空间点积核，$g(n)=G(ne_1)$，$S=w+Q_r$ 是最大范数小盒，$\mu_{ab}$ 是总质量为有限盒二点的普通桥测度。若 $|a-w|,|b-w|\ge R$，$8(r+1)\le R$，则
$$
 \boxed{\quad
        \limsup_{\rm box}\mu_{ab}\{\gamma\cap S\ne\varnothing\}
             \le C\frac{1+r}R g(\lfloor R/2\rfloor).
 \quad}                                                             \tag{1}
$$
特别地，在普通上纪录，两端相隔至多固定倍数的 $R$ 时，桥**概率**至多为 $C(1+r)/R$。不要求 W，也没有混合振幅损失。对比[远处小盒](../speed/ball.md)，这里的半径幂次较小，适合 $r/R$ 为固定小量再送零，或 $r/R$ 任意慢地趋零。

取 $X=s^1$。由同号预测，固定 $S$ 先送自由盒穷竭，左侧至多
$$
         2\|\mathbb E[X_a\mid s_S]\|_2
                   \|\mathbb E[X_b\mid s_S]\|_2.
$$
有限集条件内积传到自由极限用[磁窗反射](../mirror/window.md#穿过窗口与绕开窗口)的边缘密度论证。对 $a$，在 $a-w$ 的最大坐标方向，取到 $w$ 的距离 $\lfloor R/2\rfloor$ 的中间整格面，反射记作 $\theta$。$F$ 为 $S$ 上任意中心化二范数一读数，反射 Cauchy 给
$$
        |\langle F X_a\rangle|^2
             \le\langle \bar F\,\theta F\rangle G(a-\theta a)/2
             \le C\frac{1+r}R g(\lfloor R/2\rfloor).
$$
第二式对 $F$ 与它的镜像用最大相关，两个小盒中心距为 $2\lfloor R/2\rfloor$。对 $F$ 取上确界，$b$ 端可另选方向，即得 (1)。

因此对距两端均有正间隔的有界区域 $D$，上纪录桥上有
$$
 \limsup_{\rm box}
 \mathbb E \frac{\#\{y\in RD:\operatorname{dist}(y,\gamma)\le r\}}{R^3}
                      \le C_D(1+r)/R .
$$
这里不能直接把均匀计数换成同一条路径的未来时间。尤其，(1) 两端都须在小盒之外，尚不包含从盒内出发、离开以后再回到小盒的事件。
