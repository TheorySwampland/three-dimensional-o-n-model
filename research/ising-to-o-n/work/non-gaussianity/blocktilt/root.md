# 前若干枚磁根控制强场横向二荷

**研究推导，待复核。** 沿用[极点以前的横向二荷](medium.md)的三维最近邻零场单位球面、固定有限 $N\ge4$、偶周期磁化率端点，在该温度先取周期热力学极限。假设 W 并沿可积二荷纪录的共同子列，取主窗 $M$ 和非负光滑内支二荷窗 $w$。仍令 $\tau^2=1-\mathbb E_0 M^4/3$。写
$$
 \mathbb E_0 e^{tM}=\prod_j(1+\lambda_j t^2),\qquad
 \theta_j=\lambda_j/\tau,\qquad
 \sum_j\theta_j^2=1/4,\qquad
       m=\lceil\log(1/\tau)\rceil,\qquad
       A_R=\sum_{j\le m}\sqrt{\theta_j} .                            \tag{1}
$$
参数降序，缺项补零。$R$ 固定时窗口只用有限个有界真自旋，配分按 $t^2$ 的阶至多 $1/2$，由[单轴磁根](../../continuity/cone-source.md#实铁磁图)及二、四阶系数得上述式子。所有场都是辅助求矩的实源。

## 结论

若实场强 $t=t_R$ 满足
$$
              t^2\tau=O(1),\qquad |t|\sqrt\tau A_R\longrightarrow0 ,
                                                                    \tag{2}
$$
则[横向二荷的磁平方近似 (2)](medium.md#结论)成立。特别地，

* 无额外根谱假设时，可以取 $|t|\sqrt\tau\,\log^{3/4}(1/\tau)\to0$。
* 若 $A_R\to0$，则整个极点区间 $t^2\tau\le L$ 都有磁平方近似。一个更强而只用最近零点的充分条件是
$$
                      \lambda_1=o(\tau/\log^2(1/\tau)).
$$

前者用 $A_R\le m^{3/4}/\sqrt2$，后者用 $A_R\le m\sqrt{\lambda_1/\tau}$。未证明 W 能使 $A_R$ 趋零。对于 $N=3,4$ 已有[全区间结论](medium.md)，本页的应用是 $N\ge5$。

令 $\zeta_i=s_i^Y+\mathrm i s_i^Z$，$Y,Z$ 垂直场轴，
$v_i=w(i/R)/(R^3 b_R)$。采用缩放后的复参量 $z$，
$$
       F_R(z)=\frac{\mathbb E_0
            \left|\sum_i v_i\zeta_i^2\right|^2 e^{zM/\sqrt{\tau}}}
                             {\mathbb E_0 e^{zM/\sqrt{\tau}}}.
$$
将期望理解为对分子中平方与指数的乘积取平均。给定 $S<\infty$，对实 $|s|\le S$ 有
$$
       |F_R(s)-F_R(0)|\ \lesssim_S\ s^2 (1+A_R)^2 .                 \tag{3}
$$
当 $A_R\to0$，还将证明 $F_R(z)-F_R(0)\to0$ 于全平面复紧集。

## 只消掉前段的极点

对任意整数 $k\ge0$，置
$$
      B_k(z)=\prod_{j\le k}
                \frac{1+\mathrm i\sqrt{\theta_j} z}
                     {1-\mathrm i\sqrt{\theta_j} z},\qquad
       h_k=1/(2\sqrt{\theta_{k+1}}).
$$
零参数对应的 $h_k$ 理解为无穷。$B_k$ 在实轴的模为一，在上半平面消掉配分的前 $k$ 个零点对应的极点。对 $0\le\Im z\le h_k$，有
$$
               |B_k(z) F_R(z)|\le C \tau^{-2}(1+|z|)^4 .           \tag{4}
$$
在可去点取全纯延拓，常数与 $k$ 无关。

具体地用[复盘的三方向插值](medium.md#横向二阶矩的复盘)。每个点对 $i,j$ 取含场轴的两枚零方向平方，方向参数 $d=(1-u\cdot u')/2$ 在 $(0,1]$ 取三个不同固定值。各配分比按[逐根交错](../harmonic/point.md#一份可在极点尺度展开的量)为
$$
 H_{ij}(z,d)=P_{ij}(z^2/\tau)
           \prod_{\ell\ge1}\frac{1+\phi_\ell z^2}{1+\theta_\ell z^2},
       \qquad
         \theta_{\ell+4}\le\phi_\ell\le\theta_\ell .
$$
$P_{ij}$ 为次数至多二的非负系数多项式，$\phi_\ell$ 及 $P_{ij}$ 可依赖 $d$。在零点交错中，若沿热力学极限有某批根走向无穷，逐个提取有界区域内的根即可，因固定 $R$ 时各整函数均为有界窗的磁指数积分，关于 $t^2$ 阶至多 $1/2$，由根完全确定。对 $P_{ij}(1)$，根比在 $z=\sqrt\tau$ 至少是 $(1+\lambda_1)^{-4}$，故由[有界真实场的估计](medium.md#横向二阶矩的复盘)，
$$
                          \sum_{ij}v_i v_j P_{ij}(1)\le C .
$$

在 (4) 的条带内令 $y=\Im z$。当 $\ell\le k$，乘入相应的 $B_k$ 因子后，
$$
       \frac{|1+\phi_\ell z^2|}
            {|1-\mathrm i\sqrt{\theta_\ell}z|^2}
      \le \frac{1+\theta_\ell |z|^2}
             {1+2\sqrt{\theta_\ell}y+\theta_\ell |z|^2}\le1 .
$$
其余各根若 $\Re(z^2)\ge0$ 则单个比值的模至多为一。否则 $|z|^2\le 2 y^2$，各分母的模至少 $3/4$，故尾积的模至多
$$
    \exp\left(C y^2\sum_{\ell>k}(\theta_\ell-\phi_\ell)\right)
        \le \exp(4C y^2\theta_{k+1})\le C' .
$$
按 $v_i v_j$ 求和及三方向插值就得到 (4)。

## 实轴向外插值

由[全实轴多项式上界 (1)](axisbound.md#横向二荷的全实轴多项式上界)，有固定整数 $q\ge4$ 使
$$
         \left|\frac{B_k(s) F_R(s)}{(1-\mathrm i s)^q}\right|
                                \le C \qquad(s\in\mathbb R).
$$
按 (4)，条带内同一全纯函数的模至多 $C\tau^{-2}$。故三线定理给
$$
 \boxed{\qquad
       |B_k(z) F_R(z)|\le C (1+|z|)^q
             \exp\left(4\Im z\,\sqrt{\theta_{k+1}}\log(1/\tau)\right)
                    \qquad (0\le \Im z\le h_k).
        \qquad}                                                     \tag{5}
$$
无限条带先取有限高度再放开即可。$k=m$ 时指数至多 $4\Im z\, A_R$。在 $0\le y\le 1/2$ 上，
$$
     |B_m(z)|^{-1}
       \le \prod_{j\le m}
          \frac{1+\sqrt{\theta_j}y}{1-\sqrt{\theta_j}y}
       \le e^{C y A_R}.
$$
用共轭对称，对 $|\Re z|\le S+1$、$|\Im z|\le c/(1+A_R)$ 有 $|F_R(z)|\le C_S$。Cauchy 的二阶导数估计及偶性给出 (3)。

## 消失的根和

若 $A_R\to0$，则 $h_m\to\infty$ 且 $B_m$ 在复紧集上一致趋于一。由 (5) 可从任意子列抽取 $F_R$ 的整函数极限，且在全平面模至多为 $C(1+|z|)^q$。故极限是次数至多 $q$ 的多项式。对每个固定实 $s\ne0$，[极点实场常数 (2)](../harmonic/sharp.md#结论)给
$$
              0\le\limsup_R F_R(s)
                         \le4\alpha^2\iint w(x)G(x-y)^2 w(y)\,dxdy .
$$
这里右侧与 $s$ 无关，尽管收敛估计只在避开零的实紧集上统一。故极限多项式必为常数，零场值已经确定。由抽列任意性，得到所述全平面紧收敛。

在 (2) 下，将任意子列再取到 $|t|\sqrt\tau$ 有极限。若为零，用 (3)；若为正，则 $A_R\to0$，用刚证的常数结论。于是 $F_R(t\sqrt\tau)-F_R(0)\to0$。按[一次时间下界](medium.md#一次时间的下界)，这就给任意非负内支光滑窗的横向磁平方近似。一般实窗可按两个非负窗的差处理。

## 只保留有限枚较大的根

若有固定整数 $k\ge0$ 使
$\sum_{k<j\le m}\sqrt{\theta_j}\to0$，再取子列使 $\theta_j\to\theta_j^*$ 于 $j\le k$。任意实轴上的子列极限必有形式
$$
       F_*(s)=
          \frac{P(s^2)}{\prod_{j\le k}(1+\theta_j^*s^2)},\qquad
          \deg P\le\#\{j\le k:\theta_j^*>0\}.                       \tag{6}
$$
更精确地，乘去前 $k$ 个分母后在全平面复紧集有一致收敛子列。确实仍用 (5) 的 $B_m$ 和 $h_m$，此时也有
$\sqrt{\theta_{m+1}}\log(1/\tau)\to0$。$B_m/B_k$ 在复紧集趋于一，且在上半平面
$$
       \prod_{j\le k}(1+\theta_j z^2)/B_k(z)
                         =\prod_{j\le k}(1-\mathrm i\sqrt{\theta_j}z)^2 .
$$
因此去分母的极限有全平面多项式增长。再用偶性及实轴的极点场常数上界即得 (6)。

以 $k=1,\ \theta_1^*>0$ 为例，[带场横向分解 (1)](../harmonic/transverse.md#结论)及[零场无余项](vanish.md)还给出
$$
       F_*(s)=F_*(0)+c(w)\frac{\theta_1^*s^2}{1+\theta_1^*s^2},
                     \qquad 0\le c(w)\le F_*(0).
$$
此处用到两端的下界 $F_*(s)\ge2\alpha^2(w,G^2 w)=F_*(0)$。本页尚未排除这份额外的非负二次型。
