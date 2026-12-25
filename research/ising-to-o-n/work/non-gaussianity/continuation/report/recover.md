# 用振幅表重现磁窗及更换振幅表的代价

**研究推导，待复核。** 在[本批设定](README.md#模型与假设)下假设 W 和可积二荷纪录。固定 $1\le k<N$，读前 $k$ 色的平方振幅
$$
 a_i=\sum_{j=1}^k(s_i^j)^2,\qquad
 T=\operatorname{diag}(I_k,-kI_{N-k}/(N-k)),\qquad
 s_i^{\mathsf T}Ts_i=(Na_i-k)/(N-k).
$$
以下只用振幅的线性读数和一枚磁腿。条件图有平移不变性与否均无关。定义
$$
 f_R(i)=\frac{f(i/R)}{R^3\sqrt{g_R}},\qquad
 M(u)=\sum_i u_i\sqrt2\,s_i^1,\qquad
 D_R(h)=\sum_i\frac{h(i/R)}{R^3 b_R}s_i^{\mathsf T}Ts_i .
$$
令 $C_a$ 为给定表后 $M$ 的协方差型，$C_0=\mathbb E C_a$ 为物理协方差。$C_a(u)=C_a(u,u)$，$C_0(u)$ 同理。随机窗代入 $C_0$ 时只代入系数，计算协方差时使用独立样本。

## 有限维随机窗

对任一固定实光滑紧支体窗 $v$，取足够小的二进数 $r>0$。存在实窗 $A=A_{R,r}(a)$，在一个维数至多 $C_v r^{-3}$ 的确定性空间中，且对振幅表是仿射的。沿共同子列有
$$
 \boxed{\begin{aligned}
   \limsup\mathbb E [C_a(v_R-A)+C_0(A)]&\lesssim r^{2b},\qquad b=2-\rho,\\
   \limsup\mathbb E C_a(|A|)^{1/2}&\lesssim r^{1-\rho}\log(2/r).
 \end{aligned}}                                                     \tag{1}
$$
上极限均为先送偶周期体积，再沿纪录子列送 $R$，最后才可送 $r\downarrow0$。常数可依赖 $v,N$ 和纪录常数。$A$ 有正负两部。代入本张表时，$M(A)$ 在均方下重现 $M(v_R)$，换表时它消失。

## 所用的联合极限

沿[可积纪录](../../polar/moment.md)的进一步共同子列，有 $M(f_R)\to X(f)$，$D_R(h)\to D(h)$，任意固定测试的所有联合矩收敛。这里 $X=X_1$，所有 $X_j$ 独立同律，均为中心高斯，核 $G$ 是正 Yukawa 混合，$G(e_1)=1$。由[磁链界 (3)](../../tensor/apply.md#结论)、[任意颜色](../../polar/all.md)和[剩余张量 (1)](../../frequency/residual.md#等式)，
$$
 D=\frac\alpha2\sum_{j=1}^N T_{jj}:X_j^2:+E,\qquad
 E\ \text{中心且与全部磁场独立},\qquad
 |\mathbb E E(y)E(z)|\lesssim G(y-z)^2,\qquad \alpha\ge1/2 .           \tag{2}
$$
在此只需到两枚张量两枚磁腿的混合矩和张量自身的矩。二荷两点 $K$ 由轴向支配及纪录在有界区满足 $K(y)\lesssim |y|^{-2\rho}$，无接触项，故 $G(y)\lesssim |y|^{-\rho}$。这个幂用的是 $2\alpha^2G^2\le K$。由正混合，对 $0<u\le L$ 有
$$
 G(u)\gtrsim_L u^{-1},\qquad
 u G(u)\ \text{不增},\qquad
 |\nabla^j G(y)|\lesssim_L |y|^{-\rho-j}\quad (j=1,2,\ 0<|y|\le L).
$$
导数界将 $e^{-m|y|}$ 留一半吸收 $(m|y|)^j$，再用 $G(|y|/2)$。

## 在每个小格中只取一个坐标

以边长 $r$ 的立方格分割支撑，只留与其相交的格 $B_i$。置 $w_i=\int_{B_i}v$，在各格取同一非负光滑概率密度的缩放平移 $\phi_i$，支在格的中央半格。令
$$
 c=G(\phi_i,\phi_i)\gtrsim r^{-1},\qquad c\lesssim r^{-\rho},
 \qquad A=\sum_i\frac{w_i D_R(\phi_i)}{\alpha c}(\phi_i)_R .          \tag{3}
$$
$|w_i|\lesssim r^3$。极限中乘积的线性部分恰为
$$
 D(\phi_i)X(\phi_i)=\alpha c X(p_i)+Z_i,\qquad
 p_i(y)=c^{-1}\phi_i(y)(G\phi_i)(y).
$$
确由 (2) 作一次高斯缩并即得。$p_i$ 为支在本格的概率密度。$Z_i$ 由三磁 Wick 乘积与 $E(\phi_i)X(\phi_i)$ 组成，两部分彼此正交，且都与磁线性读数正交。

先比较 $X(v)$ 与 $\sum_i w_i X(p_i)$。有 $p_i\lesssim r^{-3}$。为看出这一点，母密度正于一个小球且有界，故 $c\gtrsim r^{-3}\int_{|y|\le c_1r}G(y)dy$。由径向单调，半径换成 $2r$ 只损失常数，得到 $\|G\phi_i\|_\infty\lesssim c$。各格误差密度 $v\mathbf1_{B_i}-w_i p_i$ 一致有界且积分为零。相距至多 $4r$ 的格对合计给方差至多 $Cr^{3-\rho}$，更远的格对由两次消常数及二阶导数至多给
$$
                  C r^2\int_{4r}^{L} t^{-\rho}\,dt\lesssim r^{3-\rho}.
$$
这里 $L$ 足够大且固定，$\rho>1$。

再估计 $\sum_i w_i Z_i/c$，同时估计 $\sum_i w_iD(\phi_i)X'(\phi_i)/c$，其中 $X'$ 为独立磁场。在同格均有未除 $c$ 的二次矩上界 $C c r^{-2\rho}$。对 $D$ 用[张量阶乘界 (2)](../../frequency/residual.md#阶乘增长)即 $\|D(\phi_i)\|_n\lesssim n r^{-\rho}$，对 $X(\phi_i)$ 用四次范数，再用正交投影。近格用 Cauchy，所以这部分方差至多
$$
                   C r^3 r^{-2\rho}/c\lesssim r^{4-2\rho}.
$$
两格中心相距 $t>4r$ 时，未除 $c$ 的协方差至多 $C G(t/2)^3$。这由三磁 Wick 配对以及 (2) 的剩余核界逐项可见。又 $c\ge G(r)$，因而 $G(t/2)/c\le 2r/t$。远格合计至多
$$
              C\int_{4r}^{L} t^2 G(t/2)(r/t)^2\,dt
                                     \lesssim r^{3-\rho}.
$$
这就证明 (1) 首行，因为 $3-\rho>4-2\rho$。所有有限格积先固定 $r$ 传递联合矩，独立一份时直接相乘。

最后，$B=\sum_i|w_i|\phi_i$ 一致有界且支在固定紧区。逐项非负的条件二点和 Cauchy 给
$$
 \mathbb E C_a(|A|)^{1/2}
    \le (\alpha c)^{-1}(\mathbb E\max_i|D_R(\phi_i)|^2)^{1/2}
                                             C_0(B_R)^{1/2}.
$$
取偶数 $n\asymp\log(2/r)$，先逐格传递 $n$ 阶矩，再用上面的阶乘界，得到 (1) 第二行。

## 两份协方差不能共有非零的下界

沿任何使条件二点在可数测试族上有共同分布极限的进一步子列，记随机极限型为 $C$。取有理线性空间，包含可数稠密的光滑窗及所用各格密度。对每一枚测试 $u$，几乎必然有
$$
             \inf_h \big\{C(u-h)+G(h,h)\big\}=0 .                   \tag{4}
$$
确实可连同张量读数一起抽取，条件协方差由 Jensen 紧，(1) 首行由非负性传至极限。每个有限空间内可将 (3) 的随机系数逐样本用有理数逼近，继而送 $r$ 至零。可数求交即可。特别地，任何同时受 $C$ 与 $G$ 的有限倍控制的半正定型都为零，因为它在 $u$ 处的平方根至多为 $u-h,h$ 两处平方根之和。对连续的型可从稠密集延拓此结论。这里只说二次型的共同下界。尽管 $\mathbb EC=G$，不能由此推出单个 $C$ 为零。
