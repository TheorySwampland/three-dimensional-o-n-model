# 真温度两侧的质量与压强曲率

**研究推导，待复核。** 三维最近邻铁磁球面，固定任意有限 $N\ge2$。取 $x=\log\beta$，令 $p(x)$ 为严格零场每点压强，$g_x$ 为[单平面化学势增压](tile.md)，$H_x(h)$ 为齐次实场增压。记
$$
     \mathcal D=\log\mathcal D_N,\qquad
     B_x(d)=p(x+d)+p(x-d)-2p(x).
$$
令 $\tau_x$ 为[真横向指数质量](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)，即零场单分量轴向二点的负对数除以距离的极限。$\tau_x=0$ 恰在 $\mathcal D$ 内，$g_x(\mu)=0$ 当且仅当 $|\mu|\le\tau_x$。下文在正紧逆温区间使用。

## 温度和化学势一起取中点

对 $x\in\mathcal D$，$d$ 足够小，设 $y=x+d$，则
$$
   \boxed{\qquad
    \frac{\tau_y^3}{\log^2(2+1/\tau_y)}
           +\rho_*(e^x)\,\tau_y^2
                   \ \lesssim\ B_x(d) .
      \qquad}                                                       \tag{1}
$$
质量为零时左端作零。若 $p(x+d)+p(x-d)-2p(x)=O_x(d^2)$，则 $\tau_{x+d}\lesssim_x |d|^{2/3}\log^{2/3}(1/|d|)$，两种温度方向同时成立。这里不假设 $\mathcal D$ 为区间，也不假设每个零场磁化起点的比热有界。

实际上所有 $x,d,\mu$ 有
$$
                 2g_x(\mu)\le g_{x+d}(2\mu)+B_x(d).                \tag{2}
$$
在有限周期图上，所选平面的角方向用定向箭头展开，平面外的每个坐标用普通指数级数展开。积分留下的项系数非负，依赖参数的部分都是 $\exp(bx+q\mu)$，其中 $b$ 为全部普通键副本数，$q$ 为时间方向净流之和。故全压强关于两变量联合凸。取 $(x+d,2\mu),(x-d,0)$ 的中点，再用[体极限](tile.md#读出体增压)得到 (2)。在体极限中也可对实场为零的各配分沿总荷扇区保留首值作下界。

取 $\mu=\tau_y/2$。由 $B_x(d)$ 一致趋零，(2) 及[三次对数下界](tile.md)先给 $\tau_y$ 一致趋零，再给 (1) 第一项。第二项用[全温度二次下界](../../../ising-to-o-n/work/continuity/pressure-reverse.md#定理)。在 $x$ 零磁化且质量不为零的是 $y$ 时，另有
$$
     B_x(d)\gtrsim
       \frac{\tau_y^3}
             {[1+\log_+(\tau_y C_x(2/\tau_y))]^2},
$$
这里 $C_x(R)$ 是[内盒衰减 (2)](../response/screen.md#结论)的实场磁化率。只须把该处的 $R$ 取为 $2/\tau_y$。

## 对整个发散集邻域求积

记 $J$ 为固定紧的对数温区，$b>0$ 充分小。有
$$
   \boxed{\quad
     \int_{\{y\in J:\ \operatorname{dist}(y,\mathcal D)\le b\}}
          \frac{\tau_y^3}{\log^2(2+1/\tau_y)}\,dy
                       \ \lesssim_J\ b^2 .
        \quad}                                                      \tag{3}
$$
确实对每个这样的 $y$，取 $x\in\mathcal D$ 距 $y$ 至多 $b$。由凸性及分布二阶导数 $p''$ 为局部有限正测度，
$$
            B_x(y-x)\le b\,p''([y-2b,y+2b]).
$$
代入 (1) 作 Fubini 即得 (3)。[零场压强可微](../../../ising-to-o-n/work/continuity/sphere.md)保证 $p''$ 无原子，所以 (1) 右侧还是一致的 $o(|d|)$。这些估计允许有多个互不连通的有限磁化率区间。

## 只沿增加逆温度一侧

令 $p_0(\beta)=p(\log\beta)$。对 $\theta\ge\beta\in\mathcal D_N$ 及充分小的 $\mu>0$，
$$
  \boxed{\quad
       g_{\log\theta}(\mu)+p_0(\theta)-p_0(\beta)
                            -(\theta-\beta)p_0'(\beta)
              \ \ge\ \mu^3 e^{-C\sqrt{\log(1/\mu)}} .
       \quad}                                                       \tag{4}
$$
与 (2) 相比，这一步只看原温度和较大的逆温度，代价是用[双反射的较弱下界](passage.md#按同一表平铺与增边)。

具体地，在相同偶环面以 $\lambda_\beta,\lambda_\theta$ 记**只取平面半径表**时的两份零场概率。给定表，在内部角图沿一个方向加偏移 $\mu$ 和场 $h r_i$，相对其无偏移无场角图的对数增量写为 $a_b(r)$，$b$ 是角图的耦合倍数。则
$$
       \log\lambda_\theta e^{a_\theta}
            \ge\lambda_\beta a_\beta-D(\lambda_\beta\Vert\lambda_\theta).
$$
这是熵变分及逐表的 $a_\theta\ge a_\beta$。后者对加场部分用 Ginibre，对偏移部分用[纯虚角单调性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)。按[双反射与成功盒 (3)–(5)](passage.md#按同一表平铺与增边)取 $R=1/\mu,\ h=R^{-10}, L=\lceil200R\log R\rceil$。该处先对**条件对数**平均再用 Jensen，故 $\lambda_\beta a_\beta$ 除以体积的下极限已至少为 $\mu^3\exp(-C\sqrt{\log(1/\mu)})$。只在三种坐标轴间取平均不改变此数。左侧除以体积的上极限至多 $g_{\log\theta}(\mu)+h$。右侧的相对熵至多为全自旋相对熵，后者每点极限即 (4) 中的压强切线差。吸收 $h$ 即得 (4)。若保留实际半径的相对熵密度上极限，仍有同一下界。

## 垂直实场

当 $N\ge3$，固定 $x\in\mathcal D$，在化学势平面外加大小 $h>0$ 的实场，记一根面内自旋分量的轴向质量为 $\tau_{x,h}$。则
$$
       \frac{\tau_{x,h}^3}{\log^2(2+1/\tau_{x,h})}
                   \lesssim H_x(h)\le hM_x(h).
$$
因为固定化学势时在该正交方向加场不降低总配分，用该坐标普通幂展开即可。取 $\mu=\tau_{x,h}$，由[正交场的零增压区](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)有 $g_x(\mu)\le H_x(h)$，再用[三次对数界](tile.md)。这里使用实际指数质量，未将它等同于二阶矩长度的倒数。
