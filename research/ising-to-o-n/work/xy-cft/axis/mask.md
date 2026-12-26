# 带权浅层表给出任意尺度的外壳衰减界

**研究推导，待复核。** 三维最近邻自由 XY，零场，$\beta_\chi$。令 $G$ 为全格点积二点，$g(n)=G(ne_1)$，$X_R=\sum_{Q_R}G$，$a_R=X_R/R^3$，$D_R=X_R^2/R^3$。存在固定 $\tau>0$，对所有整数 $R\ge2$，
$$
  \boxed{\qquad
       g(6R)\ \lesssim\ a_R\, R^{-\tau}\sqrt{D_R}.
  \qquad}                                                          \tag{1}
$$
特别地，沿 $R^{-\tau}D_R\to0$ 的格距列，分离点核在 $a_R$ 单位为零。此证明中无需假设无接触项或有非零的分离点核。

## 在全部有限诱导图之前给出停止表

令 $w_+,w_-$ 分别是 $Q_{\lfloor R/4\rfloor}$ 与 $4Re_1+Q_{\lfloor R/4\rfloor}$ 的指示乘 $R^{-3}$，$w=w_++w_-$。取充分大的 $R$。对任意有限集 $D$，记自由二点 $G^D$ 向外延零。要控制从第一窗到第二窗的普通桥，使用 $Q_R$ 的六个面。对每面各独立抽三份折叠参数，在当前桥的每次到达按固定次序试验全部参数，首次失败就停止。每次试验在给定参数以后独立，以当前位置的参数为成功概率。面上参数为零，故至迟出盒时必已停止。

固定致停面 $P$，若在 $y$ 致停，令 $j=\operatorname{dist}(y,P)$。致停份在 $y$ 小于一，概率至多 $C g(2j)$，见[折叠参数的单点估计](../../sector/residue/fold-moment.md)，取充分大的辅助盒，$j=0$ 直接用一。其它两份同面参数独立，而且在首次到达 $y$ 以前已全部生存。故对指定端点 $u,v\in D$，由[任意删图的统一表 (1)](hole.md)得到以下上界。这里先固定 $R$，把六个辅助盒同时穷竭，对有限多个 $b_{uvPd}(y)$ 取共同收敛子列，以下用其极限，界不变。对每个固定 $D$，所有充分大的盒均包含它，故将**整条桥的质量**用下列各项的和上界后即可过极限。所用的表对所有有限 $D$ 完全相同。

* 面上 $j=0$，全部贡献至多为 $C R a_R^2$，直接按面点数求和。
* 二进 $1\le d\le R/16$，$d\le j<2d$，若 $y\in D$，则该点的贡献至多为 $C g(d)b_{uvPd}(y)$，否则为零。
* 剩下的点满足 $j\ge cR$。丢掉全部生存条件，普通单访与 Ginibre 给 $C a_R H_{uv}(y)\mathbf1_D(y)$，其中 $H_{uv}(y)=\langle z_y^2\bar z_u\bar z_v\rangle$ 取全格值。

在各项中已计入致停份的三种选择。对 $u,v$ 用 $w_+,w_-$ 求和并除以 $a_R$。第二项所给的非负表写成
$$
   \rho_{Pd}(y)=C\mathbf1_{E_d}(y)\frac{g(d)}{a_R}
              \sum_{u,v} w_+(u)w_-(v)b_{uvPd}(y),
      \qquad m_{Pd}=\sum_y\rho_{Pd}(y) .
$$
$E_d$ 是该面内侧在 $Q_R$ 中的上述整板。由[浅层表](hole.md)，对某个固定 $0<\kappa<1$，
$$
             m_{Pd}\lesssim R a_R d^{2-\kappa}g(d).
                                                                    \tag{2}
$$
第三项并成一张表 $\rho_*(y)=C\mathbf1_{Q_R}(y)H_{w_+w_-}(y)$，由[内区求和 (4)](../drift/image.md#向外移动一面)的证明，对某个 $\sigma>0$，
$$
                  m_*=\sum_y\rho_*(y)\lesssim D_R R^{-\sigma}.       \tag{3}
$$
事实上对一条腿用距离的严格负幂，求和得 $O(R^{-\sigma}X_R)$，另一腿与之乘积的行和按两窗计算即得 (3)。两表均在选择分区以前确定。由 $g(d)\lesssim d^{-1}$，$d<R^{1/4}$ 的 (2) 连同面上项可直接付 $C R^{5/4}a_R$。综上，对每个有限点集，
$$
   G^D(w_+,w_-)/a_R\lesssim
     R^{-1/4}\sqrt{D_R}+\rho_*(D)
                   +\sum_{P,\ d\ge R^{1/4}}\rho_{Pd}(D).
                                                                    \tag{4}
$$

## 同时压低全部层和

对 (4) 右侧全部表使用[负源分区 (1)](../kelvin/weighted.md)，取各板的增厚半径为 $d$，深层为 $R$。该文的体积系数 $b_{Pd}=|E_d+Q_d|/X_d$ 满足
$$
       m_{Pd} b_{Pd}\lesssim R a_R d^{2-\kappa}g(d)
                 \frac{R^2 d}{X_d}\lesssim X_R d^{-\kappa} ,
$$
其中用了 $d^3g(d)\lesssim X_d$。又由 (3)，
$$
           m_* b_*\lesssim D_R R^{-\sigma}R^3/X_R
                             = X_R R^{-\sigma}.
$$
二进求和后 $B=\sqrt{m_* b_*}+\sum\sqrt{m_{Pd}b_{Pd}}$ 满足
$$
            B^2\lesssim X_R R^{-2\tau},\qquad
           2\tau=\min(\sigma,\kappa/4).
$$
任意 $\varepsilon>0$，可取一个有限 $D$，使得一方面
$G(w_+,w_-)-G^D(w_+,w_-)\lesssim\varepsilon a_R$，另一方面 (4) 右侧全部保留的表值之和至多为
$C\varepsilon^{-1} a_R B^2$。因此
$$
       G(w_+,w_-)/a_R\lesssim
        R^{-1/4}\sqrt{D_R}
             +\varepsilon+\varepsilon^{-1} D_R R^{-2\tau}.
$$
取 $\varepsilon=\sqrt{D_R}R^{-\tau}$ 即得 (1)，因为每一对端点的一范数距离不超过 $6R$，用[位置比较](../../infrared/scale.md)可知 $G(w_+,w_-)\gtrsim g(6R)$。有界小 $R$ 调常数即可。

最后，在固定 $c>0$ 的距离 $|x|_\infty\ge cR$，把 (1) 用于 $\lfloor\min(c/7,1)R\rfloor$。由 $X_l\le X_R$ 对 $l\le R$，以及 $G(x)\le g(|x|_\infty)$，可将左边换成 $G(x)$，右边常数允许依赖 $c$。从而整条低 $D_R$ 子列的分离核消失。
