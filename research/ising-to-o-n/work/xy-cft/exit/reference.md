# 从高斯多项式返回完整角度的二次参考律

**研究推导，待复核。** 用[单带高斯表示](lift.md)的记号。所有位置矩阵在实空间显式计算迹时均张量乘 $I_2$，每点角变量为 $w_i=\sqrt2(\cos y_i,\sin y_i)$。设 $N$ 为本带点数。下文从平均平方界推出完整角度在该带中的补偿相对熵上界。重要之处是参考密度的对数对 $w$ **恰为二次式**。

## 一个小的对角补偿

写 $v=(l/R)^3\asymp b^2$，$p=31/20$。有
$$
          W\ge -C v^{1-p/3}I .
$$
确实，在每个取样点附近取半径 $c l$ 的小立方体，$c>0$ 充分小，所有小立方体互离。取它们上的均匀自旋平均，其点积协方差半正定，单点对角至多 $C b^2(R/l)^p$，用格胞幂上界求和即可。两点距 $kl$ 时，以对称性消去一阶项，由[分离二阶差分](../../ward/flux/chart.md)，平均后的非对角项与 $W$ 对应项之差至多
$$
           C b^2(R/l)^p k^{-p-2}.
$$
这里 $k$ 至少为固定正数。差分用到 $X_s/s^3\lesssim b^2(R/s)^p$，直接由同一幂上界求和。因 $p>1$，误差行和为 $O(v^{1-p/3})$，得证。

取 $\kappa=C_0 v^{1-p/3}$，$C_0$ 固定足够大，使
$$
      U=\eta^{-2}t^2 W+\kappa I>0,\qquad
      Q=(1-\kappa)I+U .
$$
有 $N=O(v^{-1})$、$N\kappa^3=o(1)$。$\|U\|$ 可由选择带宽上限取得任意小。取 $M\sim\mathcal N(0,U)$，给定 $M$ 后令 $X_i$ 各自独立，均值 $M_i$、协方差 $(1-\kappa)I_2$。于是 $X\sim\Gamma_Q$。

## 两个角核

记 $\nu$ 为单点圆周均匀概率。单点核 $k(m,\theta)$ 的角特征标矩为
$$
      \int e^{\mathrm i n\theta} k(m,\theta)\,d\nu
          = c_{|n|}\eta^{|n|} z(m)^{[n]}/\sqrt{|n|!}.
$$
它是实值绝对收敛级数，积分一，且等于单点 $T_\eta$ 在均值 $m$ 的上述高斯下的积分核，因纯同号幂为调和多项式。在 $|m|\le a$ 的某个固定小邻域内它严格为正，令 $k_0$ 在该邻域等于 $k$，在外等于一。另记
$$
         r(m,\theta)=\frac{e^{\eta m\cdot w(\theta)}}{I_0(\sqrt2\eta |m|)},
           \qquad I_0(s)=\int e^{s\cos\theta}\,d\nu(\theta).
$$
二者在零点有相同的二阶 Taylor 多项式。一次谐波由 $z(m)=(m_1+\mathrm i m_2)/\sqrt2$ 给出，二次谐波的系数为 $\eta^2 z(m)^2/2$，这解释 $c_2=1/\sqrt2$ 的选择。因此在 $|m|\le a$ 有 $|k_0/r-1|\le C |m|^3$。

对单点角多项式 $f$，有
$$
  \int |T_\eta f|^2\,d\mathcal N(m,(1-\kappa)I_2)
     \le \exp(C (|m|-a/2)_+^2)\int |f|^2 k_0(m,\cdot)\,d\nu .       \tag{1}
$$
在零均值处常数不变，Haar 中心化的部分范数至多乘 $\eta$，由复幂正交即知。算子在 $m=0$ 的邻域连续，甚至在将高斯变量写为 $m+\sqrt{1-\kappa}\,Z$ 后按 Hilbert–Schmidt 范数连续。事实上归一特征标的像的逐项模方之和至多 $2 e^{\eta^2 |X|^2/2}$，对 $|m|$ 有界时有可积支配。$k$ 在该邻域一致趋于一，故对 $k$ 中心化的子空间仍为严格压缩，且其像在高斯下中心化。取 $a$ 足够小即得小球中的 (1)。球外用上述模方和积分得 $C e^{C |m|^2}$，放大 (1) 的常数即可。

逐点张量化并对 $M$ 积分，有
$$
      \|T_\eta f\|_{L^2(\Gamma_Q)}^2\le\int |f|^2\,d\widetilde Q ,
      \quad
      d\widetilde Q(y)=\mathbb E_M\left[
        e^{C\sum_i(|M_i|-a/2)_+^2}\prod_i k_0(M_i,y_i)\right]d\nu^I .
                                                                    \tag{2}
$$
$\widetilde Q$ 是正的有限测度，无需先归一。

## 正参考及其总质量比较

置 $B=\eta^2 U=t^2W+\delta I$，$\delta=\eta^2\kappa$，定义概率 $Q_0$，先以
$$
             e^{-H(M)}/\mathbb E e^{-H(M)},\qquad
 H(M)=\sum_i\left[\tfrac12\eta^2 |M_i|^2-\log I_0(\sqrt2\eta |M_i|)\right]
$$
倾斜 $M$，再给定 $M$ 按 $\prod_i r(M_i,y_i)$ 生成角度。高斯积分给
$$
        \log\frac{dQ_0}{d\nu^I}
        =-\tfrac12\operatorname{tr}\log(I+B)
          +\tfrac12 w^{\mathsf T}B(I+B)^{-1} w
                                      -\log\mathbb E e^{-H}.        \tag{3}
$$
有统一常数使
$$
      \int\left(\frac{d\widetilde Q}{d Q_0}\right)^2dQ_0\le C,
      \qquad
      -\log\mathbb E e^{-H}=\tfrac12 N\delta^2+O(1).                \tag{4}
$$

为证，在 $M$ 空间置 $V=\sum_i \min(|M_i|^6,|M_i|^2)$，则 $\mathbb E V\le C N\kappa^3=o(1)$，$\sqrt V$ 有固定 Lipschitz 常数。对任意预定的 $C_1<\infty$，令 $\|U\|$ 充分小，Gaussian 浓缩给 $\mathbb E e^{C_1 V}\le C$。具体地，标准高斯对数 Sobolev 不等式应用于 $s\sqrt V$ 的指数后积分，得中心化矩母函数上界 $\exp(C s^2\|U\|)$，再积一个标量高斯即可。

由 $I_0$ 的级数及 $|(\log I_0)'|\le1$，有 $\|\nabla H\|^2\le C V$，$H\ge0$。高斯对数 Sobolev 给
$$
       \operatorname{Ent}(e^{sH})\le C s^2\|U\|\,\mathbb E[V e^{sH}] .
$$
由熵变分公式，末项的期望至多 $\operatorname{Ent}(e^{sH})+(\mathbb E e^{sH})\log\mathbb E e^V$。故在 $|s|\le C_1$ 上再减小 $\|U\|$，吸收后积分得 $\mathbb E e^{s(H-\mathbb E H)}\le C$。这里 $H\le \eta^2 |M|^2/2$ 保证求导合法。单点展开为 $\eta^4|m|^4/16+O(|m|^6)$，对 $|m|\ge1$ 放大常数也成立。因 $\mathbb E|M_i|^4=8\kappa^2$，即得 (4) 第二式。

比较 (2) 和 $Q_0$ 时先保留 $M$。条件角度的密度比每点二阶积分为 $1+O(|m|^6)$ 于小球内，因两者均归一；外部用 $e^{C_a|m|^2}$ 界。故各点乘积及 (2) 额外指数都由 $e^{C V}$ 控制。两种先验的密度比贡献为 $e^{H}\mathbb E e^{-H}$。由前段及 Cauchy 其积分有界。最后丢去 $M$ 用条件 Jensen 得 (4) 第一式。

## 补偿熵界

令 $P$ 表给定真过去时本带的报告律。由[高斯表示 (1)](lift.md)及 (2)，
$$
     \mathbb E\int \left(\frac{dP}{d\widetilde Q}\right)^2d\widetilde Q
                                       \le C_h e^{C_h u^{-11/20}} .
$$
因为对每个过去的角多项式泛函可用 Cauchy 和 (2) 控制，在可数稠密多项式上同时成立，进而用一致逼近识别测度。结合 (4) 得 $\mathbb E\int(dP/dQ_0)^{4/3}\,dQ_0\le C_h e^{C_h u^{-11/20}}$。Jensen 即得平均 $D(P\|Q_0)\le C_h(1+u^{-11/20})$。

对 (3) 取报告与过去的真实平均，$w$ 的矩阵为 $I+t^2W$，因而
$$
 \begin{aligned}
    \mathbb E_P\log\frac{dQ_0}{d\nu^I}
    &=-\tfrac12\operatorname{tr}\log(I+B)
         +\tfrac12\operatorname{tr}(B-\delta B(I+B)^{-1})
                        +\tfrac12 N\delta^2+O(1)\\
    &=\tfrac14\operatorname{tr}(B^2)-\tfrac\delta2\operatorname{tr}(B)
                         +\tfrac12 N\delta^2+O(1)
      = t^4\sum_{i<j}W_{ij}^2+O(1).
 \end{aligned}
$$
余项用 $\operatorname{tr} B^3+\delta\operatorname{tr}B^2=O(1)$，由[行列求和 (3)](subtraction.md)、$\kappa\sum_i a_i\lesssim v^{2-p}$ 及 $N\kappa^3=o(1)$ 即得。最后平凡的对角修正以 $\operatorname{tr}I=2N$ 计算，恰好抵消。这证明
$$
         \mathbb E D(P\|\nu^I)-t^4\sum_{i<j}W_{ij}^2
                                  \le C_h(1+u^{-11/20}).            \tag{5}
$$
给定更少的过去资料也可用同一上界。

对[包围真内盒的外壳](shell.md)按同一顺序开缝和分带，计算有隙报告的总熵。每带用 (5)，各带之间尚未减去的平方项非负，故为上界可略去。间距小于 $8l$ 格步时仍可用取样点数上界。于是[补偿熵 (1)–(2)](subtraction.md)的有隙假设在 $p=31/20$ 下成立，允许原格点二点平方和发散。特别地，真实报告与任意已给内盒之间，补回随机窄缝增加的条件互信息平均为 $O(\delta_{\rm gap})$，其中 $\delta_{\rm gap}$ 是删缝概率上界。
