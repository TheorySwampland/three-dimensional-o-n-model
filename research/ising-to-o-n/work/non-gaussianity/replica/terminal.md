# 由锥方向微分控制一访条件下的端点分布

**研究推导，待复核。** 采用[一访报告](visitnoise.md)的 $N\ge3$、周期磁化率端点 $\beta_*$、$1<\rho<3/2$ 的可积二荷纪录、磁链子列和 W。假设 $R g_R$ 有正下界，允许 $b_R/g_R\to0$。在 $D$ 上读 $Y$，磁窗与 $D$ 有固定的宏观正间隔。核心是将标记端点的**相对**预测写成一个鞅，用实锥上的 Rayleigh 式控制其创新。以下矩阵与向量的范数均按格点计数测度。

## 结论

仍用带 $\sqrt2$ 的 $X,Y,Z$，$n=R^3,\ g=g_R,\ b=b_R$。再置
$$
     x=X/\sqrt{ng},\qquad y=Y/\sqrt{ng},\qquad
     w=Z/\sqrt{ng},\qquad z=x+\mathrm i w .
$$
本页磁窗 $f$ 已换到小写坐标，即 $x_f$ 就是[前页](visitnoise.md#结论)的 $X_f$，$f_j=O(n^{-1/2})$，$\|f\|_2=O(1)$。在 $D$ 报告 $O(t)=t y_D+W(t)$，$W$ 独立标准布朗运动。帽号总指**原图**给定报告后的均值，$\mu_i$ 表按 $x_i w_i x_f w_f$ 倾斜的 $y$ 律及其报告。定义 $D$ 上的非负向量
$$
       P_j(t)=2\,\frac{\widehat{x_i w_i x_f w_j}}
                            {\widehat{x_i w_i x_f w_f}} .
$$
故 $P_j(t)$ 是 $\mu_i$ 下的密度比鞅。这里记录的是把两根端腿之一从 $f$ 换到 $j$ 的响应，不要求 $j$ 在 $f$ 支撑内。对每个固定 $T<\infty$ 和 $2\le p<3/\rho$，
$$
    \boxed{\qquad
       \sup_{0\le t\le T}
             n^{p/2-1}\sum_{j\in D}P_j(t)^p
                    \quad\text{在 }\mu_i\text{ 下依概率紧}.
          \qquad}                                                   \tag{1}
$$
估计一致于移动的 $i\in D$。不把这个概率结论当作期望上界。下文[带号读数](score.md)用它作局部化。

## 无噪声参数的有限图不等式

暂取任意有限连通图。给 $y$ 轴任意实场、非正二次项，$x,w$ 仍无场。所有求导固定二次项。对非负窗 $v$ 写
$$
 \begin{gathered}
     G_{lj}=\widehat{z_l\bar z_j},\qquad
     A(v)=\tfrac12\widehat{z_i^2\bar z_v^2},\qquad
     V_l(v)=\tfrac16\widehat{z_i^2 z_l\bar z_v^3},\\
     R_l(v)=V_l(v)/A(v),\qquad
     D_{lj}(v)=\partial_{v_j}R_l(v),\qquad
     P_j(v)=\partial_{v_j}\log A(v).
 \end{gathered}
$$
在实场处用 $\partial_l$ 表对 $y_l$ 所乘实源的微分。$x,w$ 平面转角给 $A(v)=4\widehat{x_i w_i x_v w_v}$，故 $v=f$ 时确为前述 $P$。有
$$
 \boxed{\begin{aligned}
         &0\le R_l(v)\le (G v)_l,\qquad D_{lj}(v)\ge0,\\
         &|\partial_l P_j(v)|^2
            \le D_{lj}(v)\left[P_l(v)P_j(v)-
                            \frac{\partial_{v_l v_j}A(v)}{A(v)}\right]
            \le D_{lj}(v)P_l(v)P_j(v).
 \end{aligned}}                                                     \tag{2}
$$
第一行上界用固定反号源的[同号逐次比较](../discovery/charge.md#带重数的两端)，只抽掉 $z_l$。即在反号源 $\bar z_v$ 下加同号源，$z_l$ 的对数导数在对 $z_i$ 的源微分两次后不增。[独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)允许所述横向实项。所有平衡复词均非负，可再给定其余坐标，用条件圆周展开。

证明其余部分。将 $x$ 取作[实锥](../../continuity/cone-source.md#实铁磁图)的时间轴，即时间参数乘 $-\mathrm i x$，第一根空间参数乘 $w$。在位置 $j$ 的时间和该空间坐标上记 $(1,\pm1)$ 的方向微分为 $d_{\pm,j}$，插入 $-\mathrm i z_j,-\mathrm i\bar z_j$。从未加这两轴外场的配分出发，先作 $d_{+,i}^2$，所得函数记为 $F$。它仍满足[闭锥方向的实 Rayleigh 式](../../continuity/last-axis.md#锥方向的实-rayleigh-比较)。确实在稳定多项式上，沿开锥方向作一元微分，由根所在半平面及对数导数保留无零，闭锥用极限，最后在非零实点传到配分。横向原有二次项不占用这两根轴。

在 $d_-$ 方向的参数取 $v$、$d_+$ 方向参数取零。由总荷平衡，$F$ 除以原配分就是 $A(v)$，且 $d_{+,l}F$ 除以同一配分是 $-V_l(v)$。于是
$$
       d_{-,j}\log F=P_j(v),\qquad d_{+,l}\log F=-R_l(v).
$$
在 $j,l$ 两点取闭锥方向 $d_{-,j}$ 和 $d_{+,l}+2u\partial_l+u^2 d_{-,l}$。第二个方向的时间分量 $1+u^2$ 恰为两根空间分量 $1-u^2,2u$ 的长度。对数混合导数非正给
$$
       -D_{lj}(v)+2u\,\partial_l P_j(v)
                    +u^2\,\partial_{v_jv_l}\log A(v)\le0
                       \qquad(u\in\mathbb R).
$$
取判别式即得 (2)，包括 $j=l$。这一步所需的是对数导数，横向配分的归一不产生余项。

## 同号抽取的差

以下在 $v=f$ 取值，$h\ge0$ 支于报告盒。$P$ 只取盒内分量，$G$ 允许在盒及磁窗所在大盒取值。令 $r=G f,\ W_*=r-R(f)$，只在 $D$ 取行。对 $a=P\cdot h$ 和 $s>0$，有逐行估计
$$
     (D h)_l
       \le (1+sa/2)^2(Gh)_l
                  +(s^{-1}+a)W_{*,l}+\tfrac14 s a^2 r_l .           \tag{3}
$$
确实 $A$ 的二次型至多有一个正方向，由[一访矩阵](../traceaxis/active.md#一访的矩阵)的实稳定证明，或由上节 $-\partial_{v_jv_l}\log A$ 在实根方向的二次型。具体地，负荷变量的齐次二次式 $A$ 是稳定的，在严格正方向 $v$ 上与任意实方向张成的二元限制有实根，故
$A(f+s h)\le A(f)(1+sa/2)^2$，有零坐标时连续取限。用
$$
      V_l(f)+s\,\partial_h V_l(f)
            \le V_l(f+s h)\le A(f+s h)(r_l+s(Gh)_l)
$$
再减去分母的微分得到 (3)。选 $s=1/a$ 得
$$
                  D h\le C(G h+a r).                               \tag{4}
$$
当 $h=P$，用 $a=\|P\|^2$ 并选 $sa=\sqrt{\|W_*\|/\|r\|}$，因 $0\le W_*\le r$ 得
$$
          P^{\mathsf T}D P
            \le C\|G\|_{\rm op}\|P\|^2+
                    C\|P\|^3\sqrt{\|W_*\|\|r\|}.
                                                                    \tag{5}
$$
零分母或零参数可取单侧极限。

## 一访偏置下的差趋零

记 $G^0$ 为原图矩阵。对所有固定时刻 $t\le T$，
$$
                \|G-G^0\|_{\rm HS}\longrightarrow0,\qquad
                \|W_*\|\longrightarrow0
                       \quad\text{在 }\mu_i\text{ 概率下}.          \tag{6}
$$
且 $\sup_{t\le T}\|G(t)\|_{\rm HS}$ 在 $\mu_i$ 下有一致的任意固定阶矩。第一项由[全后验张量](noise.md#结论)及[一访报告总变差](visitnoise.md#结论)。说明矩的处理。在原报告律下，由[高通的似然正矩](high.md)及多一份报告的 Hermite 测试，$\|G(T)\|_{\rm HS}$ 有一致指数尾，时间上确界也如此。记 $L,L_i$ 为 $T$ 时刻两份报告对标准高斯的密度。由 (1) 的[对数似然矩](visitnoise.md#结论)，在 $\mu_i$ 下 $\log_+(L_i/L)$ 有全部固定阶矩。确实在 $L_i\le e^{x/2}$ 且 $L<e^{-x/2}$ 的部分可先进一步分为 $L_i\le e^{x/4}$ 和其余部分，前者用 $L$ 关于标准高斯的一致负矩，后者用 $\log L_i$ 的矩。整个历史的密度比就是末时密度比。将其截到 $e^{c x}$，即可将原律下的指数尾转成 $\mu_i$ 下的任意多项式尾。

对 $W_*$，令 $h$ 在 $D$ 恒为 $1/\sqrt n$。则
$$
       \mathbb E_{\mu_i}\, h^{\mathsf T}R(f)
           =\frac{\mathbb E[z_i^2 z_h\bar z_f^3]/6}
                        {\mathbb E[z_i^2\bar z_f^2]/2}
           = h^{\mathsf T}G^0 f+o(1).
$$
第一步是 $A(f)$ 偏置消去分母。第二步是[一枚二荷与普通腿](../saturation/newton/match.md#固定阶系数的二阶收敛)的同一固定阶收敛。带号展开中根的两根同号腿都接 $f$，剩下的 $z_h$ 有三种选择，故常数恰为一。去对角用所引页的二荷三点矩阵与普通二点平方和，允许 $h$ 包含根。由 (6) 首项及矩界，$\mathbb E_{\mu_i}h^{\mathsf T}W_*\to0$。又 $0\le W_*\le G f$ 且 $G^0 f$ 各项为 $O(n^{-1/2})$。故
$$
      \|W_*\|^2\le C h^{\mathsf T}W_*
                    +\|W_*\|\,\|(G-G^0)f\| ,
$$
这就给出 (6) 次项。特别有
$\mathbb E_{\mu_i}\int_0^T\sqrt{\|W_*\|\|r\|}\,dt=o(1)$。

## 先停端点向量的二范数

在 $\mu_i$ 下，$P$ 对第 $l$ 个创新布朗运动的系数恰是 $\partial_l P$，因为报告似然只用 $O(t)$ 作为 $y$ 的实源且二次项确定。也可对分子、分母的两个报告密度用 Itô 公式。下列有限图等式可在固定 $R$ 下直接用于全格有限报告，因各个似然矩都是有限位置的积分，沿偶周期局部极限连同各阶导数收敛，分母对每个有限场严格正。

首值有 $P_j(0)\lesssim n^{-1/2}(R/(1+|i-j|_\infty))^\rho$，由[一远一近的三点](../saturation/newton/moment.md#一只盒上的范数)，所以 (1) 各首值一致有界。由 (2)、(5)，$\|P\|^2$ 的漂移率至多
$$
          C\|G\|_{\rm op}\|P\|^2
                         + C\|P\|^3\sqrt{\|W_*\|\|r\|}.
$$
停在 $\|P\|\ge M$ 或 $\int_0^t\|G\|_{\rm op}\,ds\ge K$ 的首次出现，乘以 $\exp(-C\int_0^t\|G\|_{\rm op}ds)$ 后取期望。对固定 $K,M$，末项积分趋零。故在第二个条件以前触发第一个条件的概率上极限至多 $C e^{C K}/M^2$。先选 $K$ 再选 $M$，得到二范数的全程紧性。

## 再停较高空间幂

对每个固定 $p>2$，
$$
              B_p(t)=n^{p/2-1}\sum_j \|G_{j,\cdot}(t)\|_2^p
$$
在原律下时间上确界紧。确实先停在 $\|G\|_{\rm HS}\ge K$，按[行的停止](root.md#用行的对数矩控制大值)的漂移与二次变差估计，$n\|G_{j,\cdot}\|_2^2$ 到此为止有一致的任意固定阶矩。用次鞅极大值界，求和再放开 $K$ 即得。由一访报告的全变差，这在 $\mu_i$ 下也成立。

现在取 $2<p<3/\rho$，令 $h_j=P_j^{p-1}$。由 (2)、(4)，$\sum P_j^p$ 的漂移率至多
$$
 \begin{aligned}
         C_p P^{\mathsf T} D h
             &\le C_p\left(\|P\|\sum_j \|G_{j,\cdot}\|_2 P_j^{p-1}
                                   +(P\cdot r)\sum_j P_j^p\right)\\
             &\le C_p\left(\|P\|
                 \left(\sum_j\|G_{j,\cdot}\|_2^p\right)^{1/p}
                 \left(\sum_jP_j^p\right)^{1-1/p}
                              +\|P\|\|r\|\sum_j P_j^p\right).
 \end{aligned}
$$
停在前述已紧的 $\|P\|,\|G\|_{\rm HS},B_p$ 之一超过大常数时，乘 $n^{p/2-1}$ 后漂移率至多为新读数加一的固定倍数。用 Gronwall 和非负次鞅极大值估计，最后放开停止即得 (1)。
