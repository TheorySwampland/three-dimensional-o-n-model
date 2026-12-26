# 普通桥末图上的分离二荷对

**研究推导，待复核。** 在[长桥上界](escape.md)里添一枚可能很短的圈时，若短圈也和主桥共用时间，不能直接把二荷上界乘进去。以下先将一对分离二荷在**同一张随机末图上的任意高次幂**估到原量级。以两个端胞分别递推，只需 $\rho<3$。

## 结论

取[内外两尺度](escape.md#设定)的三维零场最近邻球面，固定有限 $N\ge3$，先在 $\beta_*$ 取周期热力学极限。可用 $3/2<\rho<3$。设 $D$ 为边长 $O(r)$ 的盒，与内壳窗 $F$ 分离 $\gtrsim r$，距外窗 $W$ 为 $s$ 量级。记 $B=F$ 或 $W$，两者均满足
$$
       \sum_{x,y} B_x B_y\,
                  g_{\lfloor(1\vee|x-y|_\infty)/4\rfloor}\lesssim1 .
$$
这只用两端各自的盒和与轴向单调。读一条未归一的 $B\to B$ 普通桥，末图为 $q$，在末图记
$$
             J_q(i,j)=R_q(i,j;i,j)
                       =\tfrac12\langle z_i^2\bar z_j^2\rangle_q .
$$
$R$ 取[共表桥](../traceaxis/active.md#普通链的绝对时间)的单位，保留全部实际半径。给 $1\le l\le r$，取 $t=l/r$，$\pi$ 为 $D$ 上任意 $0\le\pi_i\lesssim r^{-3}$ 的表，记
$$
       \Phi_l(q)=\sum_{l\le1\vee|i-j|_\infty<2l}
                               \pi_i\pi_j J_q(i,j).
$$
则对任一固定 $1\le p<\infty$，
$$
 \boxed{\qquad
    \limsup_{\rm vol}\left(\int \Phi_l(q)^p\,d\mu_{BB}\right)^{1/p}
                              \lesssim_p b_r^2 t^{3-2\rho}.
       \qquad}                                                     \tag{1}
$$

特别地，它可与所读主桥自己的两访一起使用。记 $T_i$ 为主桥实际时间。另取 $1\le l'\le r,\ t'=l'/r$，在 $D$ 中再给定 $0\le\lambda_i\lesssim r^{-3}$。对任意充分小的固定 $\delta>0$，
$$
 \boxed{\quad
   \limsup_{\rm vol}
   \int\Phi_l(q)
        \sum_{l'\le1\vee|i-j|_\infty<2l'}\lambda_i\lambda_j T_iT_j
             \,d\mu_{BB}\ \lesssim_\delta\
        b_r^4\, t^{3-2\rho}(t')^{3-\rho-\delta}
                     \begin{cases}
                       v^{1-\delta}&(B=W),\\
                       1&(B=F).
                     \end{cases}
    \quad}                                                         \tag{2}
$$

## 一对分离的胞

设 $E,H\subset D$ 分别在边长 $a,b$ 的格盒内，$1\le a,b\le l$，两盒相距至少 $c l$。对充分大的固定整数 $k$，
$$
     \limsup_{\rm vol}\int
        \left(\sum_{i\in E,j\in H} J_q(i,j)\right)^k\,d\mu_{BB}
                   \lesssim_k
       \big[a^3 b^3 b_r^2(r/a)^\rho(r/b)^\rho\big]^k .               \tag{3}
$$
为证，只需取二进盒。给定 $q$，在 $q$ 图中另给出一个角平面的真实振幅。记 $\widehat J(i,j)$ 为该圆周图的相应读数。由条件 Jensen，左侧可先用同一角图中的 $\widehat J$ 取代再按振幅平均。固定该图，$J$ 的帽号所用的每个读数为实际半径的乘积乘 $2(\theta_i-\theta_j)$ 的余弦均值再除以二。用圆周 Ginibre 逐次把一个余弦放入其余余弦的同一张表，具体是把乘积展开为各带符号和的余弦再用两项 Ginibre。因此
$$
   \prod_{\nu=1}^k \widehat J(i_\nu,j_\nu)
        \le C_k\sum_{\sigma\in\{\pm1\}^k}
              \left\langle \prod_{\nu=1}^k
                    Z_{\sigma_\nu}(i_\nu)
                      Z_{-\sigma_\nu}(j_\nu)\right\rangle_{\rm 角},
          \qquad Z_+=z^2,\quad Z_-=\bar z^2 .
$$

第一端 $a\ge H_0$ 时要求 $i_\nu$ 互距至少 $a/H_0$，第二端 $b\ge H_0$ 时相应要求 $j_\nu$ 互距至少 $b/H_0$，$H_0$ 为固定大二进数。对两边都满足要求的项，积分角振幅后，每个矩在真实末图上给相同读数。再把主桥积分回去，先令两枚 $B$ 用正交第三实色，得原图上同一物理矩并带这两枚普通端。也可把两枚 $B$ 改成互异号的平面腿，放开指定配对作上界。故按[分离多点 (1)](../twoplane/envelope.md#分离多点)，每一端分别付 $C_{k,H_0} b_r(r/a)^\rho,C_{k,H_0} b_r(r/b)^\rho$。边长小于 $H_0$ 的一侧把各中心距离下截在一，允许重合，因 $r^\rho b_r$ 有正底，仍付得起。两普通端用自身间距与前述盒和上控，如[外桥分格 (4)](../arrival/apart.md#从外窗出发后在内盒的访问矩)。此时 (3) 的右侧已足够支付。

给定末图及其角振幅，记 $U(E,H)=\sum_{E\times H}\widehat J(i,j)$。总量正时按其各项独立抽 $k$ 对。如果上述分离条件达成的概率至少为一半，则用分离部分的两倍支付 $U(E,H)^k$。否则有某一端的某两份样本以至少 $c/k^2$ 的概率靠近。只在这一端按 $H_0$ 分格，至少一枚子胞的边缘质量大于 $c'/k^2$，因为每个近邻域只涉及有界个子胞。故逐表有
$$
 \begin{aligned}
 U(E,H)^k\le {}& 2\sum_{\rm 分离}\prod_\nu\widehat J(i_\nu,j_\nu)\\
     &+C_k\sum_{E'} U(E',H)^k +C_k\sum_{H'} U(E,H')^k ,
 \end{aligned}
$$
其中不够再分的一端取空和，子胞切到原集合。用 (3) 的目标量归一，先选 $k(3-\rho)>3$，再选 $H_0$ 大使 $2 C_k H_0^{3-k(3-\rho)}<1/2$。分格迭代即证 (3)。这一递推从始至终用同一张条件角图，取期望时才放开相同的主桥。

## 逐档合计

当 $l$ 足够大，用 $O((r/l)^3)$ 对相距至少 $l/2$、边长可比于 $l$ 的二进盒覆盖整档。对每对盒取 (3) 的 $k$ 次根，乘 $O(r^{-6})$，再按盒数求和得 (1)。$l$ 有界时每项有常数上界，$r^\rho b_r\gtrsim1$ 足以支付同点。以任意大的固定 $k$ 降阶到 $p$，只用主桥总质量有界。

为证 (2)，置 $m=r^3 b_r$。以 $T_*$ 表 $D$ 内全部边长 $l'$ 的二进格胞各自加厚 $2l'$、与 $D$ 取交后的时间最大值，边长可向上取整到二进数。未带位置权的两访和至多 $T_D T_*$。按[外桥高矩](../arrival/apart.md#从外窗出发后在内盒的访问矩)，有
$$
   \int T_D\,d\mu_{BB}\lesssim m\,(v\mathbf1_{\{B=W\}}+\mathbf1_{\{B=F\}}),
   \qquad
   \|T_D\|_k\lesssim_k m,\quad
   \|T_*\|_k\lesssim_k m(t')^{3-\rho-3/k}.
$$
$F$ 的内壳取距 $D$ 为正比例，故在原证明中把外端距离换为 $r$ 即可。对 $T_D^{1-\delta},T_D^\delta,T_*,\Phi_l$ 使用 Hölder，首因子用 $1/(1-\delta)$ 阶，其余均取足够大固定阶使 $3/k\le\delta$，不足的份额用主桥总质量补足。乘 $O(r^{-6})$ 即得 (2)。
