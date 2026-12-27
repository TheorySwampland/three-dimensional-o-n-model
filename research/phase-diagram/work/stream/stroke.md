# 任意固定对数幂的范围及实际磁化的反向转移

后续的[向内抽样](inward.md)与[总响应](full.md)已将四分量的弱块比较推进至整个参数范围。[相界](graph.md)给出无余项的传递。

研究推导，待复核。取[反向比较](brief.md)的四分量和齐次参数，三分量可以直接用[符号块界](response.md)。$\delta=\gamma-\kappa+u$，$V$ 为偶周期体积。下文常数可依赖固定正紧温区、单点势上界及所选指数。

## 可调的范围

任给 $p<\infty$ 且 $p>0$，$D_0<\infty$ 固定。在 $0\le h\le1$，令 $\ell=1+\log(\min(V,1/h))$，零场时取 $\ell=1+\log V$。若
$$
                            \delta\,\ell^{1/p}\le D_0,
$$
则每个活动点积 $F$ 都有
$$
    \boxed{\qquad
      c\,\partial_u E F
           \le -\partial_\kappa E F\le C\,\partial_u E F,\qquad
      c\,\partial_u E F
           \le \partial_\gamma E F\le C\,\partial_u E F .
      \qquad}                                                      \tag{1}
$$
在 $x=y$ 时也适用。下侧及活动键上侧按[真响应](cone.md#真响应)和[逐端的网格比较](step.md)，活动上侧多出的 $E F$ 由[近端估计](brief.md#额外的两种停止)的 $d_x$ 吸收。这里的单点势有界且非负，被动齐次场允许为零，故活动流用[作用扩充](cone.md#真响应)即可。

说明被动上侧中的两项修改。

* [先求完一行](row.md#单列与整行)时，也可用 $0\le K_{jl}\le1$，故未标场腿时的 $h^{-1}$ 可换为 $\min(V,1/h)$。零场时只有未标记的估计。于是[最后尺度](brief.md#搜索的初始和最后尺度)中 $\ell_h$ 可一律换为 $\ell$。
* 可取任意固定 $0<\epsilon\le\min(10^{-6},1/p)$ 代替 $10^{-6}$。这里列出[等强概率界](local.md#一层结论)中的幂次依赖，因原文只选了一次小常数。[四种缝表](tile.md#每种均值只需四份缝表)和[平滑流下界](fill.md#配分下界)原已允许这一范围。[对偶势](recover.md)中体积上界 $C R^3$ 与 $R=r(\log r)^A$ 给卷积后一致界 $C r^{6\epsilon}(\log r)^{3A}\le r^{8\epsilon}$，一阶界再付 $r^{-1+2\epsilon}$。边界损失 $C\log r\,[r^{1-2\epsilon}R^2+r^{3-3\epsilon/2}]$ 和体积损失 $C R^3 r^{-1/40}$ 都是 $o(r^{3-\epsilon})$。按边长 $\lfloor r^{1-4\epsilon}\rfloor$ 记资料的费用更小，(9) 的 $O(r^{3-\epsilon})$ 在吸收对数后给 $r^{3-\epsilon/2}$。到[一层比较 (5)](local.md#网格斜率与对偶势的关系)时 $r^{1-\epsilon} R^2\log r=o(r^{3-\epsilon/2})$，再吸收对数留 $r^{3-\epsilon/3}$。[斜率传递](travel.md#结论)允许任意固定正亏量指数。选墙及边界时 $r^{-\epsilon}R^3=o(r^{3-3\epsilon/4})$，$r^{1-2\epsilon}R^2=o(r^{3-3\epsilon/2})$。因此仍有 $e^{-r^{3-2\epsilon}}$ 的概率上界。所有起始半径都允许依赖 $\epsilon$。在最后尺度以前 $\delta\le D_0\ell^{-\epsilon}$，所以[单盒改动](brief.md#只改变实验中的另一块)仍可用。

## 正场相界

写
$$
       A_h(\kappa)=\inf\{\gamma\ge\kappa:
                         \mathcal M(\gamma,\kappa,0,h)>0\},\qquad
                       Q_h(\kappa)=A_h(\kappa)-\kappa.
$$
对充分小的 $h>0$，在固定正紧段几乎处处有
$$
 \boxed{\qquad
      c\le\partial_\kappa A_h(\kappa)\le C
            \quad\text{当 }\ Q_h(\kappa)(1+\log(1/h))^{1/p}\le D_0.
       \qquad}                                                     \tag{2}
$$
沿用[边界检验](../approach/gate.md#左侧与右侧)的有限性、正差及局部绝对连续性。在所测点的边界邻域可将 $D_0$ 换成 $2D_0+1$。对全部足够大的周期有 (1) 而且对两端任意，故沿大斜率从高 $\kappa$ 处同时降低两键，磁化率不增，沿小斜率从低 $\kappa$ 处同时提高也不增。按[活动键右侧平均](cone.md#在各条参数路线上读出磁化)，两种路径都传无序，取边界得 (2)。也可直接用[严格易面周期极限](../track/phase.md#周期极限)传活动零模的平方。这个结论只限制斜率大小，没有比较它与一。

## 去掉被动实场

取 $p>0$ 固定。存在 $c,C,K>0$，使 $0<s\le\kappa/2$ 且 $\Delta=\gamma-\kappa+u+s$ 充分小时，
$$
 \boxed{\quad
 \mathcal M(\gamma,\kappa,u+c s,0)
  \ \le\ \mathcal M(\gamma,\kappa-s,u,0)
  \ \le\ \mathcal M(\gamma,\kappa,u+C s,0)
                                     +K e^{-c\Delta^{-p}} .
    \quad}                                                         \tag{3}
$$
第一侧已有[振幅比较](cone.md#在各条参数路线上读出磁化)，没有余项。对第二侧取 $h=\exp(-\Delta^{-(p+1)})$，先按 (1) 以指数 $2(p+1)$、$D_0=1$ 选好 $C$。从 $\kappa-s$ 出发增加被动键、同时以速度 $C$ 增加 $u$。沿途的强弱差加单点势至多 $(1+C)\Delta$，故只要在选完 $C$ 后限制 $\Delta$ 足够小，(1) 的前提就满足。活动零场的周期平均模平方沿路不减，两个端点都是严格易面，故
$$
      \mathcal M(\gamma,\kappa-s,u,h)
              \le \mathcal M(\gamma,\kappa,u+C s,h)
              \le \mathcal M(\gamma,\kappa,u+C s,0).
$$
最后一项由被动场的反向比较。要恢复左端的零被动场，在该处对活动方向用 $t=\sqrt h$ 的压强割线。每点压强改被动场至多变 $h$。由[全分量撤场幂次 (1)](../turn/power.md)，
$$
     \mathcal M(\gamma,\kappa-s,u,0)
        \le \mathcal M(\gamma,\kappa-s,u,h)
                    +C[t^{1/56}+(t/\Delta^3)^{1/21}+2h/t].
$$
误差可按 (3) 支付。特别在各向同性基点，反向转移在任意预定的 $e^{-c s^{-p}}$ 精度下成立。取 $p$ 时常数也跟着改变，不能在固定 $s$ 上将 $p$ 送至无穷。若另有 $e^{-s^{-p_0}}$ 量级的磁化正下界，取 $p>p_0$ 就能给常数倍磁化的反向比较。
