# 两枚二荷近对的扣除与无色二次和的方差

**研究推导，待复核。** 在三维零场最近邻单位球面模型的偶周期磁化率端点 $\beta_*$ 工作，先取该温度的周期热力学极限。固定有限整数 $N\ge3$。用[两团二荷](cluster.md)的 $z,g_r,b_r$ 和最大模距离，$q_r=b_r/g_r$。以下对两枚近对保留二点乘积的系数一。最后在 W 及无纯接触子列的条件下给出任意分量的[无色圈二次和](../fock/pressure.md)零剂量重整，不要求 $q_R$ 有正下界。

## 两枚近对

写 $C$ 为[带背景的标签矩](../../large-charge/labelexchange.md#三角不等式)，$K_{ab}=C(2a-2b)$。设 $r,D$ 两个二进半径均满足某一 $3/2<\sigma<3$ 的二荷纪录式，常数统一。取
$$
            1\vee |a-b|,\ 1\vee |c-d|\in[r,2r) ,
           \qquad |i-j|\asymp D\quad(i\in\{a,b\},\ j\in\{c,d\}) ,
$$
其中前两份距离都在 $[r,2r)$ 内，$D\ge C_*r$，$C_*$ 充分大。则无须 W，
$$
     \boxed{\qquad
        |C(2a-2b+2c-2d)-K_{ab}K_{cd}|
                             \lesssim b_r^4\,g_D/g_r .
       \qquad}                                                       \tag{1}
$$
$r=1$ 允许组内两标签相同。互换一组正负号也适用。

记 $A=C(a-b),\,B=C(c-d),\,M=C(a-b+c-d)$。有 $A,B\asymp g_r$，各跨组普通二点 $\asymp g_D$，用[合格半径的比较](../onset/pin.md#结论)。由空背景四标签三角，
$$
        |\sqrt M-\sqrt{AB}|\lesssim g_D,\qquad
               M=AB\,[1+O(g_D/g_r)]\asymp g_r^2 ,
$$
因 $g_D/g_r\lesssim r/D$。下文用
$$
    K_{ab},K_{cd}\lesssim b_r^2,\qquad
    \sqrt{K_{ad}}\lesssim b_D\lesssim b_r g_D/g_r,\qquad
                   C(2a-b-d)\lesssim b_r g_D
$$
及其换端式。最后两项分别用[普通增长 (1)、近远两腿 (3)](../twoplane/regular.md#结论)。若 $r=1$，合点时也可由 $|z_a|\le1$ 及普通配对上界直接得到。

令 $P=C(2a-2b+c-d),\,Q=C(a-b+2c-2d)$。添一份普通偶极，用[六点三角 (2)](../../large-charge/labelexchange.md#三角不等式)得
$$
      |\sqrt{PA}-\sqrt{K_{ab}M}|
          \le\sqrt{C(2a-b-d)C(2b-a-c)}
          \lesssim b_r g_D .
$$
故 $P/M=K_{ab}/A+O(b_r^2g_D/g_r^2)$，同理 $Q/M=K_{cd}/B+O(b_r^2g_D/g_r^2)$。

现在保留每点的第一根腿，同时另添一根正腿和一根负腿。所需的交叉项为 $J=C(2a-b+c-2d)$。在背景 $a-d$ 上对 $+a,-b,+c,-d$ 用四标签三角，
$$
      \sqrt{J\,C(a-d)}
       \le \sqrt{C(2a-b-d)C(a+c-2d)}+\sqrt{K_{ad} M}
       \lesssim b_r g_D .
$$
所以 $J\lesssim b_r^2 g_D$，另一交叉项 $J'=C(a-2b+2c-d)$ 同样。最后以 $a-b+c-d$ 为背景再作三角，
$$
      \left|\sqrt{M\,C(2a-2b+2c-2d)}-\sqrt{PQ}\right|
                         \le \sqrt{JJ'}\lesssim b_r^2 g_D .
$$
平方后除以 $M$，得到 $PQ/M$ 加 $O(b_r^4g_D/g_r)$。代入 $P,Q,M$ 即得 (1)。四次三角都在实际格点上使用，允许先在充分大的有限偶周期图上保留统一常数。

## 只加一个区间条件

取 W 和一条 $3/2<\rho<2$ 宽二荷纪录 $R$。另假设[普通二点的区间增长 (1)](../continuation/scales/interval.md#结论)，即某个 $\delta>0$ 使
$$
            X_l/X_s\lesssim(l/s)^\delta
                         \quad(1\le l\le s),\qquad X_s=\sum_{Q_s}G .
                                                                    \tag{2}
$$
这排除了纯接触协方差子列。按[同页的全半径比较](../continuation/scales/interval.md#全部半径上的二荷比较)，全部二进半径都有某个 $3/2<\sigma<3$ 的统一二荷纪录，$X_s\asymp s^3g_s$，并且 $q_r/q_R\lesssim_\epsilon(R/r)^\epsilon$。

用[无色圈表](../nullcone/wide.md#高次和)，格点实际时间为 $T_i^\gamma$，$L_{\gamma,R}$ 以 $R^3 b_R$ 除过。记 $Z^\circ=Z-\mathbb E Z$。对固定大盒内的有界格点权 $0\le h_{ij}\le1$，$r\le R$ 为二进数，令
$$
   A_r=\frac1{(R^3 b_R)^2}
      \sum_{\gamma,i,j}h_{ij}T_i^\gamma T_j^\gamma
                       \mathbf1_{\{r\le 1\vee|i-j|<2r\}} .
$$
则任取 $0<\epsilon<6-3\rho$，
$$
        \boxed{\qquad
         \limsup_{\rm vol}\|A_r^\circ\|_2^2
                        \lesssim_\epsilon (r/R)^{6-3\rho-\epsilon}.
        \qquad}                                                      \tag{3}
$$
这里 $r$ 是格点距离，大盒边长为 $R$ 的固定倍数。可分正负处理有号权。

### 同一枚圈

设 $H$ 为含全部位置的固定宏观大盒，$\ell_\gamma=L_{\gamma,R}(H)$，$s=r/R$。用 $O(s^{-3})$ 个边长 $O(s)$ 的盒 $J$ 覆盖 $H$ 内每个半径 $2s$ 的小球，置 $M_s=\max_{\gamma,J}L_{\gamma,R}(J)$。由[高次和 (1)](../nullcone/wide.md#高次和)，对充分大的固定 $k$，
$$
         \mathbb E M_s^k\lesssim_k s^{k(3-\rho)-3},\qquad
                       \left\|\sum_\gamma \ell_\gamma^3\right\|_2\lesssim1 .
$$
一枚圈给 $A_r$ 的量至多为 $\min(\ell_\gamma^2,M_s\ell_\gamma)$。其平方至多 $M_s\ell_\gamma^3$，所以全部同圈贡献至多 $C_k s^{3-\rho-3/k}$。取 $k$ 足够大即可。

### 两枚不同的圈

以 $a,b$ 和 $c,d$ 标出两枚近对。每枚圈两次切开，[指定圈公式 (2)](../insert/sample.md#真空圈的大小)给
$$
        \mathbb E\sum_\gamma T_a^\gamma T_b^\gamma=(N/4)K_{ab} .
$$
两圈不同编号时，对应的四标记密度至多 $(N/4)^2 C(2a-2b+2c-2d)$，因为只取两枚正腿各自全接指定两枚负腿的配法。异号同格点保留标签，任一近对均可独立反号。

先处理 $|a-c|\ge 2C_*r$ 的部分。将 $|a-c|$ 分成 $D$ 档，此时四个跨距都可比于 $D$。从两圈项减掉均值平方的相应部分后，用 (1) 求和，上界为
$$
  C s^6(b_r/b_R)^4\sum_{C_*r\le D\lesssim R}
                      (D/R)^3\, g_D/g_r
   \lesssim s^6(b_r/b_R)^4 g_R/g_r
   \lesssim_\epsilon s^{6-3\rho-\epsilon}.
$$
求和只取二进档，首步用 $X_{CR}\lesssim R^3g_R$ 及 $|i|_\infty\le D/3$ 时 $G(0,i)\ge g_D$，末步写 $g_R/g_r=(b_R/b_r)(q_r/q_R)$。

若 $|a-c|<2C_*r$，给两近对各选一个正标签、一个负标签，令任意异号距离至少为 $r/4$。$r\ge2$ 时这是可行的，因跨对距离小于 $r/4$ 的边只能形成匹配，把每条这样的边两端取同号即可。对 $r=1$ 的全部四标记直接用常数。其余用[两团同号 (1)](cluster.md#同号的一团可有重合)的第一步，尺度取 $r$，将该处的 $B(d)$ 按指数 $\rho$ 定义。这里 $r$ 自身未必为 $\rho$ 纪录，但该步只用 $g_{r/4}\lesssim g_r$，这已由 $\sigma$ 纪录给出。因此每标记的价格至多
$$
         C B(d_i)\frac{\sqrt{g_r}}{D_i}
                   \le C b_R(R/r)^\rho(r/d_i)^{\rho-1/2},
$$
$d_i$ 在一和 $r$ 之间截断。最后的距离乘积按 $r^{-3}$ 计数测度积分有界，因 $2\rho-1<3$，见[同号表求和](cluster.md#分离的两窗二次和)。用 $O(s^{-3})$ 个边长 $O(r)$ 的格盒覆盖这类四元组，总费用至多 $C s^{9-4\rho}$，已够 (3)。此处可略去所减的非负乘积。

## 二次和的中心极限

沿[共同编号](../nullcone/wide.md#共同编号与单圈的测度)的任一圈极限，对非负连续紧支窗 $v$，令
$$
   A_\eta=\sum_\gamma\iint_{|x-y|>\eta} v(x)v(y)\,dL_\gamma(x)dL_\gamma(y).
$$
则 $A_\eta^\circ$ 在 $\eta\downarrow0$ 时有二阶范数极限，且格点的
$\big(\sum_\gamma L_{\gamma,R}(v)^2\big)^\circ$
连同圈表一起依分布收敛到它，二阶矩也收敛。确实固定 $\eta$ 用[多圈取样的收敛](cluster.md#去掉多圈取样的比值假设)及距离截面零测，再用 (3) 开根后按二进档求和。无色二次和的均值本身可以无界。

本页只在 (2) 下处理零剂量。没有用不同颜色振幅之间的负相关，也未控制非零剂量的重整配分。
