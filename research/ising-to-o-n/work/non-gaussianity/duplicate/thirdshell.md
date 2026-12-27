# 指定三臂中的一个终点，消去三次对二次的余项

**研究推导，待复核。** 取[真实三臂](prism.md#结论)的三维最近邻零场单位球面，任意固定有限 $N\ge3$，偶周期磁化率端点先取原温度周期热力学极限，W。两层宽二荷纪录 $r\ll s$，$3/2<\rho<2$，内核有向外正则半径，取标准光滑外轴盒。沿用 $g,b,d=\alpha b/g,\ \alpha=1/\sqrt2,\ V,t,\lambda,S,C,K$，其中 $\lambda$ 是三条弱臂的真实单位，$C_i=\sqrt{2/g}\,s_i^3$。

## 结论

[三次对二次 (1)](../blocktilt/opposite.md#结论)及[全色公式 (1)](prism.md#结论)中必有
$$
                           \boxed{\qquad a=0 .\qquad}                \tag{1}
$$
允许 $\lambda/t^2\to0$，不要求二荷可积。特别在精确原点，对所有固定非负光滑普通内窗 $f$，与原点有正距时有
$$
         \frac{\pi[V^3\bar S_0^2\bar S(f)]}{6\lambda d}
                                   \longrightarrow L(f)=\int f .
$$
这是在同一份微观根放两枚腿；没有在该点合入第三枚腿。

只须在 $d\to0$ 时证明。确实若 $d$ 的极限为正，由[宽纪录的共同极限](../blocktilt/floor.md#结论)有 $d_s/d_r\to1$，这里 $d_R=b_R/g_R$ 不含 $\alpha$。由[两端传递](boundary.md#结论)和[无碰撞概率](interpolate.md#同一对窗的无碰撞概率)，$t,\lambda\to1$，故[固定原点的强回归](../blocktilt/fixedroot.md#结论)给出 (1)。

## 保留同一条接入臂

取支于三座互离小盒的非负光滑内窗 $f,l,h$，$L(l)=L(h)=1$。在[同表真实桥](../traceaxis/active.md#普通链的绝对时间)上指定三条从 $V$ 到 $S(f),S(l),S(h)$ 的普通桥，三份 $V$ 的磁权相同。用 $\mathbb E_f$ 表该指定配法的未归一积分除以 $\lambda$，故
$$
   \mathbb E_f1=\frac{\pi[V^3\bar S(f)\bar S(l)\bar S(h)]}{6\lambda}
                                      \to L(f)
$$
由[真实三臂的平面强回归](../blocktilt/absolute.md#纯弱远幂)。只读到 $f$ 的那一条臂，按从 $V$ 去 $f$ 的方向记 $T_i,T_{i\to j}$ 为一次时间及有序两次时间。固定格距时桥的读数可在任一周期体积聚点使用，以下界对其选择一致。

$i,j$ 与三份窗有固定宏观间隙，读两点时两点也有间隙。置
$$
          H=1+a/6,\qquad p_i(f)=K(i,f),\qquad c=K(i,j) .
$$
有
$$
 \begin{aligned}
       \mathbb E_f[T_i/b]&\simeq\alpha H p_i(f),\\
       \mathbb E_f[T_{i\to j}/b^2]
          &\le\alpha^2\left[H c+
                (1/2+a/6)\{p_j(l)+p_j(h)\}\right]p_j(f)+o(1).
 \end{aligned}                                                       \tag{2}
$$
误差在相应位置格胞测度下按一次绝对均值。保留下来的末项对 $j$ 靠近 $f$ 的费用是 $O(p_j(f))$，因为另两枚终点始终在远处。

第一行用
$$
    \frac{\pi\big[V^3\bar S_i^2\{
         S(f)\bar S(l)\bar S(h)-C(f)C(l)\bar S(h)
                           -C(f)\bar S(l) C(h)\}\big]}
                           {\lambda d}.
$$
第一项中 $f$ 只能接 $i$ 的一枚腿或 $l,h$ 中一枚，后两项恰去掉后两种接法。由[时间切口](../tensor/cut.md#原格点恒等式)余下的是 $(12/\alpha)\mathbb E_f[T_i/b]$，因有 $3!$ 种起腿标号和两种 $i$ 腿次序，且 $g d=\alpha b$。另一方面由[全色公式](prism.md#结论)，去掉普通边后剩 $2(6+a)p_i(f)$，得到首式。

第二行用[第三色终点 (1)](strand.md#双标记公式)。由于 $C_j$ 只能接 $C(f)$，保留 $S_j$ 接 $i$ 的那些配法，就在同一条臂上依次读 $i,j$。配法仍有 $3!\cdot2$ 种，$j$ 处由第三色指定唯一方向。故该项是 $(12/\alpha^2)\mathbb E_f[T_{i\to j}/b^2]$。其它配法均为非负，保留其总上界即可。这证明 (2)。

## 终点附近的薄壳

取 $f=\psi$ 为一份固定光滑概率窗，写 $A$ 为所读臂的真实终点在内尺度的坐标，以
$$
         \tau=\frac1{r^3 b}\sum_i T_i\,\delta_{i/r}
$$
为该臂时钟。对任意固定小的 $\sigma>0$，取光滑非负概率密度 $\varphi_\sigma$，支于 $\sigma\le |x|\le2\sigma$，高度 $O(\sigma^{-3})$。按[终点壳 (7)](../overlap/shell.md#终点附近的薄壳)选无穷列 $\sigma\downarrow0$ 使
$$
     I_\sigma=\int\varphi_\sigma(x)\mathcal G(x)\,dx\to\infty,
         \qquad
      \sigma^{-3}\int_{|x|\le4\sigma}\mathcal G(x)\,dx
                                           \lesssim I_\sigma .
$$
定义
$$
            Z_\sigma=\frac1{\alpha I_\sigma}
                         \int\varphi_\sigma(x-A)\tau(dx).
$$
则
$$
 \begin{aligned}
    \lim_r\mathbb E_\psi Z_\sigma&=H,\qquad
    \sup_\sigma\limsup_r\mathbb E_\psi Z_\sigma^2<\infty,\\
    \limsup_{\sigma\downarrow0}\limsup_r
                     \mathbb E_\psi Z_\delta Z_\sigma
                            &\le H+C/I_\delta
                     \qquad(\delta\text{ 固定}).
 \end{aligned}                                                       \tag{3}
$$
上式中 $\lim_r$ 均沿给定共同子列。

给出取限细节。把 (2) 的 $f$ 换成 $\psi$ 乘依赖真实终点的壳窗。先给所有不同位置固定间隙，用非负连续核的分离小盒分割和一致逼近即可，因 $f$ 位置保留一次、各桥权非负，误差以固定正包络窗的同阶矩支付。对同壳的两个时间位置还须去掉相互靠近的部分。在固定 $\sigma$ 上，终点与两个标记保留正间隙，可先按终点分为有限个小盒。由[三臂分格 (10)](../blocktilt/thirdarm.md#三条远臂的奇数次标记)，
$$
      \lim_{\eta\downarrow0}\limsup_r
       \mathbb E_\psi\left[
           \sum_{D}\tau(D)^2\right]=0
$$
其中 $D$ 取标记盒内边长 $\eta$ 的格胞。确实该处分格在任意直径档还给足够大奇数 $k$ 的 $\sum_D\tau(D)^k$ 积分上界 $C_\sigma\eta^{\gamma}$，某 $\gamma>0$，总量有全部固定阶矩；以最大格胞质量乘总量即得。邻胞用固定倍数重叠即可。所引分格允许三枚分离真终点，按本页窗平均即可。故同点与近点都可去掉。右边只用局部可积的单个 $\mathcal G(x-y)$。

第一行的一次矩直接用 (2)。对外壳 $\delta$ 先、内壳 $\sigma$ 后的二次矩，上界主项为
$$
    \frac{H}{I_\delta I_\sigma}\iint
          \varphi_\delta(x)\varphi_\sigma(y)
                      \mathcal G(x-y)\mathcal G(y)\,dx\,dy .
$$
这里已平移终点至零并用 $\int\psi=1$。同壳时由上述积分界，此项一致有界；固定 $\delta$ 后送 $\sigma$ 至零时趋于 $H$。反序交换两个壳，同壳仍有界，固定外壳时则为 $O_\delta(1/I_\sigma)$。两种次序的其余项至多 $C(1/I_\delta+1/I_\sigma)$，因为 $p_j(l),p_j(h)$ 在所有壳上有统一上界。这给出 (3)。

从所选壳中再取 $\sigma_k$ 使 $I_{\sigma_k}\ge2^k$，并使与全部较早壳的交叉矩上极限至多 $H+C/I_{\sigma_j}+2^{-k}$，$j<k$。对头 $n$ 个 $Z_{\sigma_k}$ 求平均，先送格距再送 $n$，一次矩趋于 $H$，二次矩上极限至多 $H$。有限测度的总质量趋一，故 Cauchy 给 $H^2\le H$。而 $a\ge0$，遂得 (1)。
