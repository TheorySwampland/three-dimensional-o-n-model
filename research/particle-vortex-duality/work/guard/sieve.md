# 用两份零场周期磁化矩检验一个实场剂量

**研究推导，待复核。** 沿用[同向场双盖](canopy.md)的有限图。$X$ 是第一分量，场表 $f_i\ge0$，$S=\sum_i f_i X_i$，$\sigma^2=E_0 S^2>0$。$S'$ 为独立副本，$\widetilde S$ 是双盖上同样权重的两张和。只用零场记
$$
   b_k=\frac{E_0[S^{2k}\mathbf1_{\mathcal E}]}{E_0 S^{2k}},\qquad
   c_k=\frac{Z_{\rm cov}(0)}{Z(0)^2}
          \frac{\widetilde E_0\,\widetilde S^{2k}}
                    {E_0 (S+S')^{2k}},\qquad k=0,1,\ldots .
$$
$\mathcal E$ 为横色 FK 开边上没有奇过缝闭路。$c_k$ 只用两份普通磁化矩和配分比，时间缝时就是周期长 $n,2n$ 的读数，不用反射缝自旋、抽圈或正场下的任何极限。$b_k$ 也可用[反射缝 (2)](canopy.md#给横色簇加条件)写成同类比值。

## 两种检验

用 $R(Hf)$ 表第一轴实场 $Hf$ 下的反射缝比。对一切有限图、正整数 $k$，有绝对常数 $C,c>0$ 使
$$
 \boxed{\begin{aligned}
     1-b_k&\le C\,\big[1-R(\sqrt{2k}\,f/\sigma)\big],\\
     1-R(3k f/\sigma)&\le C(1-b_k)^{1/5}+C e^{-ck},\\
     1-c_k&\le C\,\big[1-R(\sqrt{k/2}\,f/\sigma)\big]+C e^{-ck},\\
     1-R(3k f/\sigma)&\le C(1-c_k)^{1/5}+C e^{-ck}.
 \end{aligned}}                                                     \tag{1}
$$
剂量的上下界故意取得宽松。实际连接第 $2k$ 阶矩的剂量是满足
$$
              H\,E_{H f} S=2k
$$
的唯一正数，并在 $[\sqrt{2k}/\sigma,3k/\sigma]$ 中。更换场形时只须对同一张表重算 $\sigma$。以下证明不取任何体积极限。

### 把高矩变为一次正倾斜

记 $\mu(H)=E_{H f}S$。依[单点谱表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)对 $f$ 求和，$\mu(H)/H$ 递减，从 $\sigma^2$ 起，且至少为 $\sigma^2/(1+H^2\sigma^2/2)$。故 $\mu(1/\sigma)\ge 2\sigma/3$。再用 $\mu$ 递增即得上列 $H$ 的存在、唯一性及区间。固定该 $H$，写 $m=\mu(H)=2k/H$。正负场各半所得概率记作 $Q$，开闭条件核不变。$Q(\mathcal E^c)=1-R(Hf)$。相对于 $Q$，按零场 $S^{2k}$ 加权的表的密度为 $W/E_Q W$，其中
$$
             W=\frac{(|S|/m)^{2k}e^{2k}}{\cosh(H S)}\le 2 .
$$
设 $x=|S|/m$。当 $0<u\le1/2$ 时，
$$
   Q\{|x-1|>u\}\le2e^{-ku^2},\qquad
           |x-1|\le u\ \Longrightarrow\ W\ge e^{-4k u^2}.             \tag{2}
$$
事实上对实数 $\lambda\ge-H$，
$$
 \log E_{H f}\exp\{\lambda(S-m)\}
       =\int_H^{H+\lambda}\mu(t)\,dt-\lambda m
       \le \frac{\lambda^2 m}{2H}
$$
由 $\mu(t)/t$ 的单调性，取 $\lambda=\pm Hu$ 即得尾界，绝对值及两场混合只会缩小该上界。另一式用 $\log x-x+1\ge-2(x-1)^2$ 于所述区间。

$E_Q W$ 有统一正下界。$k\ge8$ 取 $u=\sqrt{2/k}$ 用 (2)。其余 $k$ 用 $E_0 S^{2k}\ge\sigma^{2k}$、$m^2\le2k\sigma^2$ 及 $\log E_0 e^{H S}\le Hm$。因此令 $\delta=1-b_k$，
$$
      \delta\le C Q(\mathcal E^c),\qquad
      Q(\mathcal E^c)\le2e^{-ku^2}+2e^{4ku^2}\delta .
$$
取 $ku^2=\min(k/4,\log(1/\delta)/5)$，端点情形按连续上界，得到 $C(\delta^{1/5}+e^{-ck})$。最后用[实场单调性](canopy.md#给横色簇加条件)得 (1) 前两式。

### 不用反射缝的磁矩

置 $a_j=E_0 S^{2j}/(2j)!$，令
$$
     \Pr(L=j)=\frac{a_j a_{k-j}}{\sum_{l=0}^k a_l a_{k-l}},
                     \quad 0\le j\le k .
$$
同向场的双盖证明可在**给定场总重数为 $2k$** 下使用。无缝分母的系数即 $Z(0)^2\sum_j a_j a_{k-j}$。给定两种角的公共边及场重数，若 $f_*$ 为某套角闭圈均偶过缝的概率，双盖的同阶比值是 $E f_*=c_k$。两图同时过反射缝的比值是 $E f_*^2=E[b_L b_{k-L}]$，因为原来每份配分都关于场倍率为偶函数。故
$$
                 c_k^2\le E[b_L b_{k-L}]\le c_k\le1 .               \tag{3}
$$
于是某个 $k/2\le j\le k$ 有 $1-b_j\le 2(1-c_k)$，由前两式和单调性得到 (1) 末行。

另一方面 $\Pr(L<k/4\ \text{或}\ L>3k/4)\le C e^{-ck}$。确实 $j!a_j$ 是对数凹列。对[实根乘积的截断](../../../ising-to-o-n/work/lee/response.md#单点谱表示)把 $H^2$ 看成变量，系数是非负数的初等对称式，Newton 不等式给出这一结论，再逐项取极限。故 $\Pr(L=j)$ 对 $\operatorname{Bin}(k,1/2)$ 的密度关于中点对称且向中点不降，尾概率至多为二项分布的对应尾。由 (3) 的右半与 (1) 首行即得所需第三行。

## 单侧尺度

取[自由柱](ribbon.md)的截面或任一有限横截面，时间长 $n=n_L\asymp L$，令 $L\to\infty$。用 $h_L$ 表所选的原格齐次场单位，记 $d_L(H)$ 为场 $H h_L$ 下**全柱第一激发能**乘 $L$，也即横向质量乘 $L$。允许温度及截面随 $L$ 变。

若场形逐站满足 $0\le f_i\le C_0 h_L$ 且 $\sigma\ge\sigma_->0$，则取 $H=3k C_0/\sigma_-$，有
$$
             e^{-n d_L(H)/L}\le (1-\epsilon)^{-2}-1,\qquad
     \epsilon=C(1-c_k)^{1/5}+Ce^{-ck}<1.                            \tag{4}
$$
$c_k$ 可改为 $b_k$。确实由 (1) 及逐站单调性有 $R_n(H h_L)\ge1-\epsilon$，再用[单一长度的谱界 (7)](canopy.md#任意有限截面的时间谱)。因此
$$
 \boxed{\begin{aligned}
    \limsup_{k\to\infty}\liminf_L c_k=1
        &\ \Longrightarrow\ \sup_{H>0}\liminf_L d_L(H)=\infty ,\\
    \limsup_{k\to\infty}\limsup_L c_k=1
        &\ \Longrightarrow\ \sup_{H>0}\limsup_L d_L(H)=\infty .
 \end{aligned}}                                                     \tag{5}
$$
无需一致柱曲率或先给较小时间的归一热迹。允许先选 $k$ 再为每个 $L$ 选场形，$C_0,\sigma_-$ 甚至可以依赖该 $k$。对一个指定门槛 $D$，只需一次 (4) 右边严格小于 $\exp(-D\sup_L n/L)$。若满足[一次正场检验](../thermal/gate.md#一次正场横向隙检验自由柱最低荷能量)的其余假设，取 $D=a_q$ 即给该荷的可见性。

当 $f_i=h_L$ 齐次，且 $\sigma$ 还有常数上界、同截面零场 $R_{\lfloor n/2\rfloor}(0)$ 有一致正下界时，(5) 两行各自**等价**，前一重 $\limsup_{k\to\infty}$ 还能换为极限。事实上由[一次时间的两侧界 (6)](canopy.md#任意有限截面的时间谱)，足够大的 $d_L(H)$ 给 $1-R_n(Hh_L)$ 的指数小量，改用 (1) 首行或第三行。对每个固定 $H$，只要 $k$ 充分大，$\sqrt{k/2}/\sigma$ 便大于 $H$，可用场单调性。此证明同样适用于只在一条无界序列上工作。

## 从一次非零读数恢复零场迹界

即使不给场单位，任一固定 $k$ 有
$$
     b_k\le C_k\,b_0^{1/2},\qquad c_k\le C_k\, c_0^{1/2}             \tag{6}
$$
这里 $c_0=Z_{\rm cov}(0)/Z(0)^2$ 表示零阶比值。第一式用零场 FK 律，对 $\mathbf1_{\mathcal E}$ 和 $S^{2k}$ 用 Cauchy 及零场 Wick 上界，分母用 $E_0 S^{2k}\ge\sigma^{2k}$。第二式用反射与双盖的实角展开来证。设 $D_j$ 和 $N_j$ 分别为 $H^{2j}$ 在无缝双份及换张双份配分中、除去 $Z(0)^2$ 的系数。由 $0\le f_*\le1$，逐项有 $0\le N_j\le D_j$。在双盖本身的自旋律中用 Cauchy，
$$
       ((2k)!N_k)^2\le N_0(4k)!N_{2k}
               \le c_0 E_0(S+S')^{4k}.
$$
$E_0(S+S')^{2k}\ge (2\sigma^2)^k$，高阶矩仍用零场 Wick。于是 (6) 成立。特别同一列上一份固定阶比值有正下界时，零场同时间长度的归一热迹有上界，且所有正场的同长度迹也一致有界。这一步不把单一时间长度的结果放大为所有较小尺度的柱界。
