# 无参考点对的单极定标和真实大荷极限

**研究定理，推导待复核。** 在[原 GG 大点荷实验](../match/pointlaw.md#取极限的次序)中，直接采用[逐点紫外乘子](../lattice/fusion.md#逐点常数和全表公式)。每个 $N,L$ 先按任意无偏正方偶周期取热力学聚点，再让 $N,L\to\infty$，相对速度任意。允许在每个 $L$ 先取真实连续点单极。这一论证只在最后接合外区时使用宏观壁的逼近，球内权本身由开块磁高斯和原真空积分比较得到。

## 单点常数

物理原参数及小电荷取[原齐次模型](../diagonal/bulk.md)的一套，物理质量平方增量 $t_N\to t\in\mathbb R$。令 $C=e^2/(4\pi^2)$，$A=A(t,\cdot)$ 为[磁密度代价](../convex/constant.md#结论)，$J_t(v)=A(t,v)-|v|^2/(2C)$。用[单荷面积常数](../determinant/field.md#结论)
$$
   \alpha=\frac{\eta(3/2)}{4\pi},\qquad
   \lambda=\sqrt{4\pi}\alpha,\qquad
   v_b(y)=\frac{b y}{4\pi |y|^3}.
$$
其中 $\eta$ 为 Dirichlet eta 函数。对 $b\ne0$ 令
$$
 \begin{aligned}
    c(b)&=-|b|^{3/2}\int_{\mathbb R^3}
                 W_1(v_1(y))\log(|b||y|^2)\,dy,\\
    \Theta_t(b)&=c(b)-\frac{b^2}{8\pi C}
          +\int_{|y|<1}\!
               \left[J_t(v_b(y))-\lambda|v_b(y)|^{3/2}\right]\,dy .
 \end{aligned}                                                       \tag{1}
$$
$W_1$ 为时长一的布朗桥面积密度。两积分绝对收敛，第二项使用[大磁密度修正](../localcost/magnet.md#结论)。见[单荷确定常数 (2)](../determinant/excision.md#换到原格点乘子)。基准半径一与[单点有限部分](../match/part.md#单点减除)相同。

## 绝对配分

对固定有限个互异宏观点 $z_i$，$q=\sum_i n_i\delta_{p_i}$，$\sum_i n_i=0$，$n_i/L^2\to b_i\ne0$，物理点 $x(p_i)/L\to z_i$。设 $\rho=\sum_i b_i\delta_{z_i}$，格距 $\epsilon=d5^{-N}$，$c_N=C\epsilon$，$G$ 为无限格单位步长 Green 函数。$z_N(q)$ 记带荷裸配分除以真空配分，$\Pr_q$ 为自身归一的真磁通律。设
$$
  Y_L(F)=L^{-3}J_N(F(\cdot/L)),\qquad
  d\Xi^{\rm abs}_{N,L}
       =z_N(q)\prod_i\left[
          e^{n_i^2G(0)/(2c_N)+b[n_i]}\epsilon^{-\Delta_{n_i}}\right]\,
                        d\operatorname{Law}_q(Y_L).
$$
这里 $J_N$ 以 $2\pi$ 为单位磁通，对偶边取精确线积分。$b[n]$ 和 $\Delta_n$ 分别为真实格上[单荷有限常数](../lattice/fusion.md#逐点常数和全表公式)和[单荷指数](../determinant/index.md#结论)，不同于 $b_i$。对任意实 Schwartz 一形式 $F$，
$$
 \boxed{\quad
    \lim_{L,N\to\infty}L^{-3}\log
          \int e^{L^3 v(F)}\,d\Xi^{\rm abs}_{N,L}(v)
                 =\mathcal L_\rho(F)-\sum_i\Theta_t(b_i).
 \quad}                                                             \tag{2}
$$
$\mathcal L_\rho(F)=\sup_v[v(F)-\mathcal I_\rho(v)]$ 用[同一有限部分](../match/part.md#单点减除)。强缓增分布空间的开、闭集大偏差上下界使用速度 $L^3$ 和未归一费用
$$
                       \mathcal I_\rho(v)+\sum_i\Theta_t(b_i).      \tag{3}
$$
特别地，逐点乘子以外的裸配分负对数在此速度下给出 $\min\mathcal I_\rho+\sum_i\Theta_t(b_i)$。$\Theta_t$ 为逐端绝对常数，内含物理压力的高密度修正，未要求有小源三次律或非零平台。

## 真空零场的下界

先固定一枚荷列，沿用[内球体积及窗口](cell.md#记号与目标)。此处 $I$ 是半径 $\sigma=a^{3/4}\ell^{-3}$ 的内球，$R=\sigma/a$，$S_0$ 为真空完整内站和。记
$$
     d\nu_0=\mathbf1_{\{|Z|\le\ell^2,\ |X|\le\ell^6\}}
              \exp\{-S_0-L^3\pi_h|B_\sigma|\}\,dY .
$$
$u$ 为[球内记录](../match/collar.md#坐标)，即拉回真空面的分片物理密度，在未读到的余部补零。记 $\eta_h=C_M a^M$ 为[统一真空精度](../localcost/period.md#记号与结论)，$M$ 可先选充分大。则对弱星拓扑下零场的每个邻域 $\mathcal N$，
$$
 \begin{aligned}
   \limsup_{L,N\to\infty}L^{-3}\log\nu_0(1)&\le\eta_h |B_\sigma|,\\
   \liminf_{L,N\to\infty}L^{-3}
       \log\nu_0\{u\in\mathcal N,\ E(X)\le m\ell^4\}
                                         &\ge-\eta_h |B_\sigma| .
 \end{aligned}                                                       \tag{4}
$$
第一式由[开域磁密度上界 (3)](../wallfield/open.md#开域和结论)及 $A\ge0$。第二式用[有孔域拼接 (4)](../wallfield/patch.md#输入和结论)在无孔、零背景、目标为零的情形。这里要把下界的窗常数取成一，说明余量。

只取[指定零周期的窄窗样本](../localcost/period.md#记号与结论)，其标量模至多 $\ell^2$，归一主面至多 $C_*\ell^{11/2}$，$h$ 大后距所需面阈值 $\ell^6$ 尚有固定比例余量。直接按[周期盒接回背景](../wallfield/patch.md#在小盒中接回背景)，式 (8) 中 $f_* = f_L^0=0$，过渡误差在 $L$ 足够大后至多 $g$，独立缝箱、零心弧和未读标量单位盘都保持本页的窗。盒中已抽取的标量无需再扰动，站规范只旋转圆盘。原下界的壁损失按固定 $h$ 可送零。拼接保证任意弱 $L^2$ 邻域，因密度在固定 $h$ 的共同 $L^\infty$ 球内，逼近 $L^1$ 测试即可给弱星邻域。最后由[能量截断 (7)](cell.md#能量截断)把 $E(X)>m\ell^4$ 的部分减去，因 $c R^3\ell^4\gg\eta_h|B_\sigma|$ 不改下界。以上比较没有使用内球真空边界已给定的假设。

真空站能可选 $\mathrm{eLh}+\mathrm{wLh}$ 或其扣零形式。若改为扣零，则在 $\pi_h$ 中相应改变每物理体积的常数，定义该数的固定开盒允许 $O(a^M)$ 的边带误差。对 [U24 的单点行](../match/seam.md#共同内球)，若原来的 $S_A$ 已扣零而 $S_0$ 未扣零，按[站常数界](cell.md#保留标量磁核)代价至多 $C m a^2$，仍在下式误差内。换回外区时，只要给全表和每枚外区站都加回同一站常数，未补的仍仅有内区这些站和固定宽的界面。

## 内球的绝对费用

对本点用 $\mu_i$ 表 [U24 的正权 (1)](../match/seam.md#共同内球)。其真空参考 $\nu_0$ 与 $\mu_i$ 的差别仅在 $S_A$ 代替 $S_0$。以 $U$ 为保留变量，先把两端的全部标量积分掉，所得边缘记作 $\mu_i^U,\nu_0^U$。由[开块标量积分 (6)](cell.md#给定真空键的标量积分)及[回路比较 (1)](loop.md#结论)，在 $E(X)\le m\ell^4$ 上有
$$
 \limsup_{N,L\to\infty}\sup_U
    \left|L^{-3}\log\frac{d\mu_i^U}{d\nu_0^U}(U)
                          +\mathcal D_R(b)\right|
       \le C\big(\ell^{-5/2}+a^{1/4}\ell^C\big)=:\delta_h .
                                                                    \tag{5}
$$
这里上确界只取相应内键窗口。费用
$\mathcal D_R(b)=\int_{|y|<R} T(v_b(y))\,dy$，
其中 [U6 的剩余核 $T$](../determinant/excision.md#单荷积分)使用单荷宏观磁通密度，$R$ 以 $a L$ 为长度单位。这是整份有界能量表上的相对比较，没有在有源真空中先假定典型小角。

以 $H_{i,N,L,K}$ 记[未定内球数 (1)](../match/gate.md#一个内球的数)，由[含法向数据的常数 (4)](../match/neck.md#依赖边界的常数)给出 $d_i$。对每个固定 $K\ge1$，
$$
 \boxed{\quad
    \limsup_{N,L\to\infty}
       \left| H_{i,N,L,K}
            +W_{b,t}(\sigma,1)+\mathcal D_R(b)\right|
                         \le \delta_h+\eta_h |B_\sigma|.
       \quad}                                                       \tag{6}
$$
$W_{b,t}(\sigma,1)=\int_{\sigma<|x|<1} A(t,v_b(x))\,dx$。

**证明。** 因每个球壳的超额非负，$d_i\ge W_{b,t}(\sigma,1)$，在记录为零时取等。故对全部记录都有
$$
       W_{b,t}(\sigma,1)\le d_{i,K}(u)
            \le W_{b,t}(\sigma,1)+K d(u,0).
$$
上界证明先在有界能量部分用 (5) 和 (4) 第一行，剩余部分直接用[带荷能量尾 (7)](cell.md#能量截断)。实际先提出共同的 $e^{-L^3 W_{b,t}(\sigma,1)}$。剩余部分的额外负指数 $cR^3\ell^4$ 大于 $|\mathcal D_R(b)|+\delta_h+\eta_h|B_\sigma|$，因为 $\mathcal D_R(b)=O_b(1+\log R)$。下界只取 $E(X)\le m\ell^4$ 和 $d(u,0)<\zeta$，以 (5) 和 (4) 第二行给出，多付 $K\zeta$。先在固定 $h,K$ 下送内极限，再让 $\zeta\downarrow0$。这证明 (6)，右边与 $K$ 无关。故还可按原次序再送 $K\to\infty$，没有对任意增长的 $K(N,L)$ 作断言。$\square$

## 逐点乘子和全表

写
$$
      D_{n,N}=\frac{n^2G(0)}{2c_N}+\Delta_n\log(1/\epsilon)+b[n].
$$
对[单点数 (3)](../match/pointlaw.md#先留一份单点常数)的 $C_i(\omega)$，用完全相同的树规则及细面心球，便有
$$
  \lim_{h\to\infty}\limsup_{K\to\infty}
        \limsup_{N,L\to\infty}\sup_\omega
      \left| C_i(\omega)+L^{-3}D_{n_i,N}+\Theta_t(b_i)\right|=0 .
                                                                    \tag{7}
$$

确实对角自能为孤立全格面 $\|U_b^f\|_2^2/(2g_N^2)$，扣去内球后恰剩球外尾。按 (6)，$-C_i(\omega)-L^{-3}D_{n_i,N}$ 与
$$
 \begin{aligned}
    W_{b_i,t}(\sigma,1)+\mathcal D_R(b_i)
        &+\frac{S(n_i;s,\omega-p_i)
                     -\Delta_{n_i}\log(1/\epsilon)-b[n_i]}{L^3}\\
        &-\frac{\|U_{b_i}^f\|^2_{2,(I_i^f)^c}}{2g_N^2 L^3}
 \end{aligned}
$$
之差在内两极限中至多为 (6) 的误差。$S$ 是[孤立细层行列式](../determinant/pin.md#结论)之和。按[确定换算 (3)](../determinant/excision.md#换到原格点乘子)，该表达式趋于 $\Theta_t(b_i)$。其中 $S$ 的 $\kappa_s$ 项由同一份终点软钉修正消掉。内球回路余下 $\alpha|b_i|^{3/2}\log R+c(b_i)$，逐点指数的换算留下 $\alpha|b_i|^{3/2}\log a$，二者与 $W$ 的 $\alpha |b_i|^{3/2}\log(1/\sigma)$ 刚好配平。$\log(1/\epsilon)$ 前始终使用准确的 $\Delta_{n_i}$。特别在 $N\gg L$ 时没有将这个大数与指数近似的误差相乘。其余的球外自能与径向 Maxwell 费用给出 (1) 中的负项。得 (7)。

最后用[全表证明在扣去参考对以前的式 (4)](../match/pointlaw.md#先留一份单点常数)。该处全表上界、径向端下界和原格热力学读法只要求统一选用同一套分块相位，可用本页的树规则。左边的单点数即使先对分块平移取算术平均也仍有 (7)。故对紧支光滑 $F$ 得 (2)，特别 $F=0$ 给总质量的对数极限
$$
                -\min\mathcal I_\rho-\sum_i\Theta_t(b_i).
$$
对任意实 Schwartz 一形式，取[已归一的真磁通律](../match/pointlaw.md#取极限的次序)，其对数矩极限为 $\mathcal L_\rho(F)+\min\mathcal I_\rho$，好率为 $\mathcal I_\rho-\min\mathcal I_\rho$。这两条也直接由该处两式各自除去本身总质量得到。再乘刚求出的绝对总质量即给 (2) 与 (3)。因而无需在最后引入任何参考距离，变动点表和取整均只用原实验的数据。

固定每张表后若已先得到逐点定标的[真实连续联合律](../current/unique.md)，相同结论也适用于这些律。确实每个固定 $L$ 只需保留有限组紧支窗和该表的总质量，沿实现这些读数的格距列作任意精度的对角选择。强拓扑及非紧支测试用上述已归一律的结论。这一步没有认定任意热力学态在固定荷处都有唯一的连续联合律。
